# Deploy guide — for ONE sales team (1-10 reps)

The DIY founder path. ~2 hours total. ₹0 ongoing cost.

## Pre-requisites

- [ ] A Mac OR a Linux laptop OR a ₹400/month VPS
- [ ] Google account (you probably already have)
- [ ] Android phone for each sales rep
- [ ] You comfortable with the terminal (or someone in your team who is)
- [ ] Your team okay with calls being recorded (one-line addition to their contract — see [Cube ACR setup](../01-stack/cube-acr-setup.md#important-legal--consent-note-for-india))

## Step 1 — Setup phase (90 min, one-time)

### A. Install on every rep's phone (5 min × N reps)
Follow [Cube ACR setup](../01-stack/cube-acr-setup.md). Critical: every rep's app uploads to **the same shared Drive folder** (use `sales@yourcompany.com` and share it with reps as editors).

### B. Install Whisper on your machine (10 min)
Follow [Whisper setup](../01-stack/whisper-setup.md).

### C. Get a Gemini API key (5 min)
Follow [Gemini setup](../01-stack/gemini-setup.md). Free tier covers 10-15 reps easily.

### D. Clone this repo (1 min)
```bash
git clone https://github.com/mahesharyan/ai-sales-call-playbook.git
cd ai-sales-call-playbook
chmod +x 02-pipeline/transcribe.sh
```

### E. Pull yesterday's calls and run one (15 min)
```bash
# Manually download one call from Drive to test
mkdir -p ~/sales-test
# Drop one .m4a into ~/sales-test

./02-pipeline/transcribe.sh ~/sales-test
python3 02-pipeline/analyze.py ~/sales-test

# Check the output
cat ~/sales-test/daily-report.md
```

If the output makes sense, you're done with setup. If anything broke, see [Troubleshooting](#troubleshooting).

## Step 2 — Automate (15 min, one-time)

### Mac: Setup nightly automation via launchd

Create `~/Library/LaunchAgents/com.aryanmaheshwari.salescalls.plist`:

```xml
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
    <key>Label</key>
    <string>com.aryanmaheshwari.salescalls</string>
    <key>ProgramArguments</key>
    <array>
        <string>/bin/bash</string>
        <string>-c</string>
        <string>cd /Users/YOU/playbook &amp;&amp; ./02-pipeline/transcribe.sh ~/sales-recordings/$(date -v-1d +%Y-%m-%d) &amp;&amp; python3 02-pipeline/analyze.py ~/sales-recordings/$(date -v-1d +%Y-%m-%d) | mail -s "Daily Sales Report" you@yourcompany.com</string>
    </array>
    <key>StartCalendarInterval</key>
    <dict>
        <key>Hour</key><integer>3</integer>
        <key>Minute</key><integer>0</integer>
    </dict>
</dict>
</plist>
```

Replace `YOU` with your username. Then:
```bash
launchctl load ~/Library/LaunchAgents/com.aryanmaheshwari.salescalls.plist
```

Done. Runs every night at 3 AM.

### Linux VPS: cron job

```bash
crontab -e
# Add:
0 3 * * *  cd /home/aryan/playbook && ./02-pipeline/transcribe.sh ~/sales-recordings/$(date -d 'yesterday' '+\%Y-\%m-\%d') && python3 02-pipeline/analyze.py ~/sales-recordings/$(date -d 'yesterday' '+\%Y-\%m-\%d')
```

## Step 3 — Daily routine (5 min/day)

Every morning at 7 AM:

1. Check inbox / Drive for `daily-report.md` (or PDF)
2. Read TL;DR + "Call these leads today" section (90 seconds)
3. Forward the "Call these leads today" section to your sales WhatsApp group
4. End of day, ask the team: "Which 8 leads did we touch from the morning list?"

That's it. You're now running call analytics at Fortune-500 quality, for ₹0/month, on a team of 1-10.

## Troubleshooting

| Problem | Fix |
|---|---|
| Whisper output is garbled English where transcript should be Hindi | Use `--language Hindi --task transcribe`, not `translate` |
| Gemini quota exceeded | You're over 1500 req/day — upgrade tier or split runs across days |
| Drive folder not syncing to Mac | Check Drive desktop app → preferences → "Mirror" vs "Stream" — use Mirror |
| Some calls aren't being recorded by Cube ACR | Battery optimization is killing it — re-check exclusion list |
| Reports too long, founder won't read | Edit `02-pipeline/analyze.py` → `build_report()` to print only the TL;DR + Top 3 follow-ups |

## What to expect in the first 2 weeks

- **Week 1:** Setup, ironing out which calls Cube ACR catches and which it misses. ~70-80% capture rate. Fix battery settings, re-do permissions.
- **Week 2:** First reports come together. You'll be shocked. The objection patterns you didn't know. The follow-ups that never happened. The rep who's secretly your best closer.
- **Week 3+:** You start making decisions based on the data. Fix one process per week. By week 6, sales is up 20-40%.

The 4.2x in the README took 30 days because the founder acted on the data. The pipeline gave him the data — he did the work of changing the team's behaviour. **The tool is the easy part. Acting on the data is the hard part.**

## When to graduate from this DIY setup

You'll outgrow it when:

- You have 15+ reps (Gemini free tier won't be enough)
- You want real-time alerts ("hot lead just hung up — call them in next 10 min")
- You want a web dashboard the team can log into
- You want CRM integration (Salesforce/HubSpot/Zoho)

When you hit any of these → check [`for-multiple-teams.md`](./for-multiple-teams.md) for the upgrade paths.

Or — message me. I do done-for-you setups at this stage. **WhatsApp: [wa.me/917905646231](https://wa.me/917905646231)**
