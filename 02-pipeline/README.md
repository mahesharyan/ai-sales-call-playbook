# Pipeline — the actual code

3 working scripts. Real, runnable, MIT licensed.

## File list

| File | What it does | When you run it |
|---|---|---|
| [`transcribe.sh`](./transcribe.sh) | Bash script that transcribes all audio files in a folder using Whisper | Once per night via cron |
| [`analyze.py`](./analyze.py) | Python script that reads transcripts, calls Gemini, outputs structured JSON + a daily PDF report | Once per night, after `transcribe.sh` |
| [`report-template.md`](./report-template.md) | The Markdown template for the daily founder report | Edit once to match your brand |

## Recommended schedule

```cron
# /etc/crontab on your Mac or VPS

# 2 AM — pull yesterday's recordings from Drive
0 2 * * *  /usr/local/bin/rclone sync gdrive:SalesCalls-2026 ~/sales-recordings

# 3 AM — transcribe
0 3 * * *  /Users/aryan/playbook/02-pipeline/transcribe.sh ~/sales-recordings/$(date -v-1d +\%Y-\%m-\%d)

# 6 AM — analyze + email report to founder
0 6 * * *  python3 /Users/aryan/playbook/02-pipeline/analyze.py ~/sales-recordings/$(date -v-1d +\%Y-\%m-\%d)
```

You wake up at 7 AM. Report is already in your inbox.

## Why two scripts not one

Separation of concerns:
- `transcribe.sh` is slow but cheap (your CPU). It runs locally.
- `analyze.py` is fast but uses API quota (Gemini). It runs on the transcripts.

Splitting them means you can re-run `analyze.py` without re-transcribing if you want to tune the prompt.

## Re-running on a specific day

```bash
# Just transcribe May 28
./transcribe.sh ~/sales-recordings/2026-05-28

# Just analyze (skip transcription if already done)
python3 analyze.py ~/sales-recordings/2026-05-28

# Full re-run from scratch (deletes transcripts first)
rm ~/sales-recordings/2026-05-28/*.txt
./transcribe.sh ~/sales-recordings/2026-05-28
python3 analyze.py ~/sales-recordings/2026-05-28
```

## Output

After both scripts run on `~/sales-recordings/2026-05-28/`:

```
sales-recordings/2026-05-28/
├── call_001.m4a              # original audio (from Cube ACR)
├── call_001.txt              # transcript (from Whisper)
├── call_001.json             # insights (from Gemini)
├── ...
├── call_047.m4a
├── call_047.txt
├── call_047.json
└── daily-report.md           # aggregated report (or daily-report.pdf if you have pandoc installed)
```

Email `daily-report.pdf` to founder@yourcompany.com. Done.
