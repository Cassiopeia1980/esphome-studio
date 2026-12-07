"""Die Version in const.py und manifest.json muss übereinstimmen."""
import json
import re
from pathlib import Path

PKG = Path(__file__).resolve().parent.parent / "custom_components" / "esphome_studio"


def test_version_consistent() -> None:
    manifest = json.loads((PKG / "manifest.json").read_text(encoding="utf-8"))["version"]
    const = re.search(r'^VERSION = "([^"]+)"', (PKG / "const.py").read_text(encoding="utf-8"), re.M).group(1)
    assert const == manifest
