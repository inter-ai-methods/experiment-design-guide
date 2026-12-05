#!/usr/bin/env python3
"""Check the guide's author-year citations against references.md.

Usage:  python3 tools/check_refs.py [--list] [--context] [--stray-years]
  --list         print every citation form found, with file:line
  --context      with --list, print the surrounding text
  --stray-years  print years in the text that no citation pattern caught

Reads docs/guide/01..10, docs/guide/appendix-a-general-methods.md and
docs/examples/compute-slot-study.md (not the edit log), extracts every
author-year citation, and reports
  (a) citations with no entry in references.md, and
  (b) entries in references.md that are never cited.
Exit status is 0 only when both lists are empty.

Entry format in references.md (one line per entry):
  - **Author(s) (Year[a/b]).** Title. Venue. DOI or arXiv id. [status]
Authors are "Surname, I. I., Surname, I., & Surname, I." or a corporate
name. Year may also be "forthcoming", "in press" or "n.d.", which the
extractor accepts in the text in place of a year. An entry may be followed by an indented line
  "  - Cited in the text as: Lee 2026; Lee et al. 2026"
listing extra citation forms that the text uses for it (used where the
text's form does not match the identity; each is also a recorded
citation problem).

Matching rule: years (with letter suffix) must be equal. The surnames in
the text must equal the entry's surnames in order; with "et al." they
must be a proper prefix. A text citation that matches more than one
entry is reported as ambiguous, unless one entry lists that form under
"Cited in the text as", which then takes it.

A bare year in brackets after an earlier citation in the same paragraph,
as in "X (2026a) is ... and (2026b) ...", is attached to that citation.
The script also checks that each entry carries a status tag and that the
list is alphabetical.
"""
import re
import sys
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FILES = sorted(p for p in (ROOT / "docs" / "guide").glob("*.md")
               if re.match(r"(\d\d-|appendix-a-general-methods)", p.name)
               and "editlog" not in p.name)
FILES.append(ROOT / "docs" / "examples" / "compute-slot-study.md")
REFS = ROOT / "docs" / "references.md"
STATUSES = {"peer-reviewed", "preprint", "working paper", "report",
            "web post", "book", "manuscript"}

PARTICLE = r"(?:van der|van den|van|von|de|De|Del|Dal|Da|El|Di|Le|La)"
L = r"[^\W\d_]"          # any letter, including accented ones
SURNAME = rf"(?:{PARTICLE} )?[A-ZÀ-ÖØ-ÞŠŽČŁ]{L}*(?:['’]{L}+)?{L}*(?:-[A-ZÀ-ÖØ-ÞŠŽČŁ]{L}+)*"
INITIALS = r"(?:[A-Z]\. ?)+"
NAME = rf"(?:{INITIALS})?{SURNAME}"
AUTHORS = (rf"{NAME}(?:, {NAME})*(?:,? (?:&|and) {NAME})?"
           rf"(?:,? et al\.?)?")
YEAR = r"(?:(?:1[89]|20)\d\d[a-z]?|forthcoming|in press|n\.d\.)"
YEARS = rf"{YEAR}(?:(?:, | and | & ){YEAR})*"
CITE = re.compile(rf"(?<![\w\-])({AUTHORS})(?:'s|’s)?,? \(?({YEARS})(?![\d])")
BARE = re.compile(rf"\(({YEARS})\)")

# Capitalised words that are not surnames (sentence openers, months...).
STOP = {
    "January", "February", "March", "April", "May", "June", "July",
    "August", "September", "October", "November", "December", "Dec",
    "Nov", "Oct", "Draft", "In", "On", "The", "It", "See", "Since",
    "Section", "Sections", "Table", "Figure", "Appendix", "Study",
    "Both", "And", "But", "For", "From", "By", "As", "Of", "Part",
    "Chapter", "Version", "Until", "Before", "After", "During", "Early",
    "Late", "Mid", "Claude", "Gemini", "Neon", "Fable", "Opus", "Sonnet",
    "Haiku", "GPT", "Unlike", "Like", "Following", "Per", "Also",
}


