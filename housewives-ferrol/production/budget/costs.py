"""costs.py — the single source of credit-cost math for the budget tools.

Both the estimator CLI (estimate.py) and the PreToolUse guard (budget_guard.py)
import this so the numbers can never drift apart. Pure stdlib, no dependencies.
All figures are vidIQ credits, sourced from cost-model.json.
"""
import json
import math
import os

HERE = os.path.dirname(os.path.abspath(__file__))


def _load(name):
    with open(os.path.join(HERE, name), "r") as f:
        return json.load(f)


def load_cost_model():
    return _load("cost-model.json")


def load_budget():
    return _load("budget.json")


def tool_suffix(tool_name):
    """mcp__<server>__vidiq_generate_video -> vidiq_generate_video."""
    if not tool_name:
        return ""
    return tool_name.rsplit("__", 1)[-1]


# ---- best-effort field extraction from unknown tool-input shapes -----------
SECOND_KEYS = ["seconds", "duration", "durationSeconds", "length",
               "lengthSeconds", "clipSeconds", "secs"]
MODEL_KEYS = ["model", "modelId", "modelName", "engine", "modelKey"]
COUNT_KEYS = ["count", "n", "numClips", "clips", "numberOfClips",
              "variations", "numOutputs"]
TEXT_KEYS = ["text", "script", "content", "ssml", "input", "transcript"]


def _first(d, keys, default=None):
    for k in keys:
        if isinstance(d, dict) and d.get(k) is not None:
            return d[k]
    return default


def _to_seconds(v, default):
    if v is None:
        return float(default)
    if isinstance(v, (int, float)):
        return float(v)
    if isinstance(v, str):
        num = "".join(ch for ch in v if ch.isdigit() or ch == ".")
        try:
            return float(num) if num else float(default)
        except ValueError:
            return float(default)
    return float(default)


def _to_int(v, default):
    try:
        return int(v)
    except (TypeError, ValueError):
        return default


def video_rate(model, cm):
    rates = cm["video"]["modelRates"]
    if model and not str(model).startswith("_") and model in rates:
        return rates[model]
    return rates.get("default", 0.5)


def compute_call_cost(tool_name, tool_input, cm):
    """Best-effort credit cost for a single guarded MCP call.

    Returns (credits, detail) where detail['estimated'] flags coarse figures.
    """
    suf = tool_suffix(tool_name)
    ti = tool_input or {}

    if suf in ("vidiq_generate_video", "vidiq_generate_clips"):
        secs = _to_seconds(_first(ti, SECOND_KEYS),
                           cm["video"].get("unknownSeconds", 8))
        model = _first(ti, MODEL_KEYS, cm["video"].get("defaultModel", "default"))
        n = _to_int(_first(ti, COUNT_KEYS), 1)
        credits = secs * video_rate(model, cm) * 20 * n
        return credits, {"seconds": secs, "model": model, "count": n,
                         "estimated": True}

    if suf == "vidiq_generate_thumbnail":
        return float(cm["thumbnail"]["generate"]), {"estimated": False}
    if suf == "vidiq_refine_thumbnail":
        return float(cm["thumbnail"]["refine"]), {"estimated": False}
    if suf == "vidiq_voiceover_clone":
        return float(cm["voiceoverClone"]["flat"]), {"estimated": False}
    if suf == "vidiq_voiceover_generate":
        text = _first(ti, TEXT_KEYS, "") or ""
        chars = len(text)
        credits = (chars / 1000.0) * cm["voiceover"]["per1000Chars"]
        return credits, {"chars": chars, "estimated": chars == 0}

    # Guarded but unrecognized -> don't pretend to know the cost.
    return 0.0, {"estimated": True, "unknown": True}


def estimate_plan(plan, cm):
    """Estimate a whole episode from a plan dict. Returns a breakdown."""
    lines = []
    total = [0.0]

    def add(stage, credits, note=""):
        total[0] += credits
        lines.append({"stage": stage, "credits": round(credits, 1), "note": note})

    for shot in plan.get("shots", []):
        secs = float(shot.get("seconds", 4))
        model = shot.get("model", cm["video"].get("defaultModel", "default"))
        count = int(shot.get("count", 1))
        add("video %d x %.0fs @%s" % (count, secs, model),
            secs * video_rate(model, cm) * 20 * count, "ESTIMATE")

    if plan.get("brollClips"):
        add("b-roll x%d" % plan["brollClips"],
            plan["brollClips"] * cm["broll"]["flat"])
    if plan.get("voiceoverChars"):
        add("voiceover (%d chars)" % plan["voiceoverChars"],
            (plan["voiceoverChars"] / 1000.0) * cm["voiceover"]["per1000Chars"])

    t = plan.get("titles") or {}
    if t.get("generate"):
        add("titles: generate", cm["titles"]["generate"])
    if t.get("score"):
        add("titles: score x%d" % t["score"], t["score"] * cm["titles"]["scorePer"])

    th = plan.get("thumbnail") or {}
    if th.get("generate"):
        add("thumbnail: generate", cm["thumbnail"]["generate"])
    if th.get("score"):
        add("thumbnail: score", cm["thumbnail"]["score"])
    if th.get("refine"):
        add("thumbnail: refine x%d" % th["refine"],
            th["refine"] * cm["thumbnail"]["refine"])

    if plan.get("composeSeconds"):
        add("compose (%ds)" % plan["composeSeconds"],
            math.ceil(plan["composeSeconds"] / 4.0) * cm["compose"]["per4Seconds"])

    return {"episode": plan.get("episode", "(unnamed)"),
            "lines": lines, "total": round(total[0], 1)}


# ---- session ledger --------------------------------------------------------
def ledger_path(budget):
    return os.path.join(HERE, budget.get("guard", {}).get("ledgerFile", "ledger.json"))


def load_ledger(budget):
    p = ledger_path(budget)
    if os.path.exists(p):
        try:
            with open(p, "r") as f:
                return json.load(f)
        except Exception:
            pass
    return {"entries": []}


def save_ledger(budget, ledger):
    with open(ledger_path(budget), "w") as f:
        json.dump(ledger, f, indent=2)


def session_spent(ledger):
    return sum(e.get("credits", 0) for e in ledger.get("entries", []))


def add_entry(budget, ledger, tool, credits, detail=None):
    ledger.setdefault("entries", []).append(
        {"tool": tool, "credits": round(credits, 1), "detail": detail or {}})
    save_ledger(budget, ledger)


def reset_ledger(budget):
    save_ledger(budget, {"entries": []})


def cached_balance(budget):
    p = os.path.join(HERE, budget.get("guard", {}).get("balanceCacheFile", ".balance-cache"))
    if os.path.exists(p):
        try:
            with open(p, "r") as f:
                return float(json.load(f).get("credits"))
        except Exception:
            return None
    return None
