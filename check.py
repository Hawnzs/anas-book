"""Safety check for Ana's Book. Runs before every push (git pre-push hook).

Fails if a change could wipe Ana's bookings or move the app to a new address.
Run by hand: python check.py
"""
import re
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).parent
REPO = "Hawnzs/anas-book"
KEY = "ana-book-v1"
errors = []

html = (HERE / "index.html").read_text(encoding="utf-8")
sw = (HERE / "sw.js").read_text(encoding="utf-8")
manifest = (HERE / "manifest.webmanifest").read_text(encoding="utf-8")

# 1. Storage key never changes
if f"var KEY = '{KEY}';" not in html:
    errors.append(f"Storage key changed. It must stay  var KEY = '{KEY}';")

# 2. Nothing that deletes her data
for bad in ["localStorage.clear(", "removeItem(KEY)", "indexedDB.deleteDatabase(", "caches.delete(KEY"]:
    if bad in html or bad in sw:
        errors.append(f"Found '{bad}': this could delete Ana's book.")
for m in re.finditer(r"removeItem\(([^)]*)\)", html):
    if "dailies" not in m.group(1):
        errors.append(f"Unexpected removeItem({m.group(1)}): only old daily copies may be removed.")

# 3. Data format can only move forward, with a migration for each step
dv = re.search(r"var DATA_VERSION = (\d+);", html)
if not dv:
    errors.append("DATA_VERSION is missing.")
else:
    n = int(dv.group(1))
    for v in range(2, n + 1):
        if not re.search(rf"\n\s*{v}\s*:\s*function", html):
            errors.append(f"DATA_VERSION is {n} but there is no MIGRATIONS[{v}].")
    try:
        old = subprocess.run(["git", "show", "origin/main:index.html"], cwd=HERE, capture_output=True, text=True, encoding="utf-8").stdout
        ov = re.search(r"var DATA_VERSION = (\d+);", old or "")
        if ov and n < int(ov.group(1)):
            errors.append(f"DATA_VERSION went down ({ov.group(1)} -> {n}). Never go back.")
    except Exception:
        pass

# 4. Address and app identity stay the same
if '"start_url": "./"' not in manifest or '"scope": "./"' not in manifest:
    errors.append("manifest start_url/scope must stay './'.")
try:
    remote = subprocess.run(["git", "remote", "get-url", "origin"], cwd=HERE, capture_output=True, text=True).stdout.strip()
    if not remote.rstrip("/").removesuffix(".git").endswith(REPO):
        errors.append(f"git remote is '{remote}', must be {REPO}. Renaming the repo changes the web address and Ana starts with an empty book.")
except Exception as e:
    errors.append(f"Could not read git remote: {e}")

# 5. Service worker version bumped when app files change
try:
    changed = subprocess.run(["git", "diff", "--name-only", "origin/main", "HEAD"], cwd=HERE, capture_output=True, text=True).stdout.split()
    app_files = {"index.html", "manifest.webmanifest", "icon-180.png", "icon-192.png", "icon-512.png"}
    if app_files & set(changed) and "sw.js" not in changed:
        errors.append("App files changed but sw.js VERSION was not bumped.")
except Exception:
    pass

if errors:
    print("SAFETY CHECK FAILED - not pushing:")
    for e in errors:
        print(" -", e)
    sys.exit(1)
print("Safety check passed.")
