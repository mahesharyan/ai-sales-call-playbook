#!/usr/bin/env python3
"""
analyze.py — read all transcripts in a folder, run them through Gemini,
write JSON insights per call, aggregate into a daily report.

Usage:
    export GEMINI_API_KEY="AIza..."
    python3 analyze.py <folder>

Example:
    python3 analyze.py ~/sales-recordings/2026-05-28

Output (in the same folder):
    call_001.json    # structured insights per call
    call_002.json
    ...
    daily-report.md  # aggregated markdown report
    daily-report.pdf # if pandoc is installed
"""

import os
import sys
import json
import time
import re
import subprocess
from pathlib import Path
from datetime import datetime
from collections import Counter, defaultdict

try:
    import google.generativeai as genai
except ImportError:
    print("Install: pip3 install google-generativeai")
    sys.exit(1)


# ─── Config ──────────────────────────────────────────────────────────
MODEL_NAME = os.environ.get("GEMINI_MODEL", "gemini-2.0-flash-exp")
RATE_LIMIT_RPM = 12  # stay well under the 15/min free tier
SLEEP_BETWEEN = 60.0 / RATE_LIMIT_RPM

# The exact prompt — also see ../03-prompts/gemini-analysis.md
SYSTEM_PROMPT = """You are a sales call analyst for an Indian SMB.

You will be given a transcript of one sales call (Hindi, English, or Hinglish).

Extract these insights and return ONLY valid JSON (no markdown, no commentary, no preamble):

{
  "customer_name": "string or null if not mentioned",
  "rep_name": "string or null if not mentioned",
  "call_outcome": "one of: 'closed_won', 'closed_lost', 'needs_followup', 'no_decision', 'wrong_number'",
  "intent": "one of: 'hot', 'warm', 'cold', 'not_interested'",
  "objections": [
    {"objection": "short description", "rep_handled": "yes|partial|no"}
  ],
  "promises_made_by_rep": ["e.g., '15% discount if signed today'"],
  "next_action": {
    "action": "e.g., 'send pricing sheet' or 'call back Friday at 4pm'",
    "due": "ISO date or null"
  },
  "rep_quality_signals": {
    "asked_discovery_questions": true|false,
    "handled_objections_well": true|false,
    "asked_for_close": true|false,
    "followed_up_within_call": true|false
  },
  "deal_value_estimate_inr": "integer or null",
  "summary_one_line": "single sentence summary, max 25 words"
}

If any field is unknown, use null. Never guess. Return ONLY the JSON object.
"""


# ─── Init Gemini ─────────────────────────────────────────────────────
def init_gemini() -> "genai.GenerativeModel":
    api_key = os.environ.get("GEMINI_API_KEY")
    if not api_key:
        print("Error: GEMINI_API_KEY not set in environment.")
        print("Get a free key at https://aistudio.google.com/app/apikey")
        sys.exit(1)
    genai.configure(api_key=api_key)
    return genai.GenerativeModel(MODEL_NAME, system_instruction=SYSTEM_PROMPT)


# ─── Per-call analysis ──────────────────────────────────────────────
def analyze_transcript(model, transcript: str) -> dict:
    response = model.generate_content(transcript)
    text = response.text.strip()
    # Strip optional code fences
    text = re.sub(r"^```(?:json)?\s*", "", text)
    text = re.sub(r"\s*```$", "", text)
    try:
        return json.loads(text)
    except json.JSONDecodeError:
        return {"error": "Failed to parse Gemini output", "raw": text}


