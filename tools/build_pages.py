#!/usr/bin/env python3
"""Build the generated pages of the site from the parts in docs/guide/.

Writes docs/whole-guide.md (all parts joined) and docs/index.md (the front
page: docs/_front.md followed by a table of contents with a link to every
part and section). Run it after editing any part:

    python tools/build_pages.py
"""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs"
parts = sorted((DOCS / "guide").glob("*.md"), key=lambda p: (p.name.startswith("appendix"), p.name))


def slug(title):
    """The anchor that the site gives a heading."""
    s = re.sub(r"[^\w\s-]", "", title.replace("*", "")).strip().lower()
    return re.sub(r"[-\s]+", "-", s)


whole = ["# The whole guide on one page\n"]
toc = []
for p in parts:
    text = p.read_text()
    # one level deeper, and links written from docs/guide/ made to work from docs/
    whole.append(re.sub(r"^(#+) ", r"#\1 ", text, flags=re.M).replace("](../", "]("))
    for level, title in re.findall(r"^(#{1,2}) (.+)$", text, flags=re.M):
        if level == "#":
            toc.append(f"- [{title}](guide/{p.name})")
        else:
            toc.append(f"    - [{title}](guide/{p.name}#{slug(title)})")
(DOCS / "whole-guide.md").write_text("\n".join(whole))
front = (DOCS / "_front.md").read_text().rstrip()
(DOCS / "index.md").write_text(front + "\n\n## Contents\n\n" + "\n".join(toc) + "\n")
print(f"{len(parts)} parts, {sum(len(p.read_text().split()) for p in parts)} words")
