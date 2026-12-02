---
description: Run the Souq artifact verification gate before upload
---

Run `python3 verify.py` in the repo root. Report the result as PASS or FAIL. If it fails, identify the failing builder, `node --check` error, duplicate block ID, or generated-file drift; fix the source builder and regenerate artifacts before any upload. Do not publish or upload anything from this command.
