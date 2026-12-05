"""MkDocs hook: turn mentions of sections, parts and the appendix into links.

The guide's text says "Section 33", "Sections 5, 33 and 34", "Part VII" or
"Appendix A" in plain words, so that it reads the same on GitHub, in the
single-page version and in any copy. When the site is built, this hook links
each number to the heading it names. The source files are not changed.

Left alone: headings, code, text that is already a link, and mentions of a
section in another work ("Section 4 of Belinkov (2022)").
"""
import posixpath
import re

from markdown.extensions.toc import slugify

SECTIONS = {}  # "33" -> (src_uri, anchor)
PARTS = {}     # "VII" -> (src_uri, anchor)
APPENDICES = {}  # "A" -> (src_uri, anchor)

# Lines are wrapped, so a list can run over a line break.
SEP = r"(?:,\s+|\s+and\s+|\s+or\s+|\s+to\s+|–)"
ROM = r"(?:VIII|VII|VI|IV|IX|III|II|I|V|X)"
NOT_OTHER = r"(?!\s+of\b)"  # "Section 4 of Belinkov (2022)" is someone else's
SEC_RE = re.compile(r"\b(Sections?)\s+((?>\d+(?:" + SEP + r"\d+)*))(?!\d)" + NOT_OTHER)
PART_RE = re.compile(r"\b(Parts?)\s+((?>" + ROM + r"(?:" + SEP + ROM + r")*))\b" + NOT_OTHER)
APP_RE = re.compile(r"\b(Appendix)\s+([A-Z])\b" + NOT_OTHER)
# Text that is never rewritten: fenced code, headings, inline code, links.
PROTECT = re.compile(r"(```.*?```|^#[^\n]*$|`[^`\n]*`|\[[^\]]*\]\([^)]*\))", re.M | re.S)
SKIP_PAGES = {"references.md", "changelog.md"}


def anchor(title):
    return slugify(re.sub(r"[*`]", "", title).strip(), "-")


def on_files(files, config):
    SECTIONS.clear(); PARTS.clear(); APPENDICES.clear()
    for f in files.documentation_pages():
        if not f.src_uri.startswith("guide/"):
            continue
        text = open(f.abs_src_path, encoding="utf-8").read()
        for level, title in re.findall(r"^(#{1,2}) (.+)$", text, flags=re.M):
            m = re.match(r"(\d+)\. ", title)
            if level == "##" and m:
                SECTIONS[m.group(1)] = (f.src_uri, anchor(title))
            m = re.match(r"Part ([IVX]+)\. ", title)
            if level == "#" and m:
                PARTS[m.group(1)] = (f.src_uri, anchor(title))
            m = re.match(r"Appendix ([A-Z])\. ", title)
            if level == "#" and m:
                APPENDICES[m.group(1)] = (f.src_uri, anchor(title))
    return files


def _href(target, page_uri):
    src, frag = target
    if page_uri == "whole-guide.md" or src == page_uri:
        return "#" + frag
    rel = posixpath.relpath(src, posixpath.dirname(page_uri) or ".")
    return f"{rel}#{frag}"


def _link_list(word, items, table, page_uri):
    """'Sections 5, 33 and 34' -> 'Sections [5](..), [33](..) and [34](..)'.
    A single item links the word with it: '[Section 33](..)'."""
    parts = re.split("(" + SEP + ")", items)
    if len(parts) == 1:
        t = table.get(items)
        return f"[{word} {items}]({_href(t, page_uri)})" if t else None
    if not any(table.get(p) for p in parts):
        return None
    out = []
    for p in parts:
        t = table.get(p)
        if re.fullmatch(SEP, p) or t is None:
            out.append(p)
        else:
            out.append(f"[{p}]({_href(t, page_uri)})")
    return f"{word} " + "".join(out)


def _link_text(s, page_uri):
    s = SEC_RE.sub(lambda m: _link_list(m.group(1), m.group(2), SECTIONS, page_uri) or m.group(0), s)
    s = PART_RE.sub(lambda m: _link_list(m.group(1), m.group(2), PARTS, page_uri) or m.group(0), s)
    s = APP_RE.sub(lambda m: _link_list(m.group(1), m.group(2), APPENDICES, page_uri) or m.group(0), s)
    return s


def on_page_markdown(markdown, page, config, files):
    uri = page.file.src_uri
    if uri in SKIP_PAGES:
        return markdown
    pieces = PROTECT.split(markdown)
    for i in range(0, len(pieces), 2):
        pieces[i] = _link_text(pieces[i], uri)
    return "".join(pieces)
