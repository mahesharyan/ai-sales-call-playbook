# Step 3 — Gemini API (transcripts → insights)

5 minutes. Free for the first 1,500 requests/day (covers a team of 10-15 reps).

## What this does

Reads each call transcript, extracts structured insights:
- What objections did the customer raise?
- What was their intent (interested / curious / pushback / not buying)?
- Did the rep handle objections? Yes / partially / no.
- Should there be a follow-up? When?
- Any keywords or commitments worth flagging?

Output: clean JSON per call. Then aggregated into the daily report.

## Get your free API key

1. Go to [aistudio.google.com](https://aistudio.google.com)
2. Sign in with any Google account
3. Click **Get API key** (top-right)
4. Create a new project (or use Default)
5. Click **Create API key in new project**
6. Copy the key — it starts with `AIza...`

That's it. No credit card. No billing setup.

## Install the Gemini Python SDK

```bash
pip3 install -U google-generativeai
```

## Test it

```bash
export GEMINI_API_KEY="AIza...your_key_here"
python3 -c "
import google.generativeai as genai
import os
genai.configure(api_key=os.environ['GEMINI_API_KEY'])
model = genai.GenerativeModel('gemini-2.0-flash-exp')
print(model.generate_content('Say hello in Hinglish').text)
"
```

If you see something like `Hello bhai!` or `Namaste yaar` — your API key works.

## Make the key permanent (so you don't paste it every time)

Add to `~/.zshrc` (Mac) or `~/.bashrc` (Linux):

```bash
echo 'export GEMINI_API_KEY="AIza...your_key_here"' >> ~/.zshrc
source ~/.zshrc
```

## Free tier limits (as of May 2026)

| Tier | Limit | Enough for |
|---|---|---|
| **Free** (default) | 1,500 requests/day, 15 RPM | ~150 calls/day analyzed = ~15 sales reps |
| Tier 1 (cards added) | 2,000 RPM | Hundreds of reps |
| Tier 2 / 3 | Higher | Enterprise scale |

For 99% of Indian SMBs, the free tier covers everything. If you hit limits, the [analyze.py](../02-pipeline/analyze.py) script has built-in retry + rate limiting.

## Why Gemini and not GPT/Claude

| | Gemini 2.0 Flash | GPT-4 | Claude Sonnet |
|---|---|---|---|
| Free tier | ✅ 1,500/day | ❌ first ₹ from token 1 | ❌ first ₹ from token 1 |
| Hindi/Hinglish quality | ⭐⭐⭐⭐ | ⭐⭐⭐⭐ | ⭐⭐⭐⭐⭐ |
| Long-context (full call) | ✅ 1M tokens | ⚠️ 128K | ⚠️ 200K |
| Cost when free tier ends | ~₹0.10/call | ~₹3/call | ~₹4/call |

For this use case Gemini wins on the free tier alone. Quality differences at this task are imperceptible.

If you specifically need Claude (better at nuanced Hinglish humor), the analyze script supports swapping providers — see [`02-pipeline/analyze.py`](../02-pipeline/analyze.py).

## The prompt that does the heavy lifting

See [`03-prompts/gemini-analysis.md`](../03-prompts/gemini-analysis.md) for the exact prompt I use. It's what turns "rambling 5-min call" into "structured 4-line insight". This is the single most important file in the repo — tune it for your industry.

## Cost summary so far

| | Per month |
|---|---|
| Cube ACR | ₹0 |
| Whisper (your Mac) | ₹0 |
| Gemini free tier | ₹0 |
| Google Drive (under 15 GB) | ₹0 |
| **Total** | **₹0** |

At scale (100+ reps, more than 15 GB recordings):
| | Per month |
|---|---|
| Google One 100 GB | ₹130 |
| Gemini Tier 1 (if free not enough) | ~₹500 (covers 10K calls/month) |
| **Total** | **~₹630** |

Compare to Gong: ₹8,00,000 / year = ₹67,000 / month. **You save 99%.**

## Next step

[→ Pipeline scripts](../02-pipeline/)
