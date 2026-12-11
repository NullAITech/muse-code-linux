"""Linux AppImage packaging, shell syntax & SVG integrity tests for muse-code-linux."""
import subprocess
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def test_shell_scripts_syntax_valid():
    for script in ("build-appimage.sh", "packaging/AppRun"):
        p = ROOT / script
        assert p.is_file(), f"Missing {script}"
        r = subprocess.run(["bash", "-n", str(p)], capture_output=True, text=True)
        assert r.returncode == 0, f"bash -n failed for {script}: {r.stderr}"


def test_desktop_entry_and_svg_assets_valid():
    desk = (ROOT / "packaging" / "muse-code.desktop").read_text(encoding="utf-8")
    assert "[Desktop Entry]" in desk
    assert "Exec=" in desk
    assert "Name=" in desk
    for svg in ("assets/hero-banner.svg", "assets/muse-mark.svg"):
        p = ROOT / svg
        if p.is_file():
            ET.fromstring(p.read_text(encoding="utf-8"))
