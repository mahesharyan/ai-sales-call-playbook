# The Stack — 4 free tools, one pipeline

Each tool solves one job in the pipeline. Together they replace ₹8 lakh/year of enterprise SaaS.

## Overview

```
┌──────────────────────────────────────────────────────────────┐
│                   THE 4-STEP PIPELINE                        │
├──────────────────────────────────────────────────────────────┤
│                                                              │
│  Sales rep's Android phone                                   │
│  └─ Cube ACR auto-records every call                         │
│     └─ Audio files sync to Google Drive overnight            │
│                                                              │
│  Your Mac (or any laptop, or a ₹400/month VPS)               │
│  └─ Whisper transcribes each WAV → text                      │
│     └─ Gemini reads transcripts → structured insights        │
│        └─ Insights become a PDF report                       │
│           └─ Calendar reminders auto-created for follow-ups  │
│                                                              │
└──────────────────────────────────────────────────────────────┘
```

## Step-by-step setup guides

| # | Tool | What it does | Time |
|---|---|---|---|
| 1 | [Cube ACR](./cube-acr-setup.md) | Records every phone + WhatsApp call automatically. Syncs to Drive. | 5 min |
| 2 | [Whisper](./whisper-setup.md) | Transcribes Hindi + English + Hinglish speech to text. Runs locally. | 10 min |
| 3 | [Gemini API](./gemini-setup.md) | Reads transcripts. Extracts objections, intent, follow-ups. | 5 min |
| 4 | Google Calendar | Auto-creates follow-up events for each rep. Optional but high-leverage. | included |

Do them in order. Each setup guide assumes the previous one is done.

## Hardware needed

- 1 Android phone per sales rep (any phone, even ₹8K Redmi)
- 1 Mac or Linux laptop OR a ₹400/month VPS (Hetzner / DigitalOcean) for the analysis pipeline
- That's it.

## Why these specific tools?

| Tool | Why this one |
|---|---|
| Cube ACR (not Truecaller, not built-in recorder) | Only one that auto-syncs to Drive + handles WhatsApp calls reliably + works on Android 10+. Free. |
| Whisper (not Google STT, not AssemblyAI) | Only one that handles Hindi + Hinglish well + runs offline + costs ₹0. Other STT services charge per minute and choke on code-switching. |
| Gemini (not GPT, not Claude) | Best free tier — ~1500 requests/day at no cost. GPT/Claude charge from token 1. Quality is comparable for this use case. |
| Google Calendar (not Outlook, not Notion) | Most sales reps already use it. Zero training overhead. |

You can swap any of these later. The pipeline is modular — file in, file out.
