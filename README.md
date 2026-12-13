# Ana's Book

Honey-themed appointment book for Ana (nail tech), made for iPhone. A web app added to the Home Screen from Safari. No server: all data stays in the phone's browser storage (`localStorage`, key `ana-book-v1`).

- Live: https://hawnzs.github.io/anas-book/
- Repo: `Hawnzs/anas-book` (GitHub Pages from `main`, root)

## Files

- `index.html`: the whole app (views: Week, Month, Clients, More; booking sheet; client sheet)
- `sw.js`: offline cache. Bump `VERSION` when files change.
- `manifest.webmanifest`, `icon-*.png`: Home Screen icon and name. `make_icons.py` redraws the icons.
- `CLAUDE.md`: safety rules (never rename repo, never change storage key, migrations only).
- `check.py`: safety check, runs as the pre-push hook (`.githooks/pre-push`, `git config core.hooksPath .githooks`; set this again after a fresh clone).

## Features

- Week view (Sun–Sat), month view, client list (name, phone, notes, call/text, booking history)
- Bookings: client name, set type (Full set, Gel, Acrylic, Gel-X, Fill, Repair, Removal, Nail art), day, start/end time, notes
- "My plan" entries: free text with a time, shown with a dashed outline
- Time slots in 15- or 30-minute steps, 12-hour AM/PM. Default 10:00 AM–6:00 PM, button shows 6:00 AM–10:00 PM
- Overlap warning, red dots on slots that are already taken
- Backup (share sheet or download JSON) and restore
- No prices, no reminders (Damian's choice, 2026-12-12)

## Update

Edit files, bump `VERSION` in `sw.js`, then `git commit` and `git push`. The phone picks up the new version next time the app opens with internet.

## Test locally

`python -m http.server 8765` in this folder, open http://127.0.0.1:8765/ in Chrome with iPhone emulation.

## Debugging log

(none yet)
