# AI Sales Call Analytics — The ₹0 Playbook for Indian Founders

> Free tools. Same insights Gong sells for ₹8 lakh/year. Built for Indian SMBs.

---

## The story

A D2C founder I worked with was missing **₹20 lakh** target every month. Sales team made 100 calls daily. Result: zero. Founder had **no idea** what the team was actually saying to customers.

We set up this pipeline.

**30 days later:** ₹85 lakh in revenue. **4.2x.** Same team. Same product. Same call volume. The only change: he could finally **see** what was happening on every call, and so could the team.

---

## What this is

A 4-step open-source pipeline that turns every sales call into automatic insights:

```
┌──────────┐    ┌──────────┐    ┌──────────┐    ┌──────────┐
│  RECORD  │ →  │TRANSCRIBE│ →  │ ANALYZE  │ →  │ SCHEDULE │
│Cube ACR  │    │ Whisper  │    │ Gemini   │    │ Calendar │
│ (free)   │    │  (free)  │    │  (free)  │    │  (free)  │
└──────────┘    └──────────┘    └──────────┘    └──────────┘
   Phone           Your Mac        Your Mac      Google Calendar
```

Every morning the founder gets a 1-page report:
- Top objections heard yesterday (with counts)
- Best closer + their winning script
- Reps who missed follow-ups (deals at risk)
- Hot leads to call today

No SaaS subscription. No vendor lock-in. **₹0** monthly cost.

---

## Why this exists

Gong, Chorus, ZoomInfo — all sell some version of this for **₹6-8 lakh per year per company.** Built for US enterprise SaaS teams on Zoom.

In India:
- 95% of B2B sales happen on phone (not Zoom)
- 95% of founders can't justify ₹8L/year on call analytics
- 100% of founders are flying blind on what their team says

This playbook bridges that. Free tools that work on Indian phone calls in Hindi, English, and Hinglish.

---

## Stack

| Step | Tool | Cost | Setup time |
|---|---|---|---|
| 1. Record every call | [Cube ACR](./01-stack/cube-acr-setup.md) (Android) | Free | 5 min |
| 2. Transcribe to text | [Whisper](./01-stack/whisper-setup.md) (OpenAI, open source) | Free | 10 min |
| 3. Extract insights | [Gemini API](./01-stack/gemini-setup.md) (Google) | Free tier covers ~500 calls/day | 5 min |
| 4. Schedule follow-ups | Google Calendar API | Free | included |

Total setup: ~30 minutes. No coding skills required to deploy.

---

## Quick start

```bash
# 1. Clone this repo
git clone https://github.com/mahesharyan/ai-sales-call-playbook.git
cd ai-sales-call-playbook

# 2. Install dependencies (Python 3 + ffmpeg + whisper)
brew install python ffmpeg
pip3 install openai-whisper google-generativeai

# 3. Set your Gemini API key (free at https://aistudio.google.com/app/apikey)
export GEMINI_API_KEY="your_key_here"

# 4. Run end-to-end on yesterday's recordings
./02-pipeline/transcribe.sh ~/Documents/CallRecordings
python3 02-pipeline/analyze.py ~/Documents/CallRecordings/transcripts
```

Output: `daily-report.pdf` in the same folder. Email it to the founder. Done.

---

## What's inside this repo

| Folder | What it contains |
|---|---|
| [`01-stack/`](./01-stack) | Setup guides for each tool with screenshots |
| [`02-pipeline/`](./02-pipeline) | Working bash + Python scripts (the actual code) |
| [`03-prompts/`](./03-prompts) | The exact Gemini prompts I use — copy these |
| [`04-sample-output/`](./04-sample-output) | Real sample report so you see what you'll get |
| [`05-deploy/`](./05-deploy) | Deploy guides for 1 team vs multiple teams |

---

## Two paths from here

### Path 1 — DIY (you're a builder)
Follow [`05-deploy/for-1-team.md`](./05-deploy/for-1-team.md). 2 hours of work. Free forever.

### Path 2 — Done-for-you (you're a founder, not a builder)
I set it up for your team. Live in 7 days. Ongoing monitoring + improvements.

→ **WhatsApp me:** [wa.me/917905646231](https://wa.me/917905646231)
→ Or DM `INFO` on Instagram: [@aryanmaheshwari.ai](https://instagram.com/aryanmaheshwari.ai)

I do this for 3 founders right now at ₹15-25K/month. Cheaper than your team's lost commissions.

---

## What this is NOT

- Not a SaaS. You own the code.
- Not a course. No upsell videos.
- Not a fake "₹0 → ₹3 lakh/month" promise. The 4.2x was a real D2C client. Your mileage will depend on what your team is actually doing wrong (and only this pipeline shows you that).
- Not for sales teams of 50+. At that scale, just buy Gong.

---

## License

MIT. Fork it. Modify it. Sell it as a service. Whatever.

I'd appreciate a star ⭐ if it helps you close more deals.

---

## Who I am

**Aryan Maheshwari** — founder, Indian, building [@ffit.io](https://ffit.io) (gym OS) and consulting Indian SMBs on AI deployment.

- IG: [@aryanmaheshwari.ai](https://instagram.com/aryanmaheshwari.ai)
- Web: [aryanmaheshwari.com](https://aryanmaheshwari.com)
- WhatsApp: [wa.me/917905646231](https://wa.me/917905646231)

Last updated: 2026-05-29 · v1.0
