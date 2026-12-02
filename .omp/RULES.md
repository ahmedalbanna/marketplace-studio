# Souq marketplace hard rules

- This is a mock, local-only prototype. Do not publish, build, or wire backend data unless explicitly asked.
- Never create, change, or reset users, passwords, or API keys.
- Before any `frappectl` upload, confirm `frappectl -s marketplace auth whoami` reports `Administrator` with `read_only: false`. If it does not, stop and ask the user to run `frappectl auth login https://albannaerp.com --writable`.
- Source `.env` in the shell before `frappectl` commands; never commit `.env`.
- Write `*_update.json` with `ensure_ascii: true`; raw Arabic in `--input` files breaks Windows cp1252.
- Create new Studio pages one at a time; retry individual creates after transient HTTP 502.
- Run `python3 verify.py` before any upload; generated-file drift is a failure.
- Verify Arabic-first RTL at 1440x900, 768x1024, and 390x844 with no horizontal overflow; reset mock `localStorage` after browser flow testing.
- Final reports list every changed page with its `/dev/marketplace/...` preview link.
