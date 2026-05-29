# Step 2 — Whisper transcription (audio → text)

10 minutes. Free. Runs on your Mac or any Linux box.

## What this does

Takes each call recording from Google Drive, converts speech to text. Handles Hindi, English, and Hinglish reliably. Outputs a clean `.txt` file you can pipe into Gemini.

## Install on Mac (recommended)

```bash
# 1. Install Homebrew (if you don't already have it)
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"

# 2. Install Python + ffmpeg (Whisper needs both)
brew install python ffmpeg

# 3. Install Whisper itself
pip3 install -U openai-whisper

# 4. Verify
whisper --help
```

If `whisper --help` prints a long list of options — you're done.

## Install on Linux VPS (₹400/month route)

If you don't want to keep your Mac on overnight, a Hetzner / DigitalOcean VPS works:

```bash
# Ubuntu 22.04+
sudo apt update && sudo apt install -y python3 python3-pip ffmpeg
pip3 install -U openai-whisper
```

## Sync Drive folder to your Mac/VPS

You need the audio files locally before Whisper can transcribe them. Two ways:

### Option A — Google Drive desktop app (Mac, easiest)
- Install Google Drive for desktop
- Sign in with the same account Cube ACR uploads to
- Choose "Mirror files" → your Drive folder appears at `~/Library/CloudStorage/GoogleDrive-<email>/My Drive/`
- Done — files auto-appear on your Mac within minutes of Cube ACR uploading them

### Option B — `rclone` (Linux VPS or Mac headless)
- Install rclone: `brew install rclone` or `sudo apt install rclone`
- Run `rclone config` and follow prompts to connect Google Drive
- Pull files nightly: `rclone sync gdrive:SalesCalls-2026 ~/sales-recordings`
- Schedule with cron: `0 2 * * * rclone sync gdrive:SalesCalls-2026 ~/sales-recordings` (runs at 2 AM)

## Run Whisper on yesterday's calls

Use the [transcribe.sh](../02-pipeline/transcribe.sh) script in this repo:

```bash
./02-pipeline/transcribe.sh ~/sales-recordings/2026-05-28
```

What this does:
1. Loops through every `.mp3` / `.m4a` / `.wav` file in the folder
2. Runs `whisper <file> --model medium --language Hindi --task transcribe`
3. Saves a `.txt` file next to each audio file
4. Skips files that already have a `.txt` next to them (idempotent — safe to re-run)

## Whisper model size — which to use

| Model | Size | Accuracy | Speed (Mac M-series, 1 min audio) |
|---|---|---|---|
| `tiny` | 75 MB | OK for clear English | ~5 sec |
| `base` | 142 MB | OK for English, weak on Hindi | ~10 sec |
| `small` | 466 MB | Decent for Hindi | ~30 sec |
| **`medium`** | **1.5 GB** | **Best for Hinglish + Indian accents** | **~1 min** |
| `large` | 3 GB | Marginal improvement over medium for our use | ~3 min |

Use **medium**. It's the sweet spot. The script defaults to medium.

## Speed math

| Setup | 1 call (avg 5 min) | 100 calls/day |
|---|---|---|
| Mac M2 with `medium` | ~3 min transcribe time | ~5 hours overnight |
| Linux VPS (8 vCPU) with `medium` | ~4 min | ~7 hours overnight |
| Mac M-series with `medium` + Metal acceleration | ~1 min | **~2 hours overnight** ⭐ |

For 50-100 calls/day, an overnight cron job on your Mac handles it without you noticing. Sets up once, runs forever.

## Cost

| Item | Cost |
|---|---|
| Whisper itself | Free (open source, MIT license) |
| Compute | If you use your existing Mac: ₹0. If VPS: ~₹400/month for 4 vCPU box. |
| API equivalent (DON'T do this) | Whisper-via-OpenAI-API: ~$0.006/min = ~₹2,500/month for 50 calls/day. Use the local install. |

## Verify

After running on a test file:

```bash
cat ~/sales-recordings/2026-05-28/call_001.txt
```

You should see plain text of what was said on the call. Hindi/Hinglish words come out in Devanagari (e.g., "हाँ भैया मैं अगले हफ्ते लूँगा").

If you want the output in Latin script (Hinglish style: "Haan bhaiya main agle hafte lunga") — use `--task translate` instead, which gives English. Or use the `build_karaoke_ass.py`-style transliterator if you need Latin Hindi specifically. (See repo issues for that workflow.)

## Next step

[→ Step 3: Gemini analysis](./gemini-setup.md)
