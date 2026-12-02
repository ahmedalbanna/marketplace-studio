---
description: Preflight and upload Souq Studio pages and app files
---

Preflight and upload the Souq marketplace artifacts:

1. Run `python3 verify.py`; stop on any failure or generated-file drift.
2. Source `.env` in the shell without printing or committing it.
3. Run `frappectl -s marketplace auth whoami` and require `Administrator` with `read_only: false`. If it does not match, stop and ask the user to run `frappectl auth login https://albannaerp.com --writable`.
4. Run `./upload.sh`.
5. Report uploaded page IDs and any failures. Never create, change, or reset users, passwords, or API keys.
