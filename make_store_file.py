import json
from pathlib import Path

HERE = Path(__file__).parent
doc = {
    "studio_app": "marketplace",
    "file_path": "store.js",
    "content": (HERE / "store.js").read_text(encoding="utf-8"),
}
(HERE / "store_file.json").write_text(json.dumps(doc, indent=2), encoding="utf-8")
print("ok")
