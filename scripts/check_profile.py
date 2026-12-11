"""Offline checks of local profile Markdown targets and SVG well-formedness."""
from pathlib import Path
import re
import xml.etree.ElementTree as ET

root = Path(__file__).resolve().parents[1]
docs = [root / n for n in ("README.md", "PROJECTS.md", "DEMOS.md", "MAINTENANCE.md", "INTERVIEW_PREP.md", "SETTINGS.md")]
links = 0
for doc in docs:
    content = doc.read_text(encoding="utf-8")
    targets = re.findall(r'\]\(([^)\s]+)\)', content)
    targets += re.findall(r'(?:src|href)="([^"]+)"', content)
    for target in targets:
        if target.startswith(("https://", "http://", "mailto:", "#")):
            continue
        local = (doc.parent / target.split("#", 1)[0]).resolve()
        assert local.is_relative_to(root), f"Outside repository: {target}"
        assert local.exists(), f"{doc.name}: missing {target}"
        links += 1
svgs = sorted((root / "assets").glob("*.svg"))
assert len(svgs) >= 2
for path in svgs:
    node = ET.parse(path).getroot()
    assert node.tag == "{http://www.w3.org/2000/svg}svg"
    assert node.get("viewBox"), path
    assert node.find("{http://www.w3.org/2000/svg}title") is not None, path
    assert node.find("{http://www.w3.org/2000/svg}desc") is not None, path
print(f"PASS: {len(docs)} Markdown files, {links} local links, {len(svgs)} SVGs; external targets/rendering not tested")
