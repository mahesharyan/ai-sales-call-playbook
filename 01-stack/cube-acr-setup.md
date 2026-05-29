# Step 1 — Cube ACR (auto-record every call)

5 minutes. Free. Android only.

## What this does

Records every incoming + outgoing call on the phone — including WhatsApp + Google Meet — and uploads the audio file to Google Drive automatically. Your sales rep does nothing. The app runs silently in the background.

## Why this specifically

| | Cube ACR | Built-in recorder | Truecaller | Indian alternatives |
|---|---|---|---|---|
| Auto-records every call | ✅ | ⚠️ depends on OEM | ⚠️ limited regions | ⚠️ |
| WhatsApp call support | ✅ | ❌ | ❌ | ❌ |
| Auto-upload to Drive | ✅ | ❌ | ❌ | ❌ |
| Works on Android 10+ | ✅ | ⚠️ | ✅ | ⚠️ |
| Cost | Free (Pro for label customization, optional) | Free | Free | Free or paid |

## Install

1. Open Play Store on each rep's phone
2. Search: **Cube ACR** (look for the icon — purple cube)
3. Install
4. Open the app, grant permissions:
   - Phone (mandatory)
   - Microphone (mandatory)
   - Storage (mandatory)
   - Accessibility (for WhatsApp call recording — tap the link, enable "Cube ACR" in Accessibility settings)
   - Battery optimization → exclude Cube ACR (so Android doesn't kill it)

## Configure auto-upload to Google Drive

This is the key step that lets the analysis pipeline see the files.

1. Open Cube ACR → tap the **menu (☰)** → **Settings**
2. Scroll to **Cloud Sync**
3. Tap **Google Drive**
4. Sign in with the sales rep's Google account (or a shared `sales@yourcompany.com` if you want all reps' calls in one Drive)
5. **Auto-upload:** toggle ON
6. **Upload only on Wi-Fi:** toggle ON (saves mobile data)
7. **Folder:** create a folder like `SalesCalls-2026` so it's organized

Cube ACR will now upload every new recording to that Drive folder usually within minutes of the call ending (once on Wi-Fi).

## Verify it's working

- Make a test call to a friend (30 sec is enough)
- Open Cube ACR → see the recording listed
- Wait 5 min, connect phone to Wi-Fi
- Open Drive on your laptop → check the folder → audio file should be there

If you don't see the file after 30 min on Wi-Fi: re-check the Drive Sync settings + battery optimization.

## Important: legal / consent note for India

Indian law (Telegraph Act + state-specific rules) varies but the safe rule for sales calls:

1. Add a line to your team's onboarding contract that explicitly states "all customer calls are recorded for quality assurance"
2. Have the IVR / opening line of every call say: *"This call may be recorded for quality and training purposes."* (Just like every customer service line you've ever called.)

That covers you under most state interpretations. Don't skip this — talk to your CA / lawyer if you're in doubt.

## Cost

| Item | Cost |
|---|---|
| Cube ACR app | Free |
| Google Drive storage (15 GB free) | Free for first ~3 months at 5 reps × 50 calls/day |
| After 15 GB fills up | Google One ₹130/month for 100 GB — covers 18 months of recordings |

## Next step

[→ Step 2: Whisper transcription](./whisper-setup.md)
