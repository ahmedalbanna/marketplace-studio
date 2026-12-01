#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"

if [[ -f .env ]]; then
	set -a
	. ./.env
	set +a
fi

python3 verify.py

whoami_json=$(frappectl auth whoami --json)
read -r user read_only < <(
	printf '%s' "$whoami_json" | python3 -c 'import json,sys; d=json.load(sys.stdin); print(d.get("user", ""), str(d.get("read_only", True)).lower())'
)
if [[ "$user" != "Administrator" || "$read_only" != "false" ]]; then
	echo "Refusing upload: expected Administrator with read_only:false" >&2
	echo "$whoami_json" >&2
	exit 1
fi

pages_json=$(frappectl doc list "Studio Page" -f studio_app=marketplace --fields name,route --all --json)

while IFS=$'\t' read -r update_file page_id; do
	echo "uploading $update_file -> $page_id"
	frappectl doc update "Studio Page" "$page_id" --input "$update_file" >/dev/null
done < <(python3 - "$pages_json" <<'PY'
import glob
import json
import sys

pages = json.loads(sys.argv[1])
by_route = {page["route"]: page["name"] for page in pages}
for update in sorted(glob.glob("*_update.json")):
    base = update[: -len("_update.json")]
    with open(base + "_page.json", encoding="utf-8") as handle:
        route = json.load(handle)["route"]
    if route not in by_route:
        raise SystemExit(f"No Studio Page found for route {route}")
    print(f"{update}\t{by_route[route]}")
PY
)

frappectl doc update "Studio App File" kp6obo2h98 --input file_doc.json >/dev/null
frappectl doc update "Studio App File" 3lhariqsjt --input store_file.json >/dev/null
frappectl doc update "Studio App File" souqthm001 --input theme_file.json >/dev/null
echo "upload: complete"
