# Deploy guide — for multiple teams / 15+ reps

When the DIY setup stops scaling. Costs and architecture change.

## You're here when one of these is true

- You have **15+ reps** across 1+ teams
- You want **real-time alerts** (hot lead just hung up → notify in 10 min)
- You want a **web dashboard** the team can log into
- You want **CRM integration** (HubSpot, Salesforce, Zoho)
- You're hitting **Gemini free tier limits** (1500 req/day)
- Reports need to go to **multiple stakeholders** with different views

## Architecture changes

### Compute moves off your Mac

| Component | Before (DIY) | After (multi-team) |
|---|---|---|
| Cube ACR recordings | Reps' phones → Drive | Reps' phones → S3 / R2 bucket |
| Transcription | Your Mac running overnight | Replicate / Modal / Banana GPU jobs |
| Analysis | Your Mac + Gemini free tier | Cloudflare Workers + Gemini Tier 1 (paid) |
| Reports | Email | Notion / Slack / web dashboard |

### Cost model changes

| Item | Per month (50 reps, 100 calls/day each) |
|---|---|
| Storage (S3) | ~₹2,500 (50 GB/month) |
| Transcription (Replicate Whisper GPU, ~$0.0005/sec) | ~₹4,000 |
| Gemini Tier 1 | ~₹3,500 |
| Cloudflare Workers (cron + analytics) | ~₹500 |
| Notion / Slack / dashboard hosting | ~₹2,000 |
| **Total** | **~₹12,500 / month for 50 reps** |

Compared to Gong: 50 reps × $200/user/month = ₹8,30,000/month. **You save 98%.**

## The two upgrade paths

### Path A — Build it yourself (3-4 weeks)

If your team has engineering capacity, here's the architecture:

```
┌─────────────────────────────────────────────────────────────┐
│                                                             │
│  Reps' phones (Cube ACR)                                    │
│   └─ S3 / R2 webhook on new file                            │
│      └─ Cloudflare Worker triggers Replicate                │
│         └─ Replicate runs Whisper, callbacks transcript     │
│            └─ Worker calls Gemini API → insights            │
│               └─ Insights → Postgres + Slack alert if hot   │
│                  └─ Daily cron aggregates → email + Notion  │
│                                                             │
└─────────────────────────────────────────────────────────────┘
```

Component-by-component:

| Component | Recommended | Why |
|---|---|---|
| Storage | Cloudflare R2 | Cheap egress, S3-compatible API |
| Queue | R2 → CF Worker via Event Notifications | Free up to 1M req/month |
| Whisper GPU | Replicate (`openai/whisper-large-v3`) | $0.0005/sec, scales infinitely |
| Gemini | gemini-2.0-flash-exp Tier 1 | Cheaper than GPT-4o for this task |
| Database | Postgres (Supabase free tier OK for ~100 reps) | Joins for dashboards |
| Real-time alerts | Slack incoming webhook | Most reps already use Slack/Telegram |
| Dashboard | Next.js + Supabase | Fastest to build |

### Path B — Done-for-you (1 week, ongoing support)

I set this up. Live in 7 business days.

What's included:
- Full S3 / R2 / Replicate / Gemini / Postgres / dashboard setup with your branding
- Slack/Telegram bot for real-time hot-lead alerts
- Weekly tuning of the analysis prompts to your industry
- Bi-weekly coaching session reading the reports with you
- All bug fixes + monitoring

Pricing:
- One-time setup: ₹50,000
- Monthly managed: ₹25,000 (covers up to 100 reps)

**Total per month at 50 reps: ~₹37,500** (including cloud costs and my time). That's ~₹750 per rep/month. Gong is ₹16,500 per rep/month.

→ **WhatsApp me:** [wa.me/917905646231](https://wa.me/917905646231)
→ Or DM `SCALE` on Instagram: [@aryanmaheshwari.ai](https://instagram.com/aryanmaheshwari.ai)

I work with 3 founders right now at this tier. Spots are limited because I do real work — not white-label SaaS.

## Honest advice on building vs. buying

| You should DIY-build (Path A) if... | You should hire me (Path B) if... |
|---|---|
| You have a senior backend engineer with 4-6 weeks of slack | Your engineers are heads-down on product |
| You're a tech-first founder who enjoys this | You're a sales/ops founder, not technical |
| You want full ownership of the stack | You want results in 7 days, not 4 weeks |
| Cost matters more than time | Time matters more than cost |
| You have 100+ reps and need full customization | You have 15-80 reps and want a proven setup |

Either way, you don't need Gong. **Both paths cost <10% of the SaaS equivalent.**

## When you outgrow even Path B

At ~200+ reps, multiple geographies, regulatory concerns (BFSI, healthcare) — you might genuinely need Gong / Chorus / a custom build.

At that point, message me anyway. I'll either help you with a custom build, or honestly say "buy Gong, here's why." I'd rather lose a client than recommend something that doesn't fit.

---

That's the playbook. Free for everyone, scalable for the few who outgrow it. Fork the repo, ship it, beat your sales targets.

**— Aryan**

[wa.me/917905646231](https://wa.me/917905646231) · [@aryanmaheshwari.ai](https://instagram.com/aryanmaheshwari.ai) · [aryanmaheshwari.com](https://aryanmaheshwari.com)
