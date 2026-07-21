#!/usr/bin/env python3
"""estimate.py — price an episode/batch before you spend a credit.

Usage:
  python3 estimate.py plan plans/pilot.example.json     # price a plan (or batch list)
  python3 estimate.py call vidiq_generate_video --seconds 4 --model seedance --count 5
  python3 estimate.py ledger                             # show this session's spend
  python3 estimate.py reset                              # clear the session ledger
  python3 estimate.py set-balance 1200                   # cache live balance for the floor check

Everything reads cost-model.json + budget.json. No dependencies.
"""
import argparse
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import costs  # noqa: E402


def _caps_footer(total, budget, label="episode"):
    caps = budget.get("caps", {})
    out = []
    per_ep = caps.get("perEpisode")
    if per_ep is not None:
        flag = "  <== OVER per-%s cap %s" % (label, per_ep) if total > per_ep else "  (within cap %s)" % per_ep
        out.append("  vs per-%s cap: %.0f / %s%s" % (label, total, per_ep, flag))
    bal = costs.cached_balance(budget)
    if bal is not None:
        out.append("  cached balance: %.0f cr -> %.0f after this" % (bal, bal - total))
    return "\n".join(out)


def cmd_plan(args):
    cm = costs.load_cost_model()
    budget = costs.load_budget()
    with open(args.file, "r") as f:
        data = json.load(f)
    plans = data if isinstance(data, list) else [data]

    grand = 0.0
    for p in plans:
        r = costs.estimate_plan(p, cm)
        print("\n=== %s ===" % r["episode"])
        for ln in r["lines"]:
            print("  %-34s %8.1f cr  %s" % (ln["stage"], ln["credits"], ln["note"]))
        print("  %-34s %8.1f cr" % ("TOTAL", r["total"]))
        print(_caps_footer(r["total"], budget))
        grand += r["total"]

    if len(plans) > 1:
        print("\n  BATCH TOTAL (%d eps): %.1f cr" % (len(plans), grand))
        print(_caps_footer(grand, budget, label="session"))
    print("\n  NOTE: video figures are ESTIMATES until the pilot pins per-model rates.")


def cmd_call(args):
    cm = costs.load_cost_model()
    ti = {}
    if args.seconds is not None:
        ti["seconds"] = args.seconds
    if args.model:
        ti["model"] = args.model
    if args.count is not None:
        ti["count"] = args.count
    if args.chars is not None:
        ti["text"] = "x" * args.chars
    credits, detail = costs.compute_call_cost(args.tool, ti, cm)
    print("%s ~ %.1f cr  %s" % (args.tool, credits, json.dumps(detail)))


def cmd_ledger(args):
    budget = costs.load_budget()
    ledger = costs.load_ledger(budget)
    entries = ledger.get("entries", [])
    if not entries:
        print("Session ledger is empty.")
        return
    for e in entries:
        print("  %-26s %8.1f cr" % (e.get("tool", "?"), e.get("credits", 0)))
    print("  %-26s %8.1f cr" % ("SESSION TOTAL", costs.session_spent(ledger)))
    caps = budget.get("caps", {})
    if caps.get("perSession") is not None:
        print("  (per-session cap: %s)" % caps["perSession"])


def cmd_reset(args):
    budget = costs.load_budget()
    costs.reset_ledger(budget)
    print("Session ledger cleared.")


def cmd_set_balance(args):
    budget = costs.load_budget()
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                        budget.get("guard", {}).get("balanceCacheFile", ".balance-cache"))
    with open(path, "w") as f:
        json.dump({"credits": args.credits}, f)
    print("Cached balance = %.0f cr (used by the balance-floor check)." % args.credits)


def main():
    ap = argparse.ArgumentParser(description="Ferrol credit budgeter")
    sub = ap.add_subparsers(dest="cmd", required=True)

    p = sub.add_parser("plan", help="price an episode plan (or a JSON list = batch)")
    p.add_argument("file")
    p.set_defaults(func=cmd_plan)

    c = sub.add_parser("call", help="price a single tool call")
    c.add_argument("tool")
    c.add_argument("--seconds", type=float)
    c.add_argument("--model")
    c.add_argument("--count", type=int)
    c.add_argument("--chars", type=int, help="for voiceover_generate")
    c.set_defaults(func=cmd_call)

    sub.add_parser("ledger", help="show session spend").set_defaults(func=cmd_ledger)
    sub.add_parser("reset", help="clear the session ledger").set_defaults(func=cmd_reset)

    b = sub.add_parser("set-balance", help="cache live balance for the floor check")
    b.add_argument("credits", type=float)
    b.set_defaults(func=cmd_set_balance)

    args = ap.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
