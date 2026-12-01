import json
from pathlib import Path

HERE = Path(__file__).parent
doc = {
    "studio_app": "marketplace",
    "file_path": "theme.css",
    "content": (HERE / "theme.css").read_text(encoding="utf-8"),
}
(HERE / "theme_file.json").write_text(json.dumps(doc, indent=2), encoding="utf-8")
print("ok")
