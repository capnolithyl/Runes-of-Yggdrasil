"""Render the static Shaman Balance Atlas from its editable dataset."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
data = json.loads((ROOT / "data.json").read_text(encoding="utf-8"))
template = (ROOT / "template.html").read_text(encoding="utf-8")
assert template.count("/*__DATA__*/") == 1
payload = json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
target = ROOT.parent / "docs" / "index.html"
target.parent.mkdir(exist_ok=True)
target.write_text(template.replace("/*__DATA__*/", payload), encoding="utf-8")
print(f"Rendered {len(data['matches'])} matches to {target}")
