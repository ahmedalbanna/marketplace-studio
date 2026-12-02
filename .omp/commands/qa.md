---
description: Run Arabic-first RTL browser QA for Souq pages
argument-hint: "[route]"
---

Browser-QA the Souq marketplace route `$ARGUMENTS` (or all changed routes if no argument is given). Check 1440x900, 768x1024, and 390x844. Each route must show its expected title and Arabic marker, contain no 404/not-found text, have no app-level errors, and satisfy `document.documentElement.scrollWidth <= innerWidth + 1`. Ignore external Cloudflare/DNS noise, socket.io 400s, and generic `400 ()`. Keep browser evals short, then clear `localStorage` key `souq_marketplace_state_v1` and reload to restore seed state. Report each viewport as PASS or FAIL with the exact failure reason.
