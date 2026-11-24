# Souq Yemen — Frappe Studio marketplace (mock prototype)

This folder holds the source-of-truth build files for the custom Frappe Studio app
`marketplace`: an Arabic-first (RTL), responsive Souq Yemen marketplace prototype.
Pages preview at `https://albanna.albannatech.dpdns.org/dev/marketplace/...`.

## Scope and constraints

- This is a **mock / local-only prototype**. Catalog data lives in `data.js`, shared
  reactive state in `store.js` (persisted to `localStorage` under
  `souq_marketplace_state_v1` with `version: 2`; mismatched payloads fall back to seed).
  There are no backend DocTypes, no server-side orders, and no published build.
- Publishing/building and wiring real backend data are separate decisions — do not
  do them unless explicitly asked.
- **Never create or change users, passwords, or API keys.**
- Site profile: `marketplace` → `https://albanna.albannatech.dpdns.org`. The old
  `albanna` profile / `https://albannaerp.com` stays intact.
- Before any upload, confirm `frappectl -s marketplace auth whoami` reports
  `Administrator` with `read_only:false`. If not logged in, stop and ask the user to
  run `frappectl auth login https://albannaerp.com --writable`.
- Local CLI credentials live in gitignored `.env`. Load them in a shell with
  `set -a; . ./.env; set +a` before running `frappectl` commands; never commit the file.

## File layout

| File | Purpose |
| --- | --- |
| `common.py` | Shared shell, helpers (`div`, `text`, `icon`, `run`, `phone_shell`), `write_page` |
| `build_*.py` | Page builders, grouped by suite (home, explore, product, cart, flows, extra, account, vendor, admin) |
| `*_page.json` | Complete Studio Page documents used to create pages |
| `*_update.json` | ASCII-escaped payloads used to update existing pages |
| `make_updates.py` | Regenerates all `*_update.json` from `*_page.json` |
| `make_store_file.py` / `make_file_doc.py` | Regenerate the shared App File upload payloads |
| `validate.py` | Checks for duplicate block IDs and emits `*.json.mjs` files for syntax checks |
| `verify.py` | Rebuilds all artifacts, checks page scripts with `node --check`, and fails if generated files drift |
| `upload.sh` | Sources `.env`, verifies artifacts, checks auth, then uploads all page and app-file payloads |
| `data.js` | Shared mock catalog — Studio App File `kp6obo2h98` |
| `store.js` | Shared reactive state and actions — Studio App File `3lhariqsjt` |
| `qa_*.png`, `shot_*.png` | Browser verification screenshots |

## Mock state and flows

- `store.js` persists all mock state under `souq_marketplace_state_v1`. A payload
  with a different `version` is ignored and the seed state is used.
- The floating **إعادة تعيين** control clears the key and reloads the page.
- Vendor product submission enters `adminApprovalQueue`. Admin approval syncs
  the vendor product status and publishes approved items to the shared catalog.
- Vendor KYC submission enters `adminKycQueue`. Admin decisions sync back to
  `kycStatus`, including `needs_info`.
- Review submissions are saved in `reviews`; product ratings and counts are
  recalculated from the base values plus saved reviews.
- Buyer disputes are saved in `disputes` and resolved from `/admin/disputes/:id`.

## Build and upload workflow

Linux (this workspace):

```bash
python3 verify.py
```

This runs every `build_*.py`, regenerates the payloads, validates block IDs, checks
scripts with `node --check`, and fails when generated files differ from HEAD.

For a full upload:

```bash
./upload.sh
```

It sources `.env`, runs `verify.py`, refuses unless `whoami` is `Administrator`
with `read_only:false`, then uploads every `*_update.json` and both app files.

PowerShell, from this folder:

```powershell
$env:PYTHONIOENCODING='utf-8'
python build_<suite>.py
python make_updates.py
python make_store_file.py
python validate.py
node --check <page>_page.json.mjs
```

Then upload:

```powershell
frappectl -s marketplace doc update "Studio Page" <page-id> --input <name>_update.json
frappectl -s marketplace doc update "Studio App File" kp6obo2h98 --input file_doc.json
frappectl -s marketplace doc update "Studio App File" 3lhariqsjt --input store_file.json
```

Create new pages **one at a time**:

```powershell
frappectl -s marketplace doc create "Studio Page" --input <name>_page.json --set page_name=<slug>
```

Studio autonames pages as `page-<8hex>`. Batched creates have hit transient HTTP 502;
retry individually if that happens. Update JSON must be written with
`ensure_ascii=True` — raw Arabic in a `--input` file caused a Windows cp1252 decode error.

## Conventions

- Arabic-first RTL layout; verify desktop (1440×900), tablet (768×1024) and mobile
  (390×844) with no horizontal overflow.
- `text()` has no `visibility` argument — wrap it in a `div` with `visibility`.
- `setup({ route, router })` exposes `route.params?.id` for dynamic routes.
- Browser verification uses the browse MCP. Ignore external Cloudflare/DNS noise,
  socket.io 400s and generic `400 ()`; only app-level errors count.
- Reset mock `localStorage` to seed after any browser flow testing.
- Final reports must list changed pages with preview links under
  `https://albanna.albannatech.dpdns.org/dev/marketplace/...`.

## Page map (26 pages)

| Page | ID | Route |
| --- | --- | --- |
| Home | page-e53831f2 | `/home` |
| Explore | page-5388946e | `/explore` |
| Product | page-66b3a48c | `/product` |
| Cart | page-b9d8ae4f | `/cart` |
| Store | page-a8981489 | `/store` |
| Checkout | page-ac74dde6 | `/checkout` |
| Category | page-5d7618b4 | `/category/:id` |
| Wishlist | page-cf54f359 | `/wishlist` |
| Orders | page-adb9e602 | `/orders` |
| Vendor Apply | page-3d58eede | `/vendor/apply` |
| Login | page-36989ef3 | `/login` |
| OTP | page-ae6f2443 | `/otp` |
| Register | page-0ad26df7 | `/register` |
| Address | page-28f1f3b6 | `/address` |
| Review | page-438c1b99 | `/review/:id` |
| Vendor Dashboard | page-0345c210 | `/vendor/dashboard` |
| Vendor Products | page-7650d879 | `/vendor/products` |
| Vendor Orders | page-12ac8afe | `/vendor/orders` |
| Vendor Add Product | page-a640233f | `/vendor/add-product` |
| Vendor Product Approval | page-765f4751 | `/vendor/approval` |
| Vendor KYC | page-9a8d39d6 | `/vendor/kyc` |
| Admin Dashboard | page-3d1fa036 | `/admin/dashboard` |
| Dispute Form | page-e229b5fc | `/dispute/new` |
| Dispute Resolution | page-ad744c44 | `/admin/disputes/:id` |
| Admin KYC | page-2ac7157c | `/admin/kyc` |
| Admin Product Approval | page-52c807a2 | `/admin/approval` |
