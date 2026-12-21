# Shiv Stone Leads Search — Stage 1

A mobile-first installable PWA starter for managing Akik/Agate buyer leads. It can be opened on Android Chrome and installed to the home screen after hosting over HTTPS.

## Stage 1 features
- Add, edit and delete buyer leads
- Country, buyer type, product interest, email, phone, website, status, priority and notes
- Search and filter leads
- WhatsApp link for a saved phone number
- CSV export and JSON backup/restore
- Local browser storage and offline app shell (after first online load)

## Important limitation
Stage 1 does **not** perform automatic internet/AI lead discovery. Stage 2 requires approved search/data providers, server-side API keys, deduplication and verification. Do not put API keys in the Android app or browser code.

## Install on Android (no laptop required)
1. Upload these files to a GitHub repository using github.com in Chrome (or another HTTPS static host).
2. In the repository, enable **Settings → Pages → Deploy from a branch**, select `main` and `/ (root)`.
3. Open the published HTTPS Pages URL in Android Chrome.
4. Chrome menu (⋮) → **Add to Home screen** or **Install app**.
5. Leads are stored on that device/browser. Use Backup regularly; clearing Chrome site data can remove local leads.

## Project files
- `index.html` — app UI and local lead logic
- `manifest.webmanifest` — install metadata
- `sw.js` — service worker cache
- `icon.svg` — app icon

## Stage 2 planned
Backend API, approved web search connector, buyer-intent classification, source URLs, deduplication, scheduled scans, and cloud sync. The 100/day target is a search target, not a guarantee of 100 verified buyers.
