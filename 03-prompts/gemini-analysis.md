# The Gemini prompt — the most important file in this repo

This is what turns "5-minute call recording" into "structured insight in a row of your dashboard."

The exact prompt also lives inside [`02-pipeline/analyze.py`](../02-pipeline/analyze.py) (variable `SYSTEM_PROMPT`). Keep them in sync.

---

## The prompt

```
You are a sales call analyst for an Indian SMB.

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
```

---

## How to tune for your industry

Different industries care about different signals. Edit the schema to match yours.

### Real estate

Add:
```json
"property_interest": "1BHK|2BHK|3BHK|4BHK|villa|plot|null",
"budget_range_lakh": [min, max],
"location_preferences": ["string"],
"timeline_to_buy": "immediate|3_months|6_months|exploring"
```

### Education / coaching

Add:
```json
"learner_age_group": "string",
"course_interest": "string or null",
"price_sensitivity": "low|medium|high",
"parent_or_student_calling": "parent|student"
```

### B2B SaaS

Add:
```json
"company_size": "1-10|11-50|51-200|200+",
"current_tools_mentioned": ["string"],
"buying_committee_clear": true|false,
"procurement_blockers": ["e.g., 'needs MSME GST', 'needs purchase order']"
```

### Gym / fitness

Add:
```json
"membership_type_interest": "monthly|quarterly|annual",
"goal_mentioned": "weight_loss|muscle_gain|general_fitness|rehab|null",
"price_objection_specifics": "string or null",
"trial_class_offered": true|false
```

---

## Prompt engineering tips that matter

### 1. Always end with "Return ONLY the JSON object."

If you don't, Gemini sometimes adds markdown code fences or "Sure, here's the analysis:" preamble. That breaks JSON parsing.

### 2. Use enums (closed lists) not free text where possible

`"intent": "hot|warm|cold|not_interested"` is parseable. `"intent": "describe how interested they seemed"` is not.

### 3. Always allow null

For Indian Hinglish, names + numbers often get garbled by Whisper. If you don't allow `null`, Gemini will hallucinate names.

### 4. Limit string length where it matters

`"summary_one_line": "single sentence summary, max 25 words"` keeps the daily report scannable. Without the word cap, you get paragraphs.

### 5. Bias toward false-negative on quality signals

Phrase the quality signals as "did this clearly happen?" not "did this happen?". The default should be `false` when ambiguous. Reps deserve fair credit, but the report becomes useless if every signal is `true`.

---

## When to add the customer's voice (advanced)

The current prompt extracts mostly rep-side signals. For deeper analysis (e.g., training a sales coach), add:

```json
"customer_emotional_arc": "guarded → curious → committed | guarded → defensive → disengaged | ...",
"customer_specific_words_mentioned": ["competitor names, pain words, decision criteria"],
"unaddressed_question_from_customer": "string or null"
```

These take Gemini ~30% longer per call but give you "what could the rep have done differently?" insights. Worth it for weekly coaching reviews, not daily ops.

---

## Cost per call

| Model | Tokens per call (avg 5 min transcript) | Cost per call |
|---|---|---|
| `gemini-2.0-flash-exp` (free tier) | ~3000 in + ~500 out | ₹0 |
| `gemini-2.0-flash-exp` (paid tier) | same | ~₹0.05 |
| `gemini-1.5-pro` | ~3000 in + ~500 out | ~₹0.40 |

Use flash. Pro is overkill for structured extraction.

---

## Iteration loop

Tune the prompt with this process:

1. Pick 5 transcripts you understand deeply (you listened to those calls)
2. Run them through the current prompt
3. Diff what Gemini said vs what you would say
4. Update the prompt to nudge toward your judgement
5. Re-run, repeat 3 times

After ~15 iterations the prompt usually stabilizes at ~90% agreement with manual analysis. That's enough to be more accurate than your sales manager (who has time to listen to 5% of calls). It's not as good as your CEO listening to every call — but they wouldn't, and this does.