def fold(s):
    s = unicodedata.normalize("NFKD", s)
    s = "".join(c for c in s if not unicodedata.combining(c))
    s = s.translate(str.maketrans({"ø": "o", "Ø": "O", "æ": "ae", "ł": "l", "ß": "ss"}))
    return s.replace("’", "'").lower().strip()


def split_text_authors(a):
    etal = bool(re.search(r"et al\.?$", a))
    a = re.sub(r",? et al\.?$", "", a)
    parts = re.split(r",? (?:&|and) |, ", a)
    names = [re.sub(r"['’]s$", "", re.sub(rf"^{INITIALS}", "", p).strip())
             for p in parts if p.strip()]
    return names, etal


def extract(text):
    """Yield (surnames, etal, year, raw, pos)."""
    spans = []
    for m in CITE.finditer(text):
        names, etal = split_text_authors(m.group(1))
        # drop leading non-surname words ("In 2026", "December 2026",
        # "However, Smith (2020)")
        while names and names[0] in STOP:
            names = names[1:]
        if not names or any(n in STOP for n in names):
            continue
        for y in re.findall(YEAR, m.group(2)):
            yield names, etal, y, m.group(0), m.start()
        spans.append((m.start(), m.end(), names, etal))
    # bare "(2026b)" after an earlier citation, e.g. "X (2026a) ... and (2026b)"
    for m in BARE.finditer(text):
        if any(s <= m.start() < e for s, e, _, _ in spans):
            continue
        prev = [sp for sp in spans if sp[1] <= m.start()
                and "\n\n" not in text[sp[1]:m.start()]]
        if not prev:
            yield [], False, m.group(1), m.group(0) + " [bare year, no author]", m.start()
            continue
        _, _, names, etal = prev[-1]
        for y in re.findall(YEAR, m.group(1)):
            yield names, etal, y, m.group(0) + " [bare year, attached to %s]" % " ".join(names), m.start()


def entry_surnames(auth):
    a = re.sub(r"\b[A-ZÀ-Þ]\.(?:-?[A-ZÀ-Þ]\.)*", "", auth)
    a = a.replace("et al.", "").replace("…", "")
    parts = re.split(r",|&| and ", a)
    return [p.strip() for p in parts if p.strip(" .")]


ENTRY = re.compile(rf"^- \*\*(.+?) \(({YEAR})\)\.\*\* (.*)$")
ALIAS = re.compile(r"^\s+- Cited in the text as: (.*)$")


def load_refs():
    entries, problems = [], []
    if not REFS.exists():
        return entries, ["references.md not found"]
    cur = None
    for n, line in enumerate(REFS.read_text(encoding="utf-8").splitlines(), 1):
        if line.startswith("- "):
            m = ENTRY.match(line)
            if not m:
                problems.append(f"references.md:{n}: entry does not start with '- **Author(s) (Year).**'")
                cur = None
                continue
            st = re.findall(r"\[([a-z \-]+)\]", m.group(3))
            if not any(s in STATUSES for s in st):
                problems.append(f"references.md:{n}: no valid [status] tag")
            cur = {"line": n, "authors": m.group(1), "year": m.group(2),
                   "surnames": entry_surnames(m.group(1)), "aliases": [],
                   "cited": 0, "label": f"{m.group(1)} ({m.group(2)})"}
            entries.append(cur)
        else:
            m = ALIAS.match(line)
            if m and cur:
                for a in m.group(1).split(";"):
                    a = a.strip().rstrip(".")
                    mm = re.match(rf"^(.*?),? \(?({YEAR})\)?$", a)
                    if not mm:
                        problems.append(f"references.md:{n}: cannot parse alias '{a}'")
                        continue
                    names, etal = split_text_authors(mm.group(1))
                    cur["aliases"].append(([fold(x) for x in names], etal, mm.group(2)))
    labels = [e["label"] for e in entries]
    for l in sorted(set(labels)):
        if labels.count(l) > 1:
            problems.append(f"duplicate key: {l}")
    keys = [fold(e["surnames"][0] if e["surnames"] else "") + e["year"] for e in entries]
    order = [(fold(" ".join(e["surnames"])), e["year"]) for e in entries]
    if order != sorted(order):
        for a, b in zip(order, order[1:]):
            if a > b:
                problems.append(f"not alphabetical: '{b[0]} {b[1]}' follows '{a[0]} {a[1]}'")
    return entries, problems


