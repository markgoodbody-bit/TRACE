"""Check six source-backed claims in a TRACE 0.6.7 AI spine or candidate draft."""

import argparse
import ast
from fractions import Fraction
import hashlib
from pathlib import Path
import re
import sys


EDITION = Path(__file__).resolve().parents[1] / "editions" / "0.6.7"
SOURCE = EDITION / "TRACE-0.6.7.md"
REFERENCE = EDITION / "TRACE-0.6.7-AI-SPINE-r001.md"
REFERENCE_SHA256 = "f9183d65e0765c96b730cc2780c5f6bd7605ea33617ce409e98b7db10021f0ca"
SOURCE_SHA256 = "7f4228bcffa6810703066e85d0dbc87271ead08104b416f26a39b3d31d9ad33b"


def one(pattern, text, label):
    matches = re.findall(pattern, text, re.MULTILINE)
    if len(matches) != 1:
        raise ValueError(f"expected one {label}, found {len(matches)}")
    return matches[0]


def expect(label, found, expected):
    if found != expected:
        raise ValueError(f"{label}: found {found!r}, expected {expected!r}")


def room(text, _source):
    # The two rooms in the manuscript give the same portal observation.
    arrow = one(r"O_reader\(entry\)\s*(\S+)\s*room dry(?=\s*;|$)", text, "portal inference")
    status = one(r"dry@20:00\s*=\s*(\S+)\s+under portal-only access\b", text, "room status")
    expect("portal evidence about dryness", (arrow, status), ("⇏", "?"))


def probability(text, source):
    rows = ((152, 40, "long40", "all timely on long"), (153, 20, "short20", "all on short"))
    for line, minutes, condition, restatement in rows:
        table_value = one(rf"^\| All are on {minutes}-minute occasions \| ([^| ]+) \|",
                          source, f"source table row for {minutes} minutes")
        row = one(rf"^@L{line}\b(.*)$", text, f"spine row @L{line}")
        value = one(rf"^\s*timely\s*⊆\s*{condition}\s*⇒\s*P\(checked\)\s*=\s*(\S+)\s*$",
                    row, f"P(checked) for {condition}")
        summary = one(rf"{restatement}\s*⇒\s*x\s*=\s*([^;\s]+)(?=\s*;|$)",
                      text, f"summary for {condition}")
        for label, claim in ((f"@L{line}", value), (restatement, summary)):
            expect(label, Fraction(claim), Fraction(table_value))


def deadlines(text, source):
    strict, inclusive = one(r"\be\s*([<≤=>≥]+)\s*h\s+strict,\s*e\s*([<≤=>≥]+)\s*h\s+inclusive(?=\s*;|$)",
                            text, "strict and inclusive boundaries")
    source_rules = one(r"A strict boundary requires \$e([^$]+?)h\$\. An inclusive boundary allows \$e([^$]+?)h\$\.",
                       source, "source boundary formulas")
    expected = tuple(operator.strip().replace(r"\le", "≤") for operator in source_rules)
    expect("strict and inclusive rules", (strict, inclusive.replace("<=", "≤")), expected)

    lesson = one(r"\bstudent enters before lesson start\s*\(\s*([<≤=>≥]+)\s*\)",
                 text, "student entry rule in the ME example")
    receipt = one(r"\btutor receives replacement request by cutoff\s*\(\s*([<≤=>≥]+)\s*\)",
                  text, "tutor receipt rule in the ME example")
    expect("student entry at lesson start", lesson, expected[0])
    expect("tutor receipt at replacement cutoff", receipt.replace("<=", "≤"), expected[1])


def replay(code, source):
    original = one(r"^~~~python[ \t]*\n([\s\S]*?)^~~~[ \t]*$", source, "source replay")
    if ast.dump(ast.parse(code)) != ast.dump(ast.parse(original)):
        raise ValueError("the ordered Python statements or assertions differ from the source replay")


def permission(text, source):
    status = one(r"\banswer pending\s*⇒\s*(\S+)(?=\s*;|$)", text, "pending permission")
    value, evidence = one(r"In the second handover the sharing claim is `([^`]+)` with evidence `([^`]+)`",
                          source, "source permission and evidence")
    expect("sharing permission while A's answer is pending", status, f"{value}/{evidence}")


def prospects(text, source):
    forecasts = one(r"was (\d+)%\. On today’s evidence it is (\d+)% if that support continues and (\d+)% if it ends",
                    source, "source forecasts for continued and ended support")
    earlier, renewed, ended = map(int, forecasts)
    for label, first, second in (("forecast trajectory", renewed, earlier),
                                 ("paired effect on same evidence", renewed, ended)):
        expression = one(rf"{label}\s+(\d+)\s*-\s*(\d+)\s*=\s*([+-]?\d+)\s*pp\b",
                         text.replace("−", "-"), label)
        expect(label, tuple(map(int, expression)), (first, second, first - second))


