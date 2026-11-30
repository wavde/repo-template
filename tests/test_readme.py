"""README checks that every project made from this template inherits.

A link to a file that doesn't exist (a chart not generated yet, a renamed notebook), a
folder in the repo layout that isn't there, or an em/en dash in tracked text fails CI.
"""

from __future__ import annotations

import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BINARY = {".png", ".jpg", ".gif", ".ico", ".parquet", ".csv", ".pkl"}


def tracked(*suffixes: str) -> list[Path]:
    out = subprocess.run(["git", "ls-files"], cwd=ROOT, capture_output=True, text=True,
                         check=True).stdout.splitlines()
    files = [ROOT / f for f in out if (ROOT / f).is_file()]
    return [f for f in files if f.suffix in suffixes] if suffixes else files


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def test_relative_links_resolve() -> None:
    broken = []
    for path in tracked(".md"):
        text = re.sub(r"<!--.*?-->", "", read(path), flags=re.DOTALL)
        for target in re.findall(r"\]\(([^)\s]+)\)", text):
            target = target.split("#")[0]
            if target and not re.match(r"[a-z]+:", target) and not (path.parent / target).exists():
                broken.append(f"{path.relative_to(ROOT)}: {target}")
    assert not broken, f"broken relative links: {broken}"


def test_repo_layout_folders_exist() -> None:
    readme = read(ROOT / "README.md")
    layout = readme[readme.index("## Repo layout"):]
    folders = re.findall("^[\u251c\u2514]\u2500\u2500 ([\\w.-]+)/", layout, re.MULTILINE)
    assert folders, "no folders found in the README's repo layout"
    assert [f for f in folders if not (ROOT / f).is_dir()] == []


def test_no_em_or_en_dashes() -> None:
    hits = [f"{p.relative_to(ROOT)}:{i}" for p in tracked() if p.suffix not in BINARY
            for i, line in enumerate(read(p).splitlines(), 1) if re.search("[\u2013\u2014]", line)]
    assert not hits, f"em/en dashes at {hits}"