def matches(entry, names, etal, year):
    f = [fold(x) for x in names]
    if (f, etal, year) in entry["aliases"]:
        return True
    if year != entry["year"]:
        return False
    es = [fold(x) for x in entry["surnames"]]
    if etal:
        return len(f) < len(es) and es[:len(f)] == f
    return es == f


def main():
    show_list = "--list" in sys.argv
    show_ctx = "--context" in sys.argv
    show_years = "--stray-years" in sys.argv
    stray = []
    cites = {}
    for p in FILES:
        raw_text = p.read_text(encoding="utf-8")
        # Lines are hard-wrapped: join a paragraph's lines (same length,
        # so positions still give line numbers in the original).
        text = re.sub(r"(?<!\n)\n(?!\n)", " ", raw_text)
        if show_years:
            covered = [(m.start(), m.end()) for m in CITE.finditer(text)]
            for m in re.finditer(rf"\b{YEAR}\b", text):
                if not any(a <= m.start() < b for a, b in covered):
                    stray.append(f"{p.name}:{raw_text.count(chr(10), 0, m.start()) + 1}: ..."
                                 + text[max(0, m.start() - 70):m.end() + 15].replace("\n", " ") + "...")
        for names, etal, year, raw, pos in extract(text):
            key = (tuple(names), etal, year)
            ctx = text[max(0, pos - 60):pos + len(raw) + 20].replace("\n", " ")
            cites.setdefault(key, []).append((p.name, raw_text.count("\n", 0, pos) + 1, raw, ctx))
    entries, problems = load_refs()

    def show(key):
        names, etal, year = key
        return ", ".join(names) + (" et al." if etal else "") + f" ({year})"

    missing, ambiguous = [], []
    for key in sorted(cites, key=lambda k: (fold(" ".join(k[0])), k[2])):
        hits = [e for e in entries if matches(e, list(key[0]), key[1], key[2])]
        # a form listed under "Cited in the text as" settles an ambiguity
        fk = ([fold(x) for x in key[0]], key[1], key[2])
        named = [e for e in hits if fk in e["aliases"]]
        if named:
            hits = named
        for e in hits:
            e["cited"] += len(cites[key])
        if not hits:
            missing.append(key)
        elif len(hits) > 1:
            ambiguous.append((key, hits))
        if show_list:
            where = sorted({f"{f}:{l}" for f, l, _, _ in cites[key]})
            print(f"{show(key):60s} x{len(cites[key]):<3d} {' '.join(where)}")
            if show_ctx:
                for _, _, _, c in cites[key]:
                    print("      ..." + c + "...")
    uncited = [e for e in entries if not e["cited"]]
    if show_years:
        print("Years in the text outside any extracted citation (for a manual check):")
        for x in stray:
            print("  " + x)
        print()

    print(f"Files read: {len(FILES)}; distinct citation forms: {len(cites)}; "
          f"citation instances: {sum(len(v) for v in cites.values())}; "
          f"entries in references.md: {len(entries)}")
    print(f"\n(a) Citations with no entry in references.md: {len(missing)}")
    for key in missing:
        where = sorted({f"{f}:{l}" for f, l, _, _ in cites[key]})
        print(f"  {show(key)}  [{' '.join(where)}]")
    print(f"\n(b) Entries never cited: {len(uncited)}")
    for e in uncited:
        print(f"  references.md:{e['line']}: {e['label']}")
    print(f"\nAmbiguous citations (match more than one entry): {len(ambiguous)}")
    for key, hits in ambiguous:
        print(f"  {show(key)} -> " + " | ".join(h["label"] for h in hits))
    print(f"\nFormat problems in references.md: {len(problems)}")
    for p in problems:
        print("  " + p)
    return 0 if not (missing or uncited or ambiguous or problems) else 1


if __name__ == "__main__":
    sys.exit(main())