# ─── Aggregate into daily report ────────────────────────────────────
def build_report(folder: Path, insights: list[dict]) -> str:
    date_str = folder.name
    total_calls = len(insights)
    valid = [i for i in insights if "error" not in i]

    outcomes = Counter(i.get("call_outcome", "unknown") for i in valid)
    intents = Counter(i.get("intent", "unknown") for i in valid)

    # Top objections
    objection_counter = Counter()
    not_handled = Counter()
    for i in valid:
        for o in i.get("objections", []) or []:
            objection_counter[o.get("objection", "unknown")] += 1
            if o.get("rep_handled") == "no":
                not_handled[o.get("objection", "unknown")] += 1

    # Rep performance
    by_rep = defaultdict(lambda: {"calls": 0, "won": 0, "lost": 0, "followups": 0, "quality_score": 0})
    for i in valid:
        rep = i.get("rep_name") or "Unknown"
        by_rep[rep]["calls"] += 1
        if i.get("call_outcome") == "closed_won":
            by_rep[rep]["won"] += 1
        elif i.get("call_outcome") == "closed_lost":
            by_rep[rep]["lost"] += 1
        elif i.get("call_outcome") == "needs_followup":
            by_rep[rep]["followups"] += 1
        signals = i.get("rep_quality_signals") or {}
        by_rep[rep]["quality_score"] += sum(1 for v in signals.values() if v is True)

    # Hot leads needing follow-up
    hot_followups = [
        i for i in valid
        if i.get("intent") in ("hot", "warm") and i.get("call_outcome") == "needs_followup"
    ]

    # Deals at risk — hot intent but rep didn't ask for close
    deals_at_risk = [
        i for i in valid
        if i.get("intent") == "hot"
        and not (i.get("rep_quality_signals") or {}).get("asked_for_close", False)
    ]

    # Build report markdown
    lines = []
    lines.append(f"# Sales Call Report — {date_str}\n")
    lines.append(f"_Generated {datetime.now().strftime('%Y-%m-%d %H:%M')} · {total_calls} calls analyzed_\n")
    lines.append("\n---\n")

    # TL;DR
    lines.append("## TL;DR\n")
    won = outcomes.get("closed_won", 0)
    lost = outcomes.get("closed_lost", 0)
    followups = outcomes.get("needs_followup", 0)
    lines.append(f"- **{total_calls}** calls · **{won} won · {lost} lost · {followups} need follow-up**")
    if hot_followups:
        lines.append(f"- ⚠️ **{len(hot_followups)} hot leads** waiting for follow-up — call them today")
    if deals_at_risk:
        lines.append(f"- 🚨 **{len(deals_at_risk)} hot calls** where the rep didn't ask for the close — coachable moment")
    lines.append("")

    # Top objections
    lines.append("## Top objections heard yesterday\n")
    if objection_counter:
        lines.append("| Objection | Times raised | NOT handled |")
        lines.append("|---|---:|---:|")
        for obj, count in objection_counter.most_common(7):
            not_h = not_handled.get(obj, 0)
            lines.append(f"| {obj} | {count} | {not_h} |")
    else:
        lines.append("_No objections detected._")
    lines.append("")

    # Hot follow-ups
    lines.append("## Call these leads TODAY\n")
    if hot_followups:
        for i in hot_followups[:10]:
            who = i.get("customer_name") or "Unknown"
            why = i.get("summary_one_line") or ""
            next_action = (i.get("next_action") or {}).get("action") or "follow up"
            lines.append(f"- **{who}** — {why}\n  Next: _{next_action}_")
    else:
        lines.append("_No hot leads pending — team closed everything 👏_")
    lines.append("")

    # Rep performance
    lines.append("## Rep performance\n")
    if by_rep:
        lines.append("| Rep | Calls | Won | Lost | Follow-ups | Quality score |")
        lines.append("|---|---:|---:|---:|---:|---:|")
        for rep, stats in sorted(by_rep.items(), key=lambda kv: -kv[1]["won"]):
            qscore = stats["quality_score"] / max(stats["calls"], 1)
            lines.append(
                f"| {rep} | {stats['calls']} | {stats['won']} | "
                f"{stats['lost']} | {stats['followups']} | {qscore:.1f} / 4 |"
            )
    lines.append("")

    # Coachable moments
    lines.append("## Coachable moments — review these calls with the team\n")
    if deals_at_risk:
        for i in deals_at_risk[:5]:
            who = i.get("customer_name") or "Unknown"
            rep = i.get("rep_name") or "Unknown"
            summary = i.get("summary_one_line") or ""
            lines.append(f"- **{rep} → {who}**: {summary} _(hot lead, no close ask)_")
    else:
        lines.append("_None today._")
    lines.append("")

    lines.append("\n---\n")
    lines.append(f"_Generated by the AI Sales Call Playbook · MIT License · github.com/{{GITHUB_USERNAME}}/ai-sales-call-playbook_\n")
    return "\n".join(lines)


# ─── Main ────────────────────────────────────────────────────────────
def main():
    if len(sys.argv) < 2:
        print("Usage: python3 analyze.py <folder>")
        sys.exit(1)

    folder = Path(sys.argv[1]).expanduser().resolve()
    if not folder.is_dir():
        print(f"Error: folder not found: {folder}")
        sys.exit(1)

    transcripts = sorted(folder.glob("*.txt"))
    if not transcripts:
        print(f"No transcripts (.txt) in {folder}. Run transcribe.sh first.")
        sys.exit(0)

    model = init_gemini()

    insights = []
    for i, t in enumerate(transcripts, 1):
        json_out = t.with_suffix(".json")
        if json_out.exists():
            print(f"[{i}/{len(transcripts)}] {t.name}  (cached)")
            insights.append(json.loads(json_out.read_text(encoding="utf-8")))
            continue

        print(f"[{i}/{len(transcripts)}] {t.name}  → analyzing")
        text = t.read_text(encoding="utf-8")
        if not text.strip():
            continue

        try:
            result = analyze_transcript(model, text)
            json_out.write_text(json.dumps(result, indent=2, ensure_ascii=False), encoding="utf-8")
            insights.append(result)
        except Exception as e:
            print(f"  ✗ error: {e}")

        time.sleep(SLEEP_BETWEEN)

    # Build report
    report = build_report(folder, insights)
    report_md = folder / "daily-report.md"
    report_md.write_text(report, encoding="utf-8")
    print(f"\n✓ Report written: {report_md}")

    # Try to convert to PDF if pandoc is installed
    if subprocess.run(["which", "pandoc"], capture_output=True).returncode == 0:
        report_pdf = folder / "daily-report.pdf"
        subprocess.run(
            ["pandoc", str(report_md), "-o", str(report_pdf),
             "--pdf-engine=xelatex", "-V", "geometry:margin=1in"],
            check=False
        )
        if report_pdf.exists():
            print(f"✓ PDF written: {report_pdf}")
    else:
        print("(install pandoc for PDF output: brew install pandoc)")


if __name__ == "__main__":
    main()
