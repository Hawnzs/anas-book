# Ana's Book: rules for every change

This app is live on Ana's iPhone (Damian's mom). Her bookings exist ONLY in her phone's storage. Breaking these rules can wipe her whole book.

## Never

- Never rename the GitHub repo `Hawnzs/anas-book`, change its owner, turn off GitHub Pages, or move the app to another address. The address IS her data: a new address = an empty book.
- Never change `var KEY = 'ana-book-v1';` in `index.html`.
- Never add `localStorage.clear()`, `removeItem(KEY)`, or anything that deletes or replaces saved data without her confirming.
- Never change `start_url` / `scope` in `manifest.webmanifest`.
- Never remove or rename a field in saved data (`entries`, `clients`, `settings`, entry fields). Only add.
- Never use `--no-verify` to skip the safety check.

## Always

- Data format change: bump `DATA_VERSION` and add `MIGRATIONS[n]` in `index.html` that converts old data forward. `load()` keeps a copy of the old data before migrating.
- App files changed: bump `VERSION` in `sw.js`.
- Before pushing: `python check.py` (also runs automatically as the git pre-push hook).
- Test with existing data: load the old version, add bookings, then load the new version and confirm they are all still there.
- Log fixes in README "## Debugging log".

## Built-in safety nets (keep them)

- Unreadable saved data is parked under `ana-book-v1-unreadable-*`, never overwritten.
- Copy before migrations (`ana-book-v1-before-vN`) and before restore (`ana-book-v1-before-restore-*`).
- Rolling daily copies on the phone, last 7 days (`ana-book-v1-daily-YYYY-MM-DD`).
- Manual backup/restore in the More tab.
