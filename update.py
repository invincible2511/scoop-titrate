"""Move bucket/titrate.json to the latest titrate-ai on PyPI; prints the new version, or nothing when already there."""

import json
import re
import sys
import urllib.request
from pathlib import Path

MANIFEST = Path(__file__).resolve().parent / "bucket" / "titrate.json"

with urllib.request.urlopen("https://pypi.org/pypi/titrate-ai/json", timeout=30) as response:
    release = json.load(response)
version = release["info"]["version"]
if not re.fullmatch(r"\d+\.\d+\.\d+", version):
    sys.exit(f"not a release version: {version}")
wheel = next(f for f in release["urls"] if f["packagetype"] == "bdist_wheel")

manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
if manifest["version"] == version:
    sys.exit(0)
manifest.update(version=version, url=f"{wheel['url']}#/titrate_ai.whl", hash=wheel["digests"]["sha256"])
MANIFEST.write_text(json.dumps(manifest, indent=4) + "\n", encoding="utf-8", newline="\n")
print(version)