# Inclusive source ranges and hand-reviewed decisions apply to this exact edition.
CASES = {
    "B03": (53, 72, room),
    "B08": (144, 158, probability),
    "B15": (260, 279, deadlines),
    "B23": (379, 409, replay),
    "B24": (410, 426, permission),
    "B42": (713, 722, prospects),
}

FENCE = re.compile(r"^ {0,3}(`{3,}|~{3,})(.*)$")


def read_sections(spine):
    """Collect headings, source locators and fenced blocks in the spine's published format."""
    sections = {}
    group = "opening"
    passages = {}
    current = None
    fence = None
    lines = spine.splitlines()
    for index, line in enumerate(lines):
        if not fence:
            anchor = re.fullmatch(r'<a id="((?:b|m|fn|g|s|r)\d{2})"></a>', line)
            if anchor:
                group = anchor[1].upper()
        passages.setdefault(group, []).append(line)
        mark = FENCE.fullmatch(line)
        if fence:
            if mark and mark[1].startswith(fence) and not mark[2].strip():
                if current is not None:
                    current["blocks"].setdefault(language, []).append("\n".join(lines[start:index]))
                fence = None
            continue
        if mark:
            fence, language = mark[1], mark[2].strip()
            start = index + 1
        elif re.match(r"^#{1,3} ", line):
            header = re.match(r"^### ([A-Z]+\d{2}) · ", line)
            current = None
            if header and header[1] in CASES:
                current = {"anchor": group, "locators": [], "blocks": {}}
                sections.setdefault(header[1], []).append(current)
        elif current is not None and line.startswith("`L"):
            current["locators"].append(line.split("`")[1])
    if fence:
        raise ValueError("unclosed Markdown fence")
    return sections, passages


def review(spine, source):
    header = spine.split("\n\n", 2)[:2]
    if not re.fullmatch(r"# TRACE 0\.6\.7 · full AI spine · r\d{3,}", header[0]):
        raise ValueError("expected a numbered TRACE 0.6.7 AI spine title")
    pin = one(r"^\[Canonical working text\]\([^)]+\) · SHA-256 `([a-f0-9]{64})`$",
              "\n".join(header), "canonical source pin")
    expect("canonical source pin", pin, SOURCE_SHA256)
    return review_cases(spine, source, CASES)


def review_cases(spine, source, cases):
    sections, passages = read_sections(spine)
    lines = source.splitlines()
    findings = []
    for section, (start, end, check) in cases.items():
        try:
            copies = sections.get(section, [])
            expect("number of section headings", len(copies), 1)
            block = copies[0]
            expect("spine anchor", block["anchor"], section)
            anchor = one(r'^<a id="([^"]+)"></a>$', lines[start - 1], "source anchor")
            expect("source locator", block["locators"], [f"L{start}–{end} / {anchor}"])
            language = "python" if check is replay else "text"
            payloads = block["blocks"].get(language, [])
            expect(f"number of {language} blocks", len(payloads), 1)
            check(payloads[0], "\n".join(lines[start - 1:end]))
        except (ValueError, SyntaxError, ZeroDivisionError) as error:
            findings.append(f"{section} (manuscript L{start}–{end}): {error}")
    return findings, passages


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("candidate", nargs="?", type=Path,
                        help="draft in the 0.6.7 spine format; default: every numbered 0.6.7 spine")
    args = parser.parse_args()
    paths = [args.candidate] if args.candidate else sorted(EDITION.glob("TRACE-0.6.7-AI-SPINE-r*.md"))
    try:
        if not paths:
            raise ValueError("no numbered TRACE 0.6.7 spines found")
        raw = SOURCE.read_bytes()
        expect("local canonical SHA-256", hashlib.sha256(raw).hexdigest(), SOURCE_SHA256)
        source = raw.decode("utf-8")
        reference = REFERENCE.read_bytes()
        expect("r001 reference SHA-256", hashlib.sha256(reference).hexdigest(), REFERENCE_SHA256)
        _, original = read_sections(reference.decode("utf-8"))
    except (OSError, ValueError) as error:
        parser.exit(1, f"Source review required: {error}\n")
    failed = False
    for path in paths:
        try:
            findings, passages = review(path.read_text(encoding="utf-8"), source)
        except (OSError, ValueError) as error:
            findings, passages = [str(error)], None
        if findings:
            failed = True
            for finding in findings:
                print(f"{path.name}: review required: {finding}", file=sys.stderr)
        else:
            print(f"{path.name}: six source-backed case checks agree (B03, B08, B15, B23, B24, B42).")
        if passages is not None:
            changed = sorted(key for key in original.keys() | passages.keys()
                             if original.get(key) != passages.get(key))
            if changed:
                print("Edited passages to inspect against the source (relative to r001): " + ", ".join(changed))
            if list(original) != list(passages):
                print("The order or inventory of anchored passages also differs from r001.")
    return int(failed)


if __name__ == "__main__":
    raise SystemExit(main())
