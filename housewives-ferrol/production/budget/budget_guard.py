#!/usr/bin/env python3
"""PreToolUse budget guard for the Ferrol production pipeline.

Reads the Claude Code hook payload (JSON) on stdin. If the pending vidIQ call is
one of the expensive guarded tools AND it would breach a cap in budget.json, it
BLOCKS the call (exit 2) and tells you how to override. Otherwise it records the
optimistic spend in the session ledger and gets out of the way (exit 0).

Fail-open by design: any internal error permits the call rather than bricking
the pipeline. The wallet-safety this provides is a convenience, not a vault.
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)


def main():
    raw = sys.stdin.read()
    try:
        payload = json.loads(raw) if raw.strip() else {}
    except ValueError:
        return 0  # unparseable payload -> fail open

    tool_name = payload.get("tool_name", "")
    tool_input = payload.get("tool_input", {}) or {}

    import costs
    cm = costs.load_cost_model()
    budget = costs.load_budget()
    guard = budget.get("guard", {})

    if not guard.get("enabled", True):
        return 0

    suf = costs.tool_suffix(tool_name)
    if suf not in set(guard.get("guardedTools", [])):
        return 0  # cheap / unguarded tool

    # One-shot override: `touch .allow-once` to wave the next call through.
    allow_file = os.path.join(HERE, guard.get("allowOnceFile", ".allow-once"))
    if os.path.exists(allow_file):
        try:
            os.remove(allow_file)
        except OSError:
            pass
        sys.stderr.write("budget-guard: allow-once override consumed; permitting this call.\n")
        return 0

    credits, detail = costs.compute_call_cost(tool_name, tool_input, cm)
    caps = budget.get("caps", {})
    ledger = costs.load_ledger(budget)
    spent = costs.session_spent(ledger)
    projected = spent + credits

    breaches = []
    per_ep = caps.get("perEpisode")
    per_sess = caps.get("perSession")
    floor = caps.get("balanceFloor")
    if per_ep is not None and credits > per_ep:
        breaches.append("single call ~%.0f cr > per-episode cap %s" % (credits, per_ep))
    if per_sess is not None and projected > per_sess:
        breaches.append("session would hit ~%.0f cr > per-session cap %s (spent %.0f)"
                        % (projected, per_sess, spent))
    bal = costs.cached_balance(budget)
    if floor is not None and bal is not None and (bal - credits) < floor:
        breaches.append("balance %.0f - %.0f would fall below floor %s" % (bal, credits, floor))

    est = " (video rate is an ESTIMATE pending pilot)" if detail.get("estimated") and not detail.get("unknown") else ""
    if detail.get("unknown"):
        est = " (cost unknown for this tool — recorded as 0; verify manually)"
    summary = "%s ~ %.0f cr%s; session so far %.0f cr." % (suf, credits, est, spent)

    mode = guard.get("mode", "block")
    if breaches and mode == "block":
        allow_name = guard.get("allowOnceFile", ".allow-once")
        sys.stderr.write(
            "BUDGET GUARD - call BLOCKED.\n"
            "  " + summary + "\n"
            "  Breach: " + "; ".join(breaches) + "\n"
            "  To proceed anyway, either:\n"
            "    - raise the cap in housewives-ferrol/production/budget/budget.json, or\n"
            "    - run:  touch housewives-ferrol/production/budget/" + allow_name + "\n"
            "  then retry the call.\n")
        return 2

    # Allowed (no breach, or warn mode): record optimistic spend.
    costs.add_entry(budget, ledger, tool=suf, credits=credits, detail=detail)
    if breaches:  # warn mode
        sys.stderr.write("BUDGET GUARD (warn): " + "; ".join(breaches) + "\n  " + summary + "\n")
    else:
        sys.stderr.write("budget-guard: " + summary + "\n")
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except Exception as exc:  # noqa: BLE001 - guard must never brick the pipeline
        sys.stderr.write("budget-guard: internal error (%s); failing open.\n" % exc)
        sys.exit(0)
