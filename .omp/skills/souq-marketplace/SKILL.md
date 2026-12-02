---
name: souq-marketplace
description: Build, verify, upload, and browser-QA the Souq Yemen Frappe Studio marketplace pages in this repo. Use for page edits, artifact regeneration, frappectl uploads, and Arabic-first RTL regression checks.
---

# Souq marketplace workflow

Canonical page map, IDs, and hard rules live in `/home/ahmed/marketplace-studio/AGENTS.md`. Read that file when a task needs exact page IDs, routes, or upload constraints.

## Build and regenerate

1. Edit the relevant `build_*.py` builder under the repo root; page JSON is generated, not hand-authored.
2. Run the suite builder, then regenerate payloads and shared app files:
   ```bash
   python3 build_<suite>.py
   python3 make_updates.py
   python3 make_store_file.py
   python3 validate.py
   ```
3. Run the full gate before upload:
   ```bash
   python3 verify.py
   ```
   It rebuilds every artifact, checks page scripts with `node --check`, and fails on generated-file drift. Treat drift as a failure, not a warning.

`data.js` is Studio App File `kp6obo2h98`; `store.js` is `3lhariqsjt`. Regenerate their payloads with `make_store_file.py` / `make_file_doc.py`.

## Upload

1. Source credentials without printing or committing them:
   ```bash
   set -a; . ./.env; set +a
   ```
2. Confirm the writable account:
   ```bash
   frappectl -s marketplace auth whoami
   ```
   Require `Administrator` with `read_only: false`. If not, stop and ask the user to run `frappectl auth login https://albannaerp.com --writable`.
3. Prefer `./upload.sh`; it sources `.env`, reruns `verify.py`, checks auth, and uploads all payloads.
4. Manual equivalents:
   ```bash
   frappectl -s marketplace doc update "Studio Page" <page-id> --input <name>_update.json
   frappectl -s marketplace doc update "Studio App File" kp6obo2h98 --input file_doc.json
   frappectl -s marketplace doc update "Studio App File" 3lhariqsjt --input store_file.json
   ```
5. Update JSON must be written with `ensure_ascii: true`. Raw Arabic in `--input` files breaks Windows cp1252.
6. Create new Studio pages one at a time; retry individual creates after transient HTTP 502.

## Browser QA

- Preview base: `https://albanna.albannatech.dpdns.org/dev/marketplace/...`.
- Check Arabic-first RTL at 1440x900, 768x1024, and 390x844.
- Pass condition: expected title and Arabic body marker, no 404/not-found text, no app-level errors, and `document.documentElement.scrollWidth <= innerWidth + 1`.
- Ignore external Cloudflare/DNS noise, socket.io 400s, and generic `400 ()`; only app-level errors count.
- Reuse a named regression tab when driving browser automation, but keep each eval short; long single runs can close the tab.
- Reset mock state after flow testing by clearing `localStorage` key `souq_marketplace_state_v1` and reloading. Seed state uses `version: 2`; mismatched payloads fall back to seed.

## Pitfalls

- Structural edits shift block IDs and force dependent-page re-uploads (for example Store → Checkout).
- Computed counters are preferred over hardcoded values; keep static labels such as `الكل (3)` only where no state source exists.
- The site profile is `marketplace`; leave the old `albanna` profile / `https://albannaerp.com` intact.
- Final reports list every changed page with its `/dev/marketplace/...` preview link.
