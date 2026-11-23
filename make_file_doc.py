import json
from pathlib import Path

HERE = Path(__file__).parent
doc = {
    "studio_app": "marketplace",
    "file_path": "data.js",
    "content": (HERE / "data.js").read_text(encoding="utf-8"),
}
(HERE / "file_doc.json").write_text(json.dumps(doc, indent=2), encoding="utf-8")
print("ok")
