"""Reconstruct each pre-r007 text from its successor and compare exact UTF-8 bytes."""
import argparse
from hashlib import sha256
from pathlib import Path
import re


EDITION = Path(__file__).resolve().parents[1] / "editions/0.6.8"
PARENTS = {
    "AI-SPINE": "d9a6375971fc2c4c43cc9091360ea807a2348641cf6cdd2faa1f592322cb7f23",
    "working": "40cafabe0bf6667fd384d6b7459228843ed0233f2bbf32167935598a4b180b5d",
    "short": "9c396e75c097434213365756ca8006078258b7cad43263b15d2c846718aff82c",
}
PINNED_R007 = {
    "AI-SPINE": "5640aa96f16346866f9ec32370ace431b8e36660e6ab91ac56668dd16df9ebf1",
    "working": "3be8b627303d91144d937d33abb12df7022626424a875ec66438936118d784cb",
    "short": "379547c330998306f06ae5963d5e6441d845f9e852e02093afdbdd253cb1c2e5"
}
OPEN = "**Could our rule make its prediction come true?**"
CASE = '<a id="forecast-and-choice"></a>'
MATH = '<a id="forecast-replay"></a>'
NEXT = {
    "AI-SPINE": ("b39", "fn07"),
    "working": ("book-what-if-the-desk-has-already-promised-a-slot",
                "found-7-recursive-refinement-make-compression-answerable"),
    "short": ("act",),
}


def require(condition, reason):
    if not condition:
        raise ValueError(reason)


def remove(source, start, end):
    require(source.count(start) == source.count(end) == 1, f"Expected unique {start} and {end}")
    left, _, tail = source.partition(start)
    inserted, marker, right = tail.partition(end)
    require(marker and inserted.endswith("\n\n"), f"Unexpected boundary at {start}")
    return left + marker + right


def recover(kind, source):
    require(source.count(OPEN) == 1, "Missing or duplicate opening question")
    source = re.sub(re.escape(OPEN) + r"[^\n]+\n\n", "", source)
    for start, after in zip((CASE, MATH), NEXT[kind]):
        source = remove(source, start, f'<a id="{after}"></a>')
    # Reverse only the three identity fields, or the working manuscript title.
    replacements = {
        "AI-SPINE": [
            ("# TRACE 0.6.8 · full AI spine · r007", "# TRACE 0.6.8 · full AI spine · r006"),
            ("artifact_id = TRACE-0.6.8-AI-SPINE-r007", "artifact_id = TRACE-0.6.8-AI-SPINE-r006"),
            ("supersedes = TRACE-0.6.8-AI-SPINE-r006", "supersedes = TRACE-0.6.8-AI-SPINE-r005")],
        "working": [("# TRACE 0.6.8 · working manuscript with the r007 extension",
                     "# TRACE 0.6.8 · working manuscript with the r006 extension")],
        "short": [],
    }
    for new, old in replacements[kind]:
        require(source.count(new) == 1, f"Missing or duplicate {new}")
        source = source.replace(new, old)
    recovered = source.encode("utf-8")
    require(sha256(recovered).hexdigest() == PARENTS[kind], f"Earlier {kind} content changed")
    return recovered


def verify(kind, path):
    text = path.read_bytes().decode("utf-8")
    earlier = recover(kind, text)
    if kind != "short":
        kept = EDITION / f"TRACE-0.6.8-{kind}-r006.md"
        require(earlier == kept.read_bytes(), f"Check retained parent {kept.name}")
    ids = re.findall(r'<a id="([^"]+)"', text)
    links = re.findall(r"\]\(#([^)]+)\)", text)
    require(len(ids) == len(set(ids)), "Duplicate anchors")
    require(not set(links)-set(ids), f"Missing destinations {set(links)-set(ids)}")
    require("forecast-and-choice" in links, "Missing decision route")
    print(f"{path.name}: recovered {len(earlier)} prior bytes. {len(ids)} anchors, {len(links)} internal links.")
    return text


def verify_revision(short=None):
    spine = verify("AI-SPINE", EDITION / "TRACE-0.6.8-AI-SPINE-r007.md")
    long = verify("working", EDITION / "TRACE-0.6.8-working-r007.md")
    versions = [spine, long]
    if short:
        versions.append(verify("short", short))

    def passage(text, start, end):
        _, marker, tail = text.partition(start)
        part, stop, _ = tail.partition(end)
        require(marker and part and stop, f"Missing passage between {start} and {end}")
        return part

    require(len({passage(t, OPEN, "\n\n") for t in versions}) == 1, "Different opening questions")
    require(len({passage(t, CASE, "\n\n[Replay the forecast]") for t in (spine, long)}) == 1,
            "Different workshop cases")
    require(passage(spine, MATH, "\n\n**What can memory add?") ==
            passage(long, MATH, '\n\n<a id="memory-and-choice">'), "Different score calculations")
    for body, end, count in [(spine, "fn07", 2),
                             (long, "found-7-recursive-refinement-make-compression-answerable", 4)]:
        added = passage(body, MATH, f'<a id="{end}"></a>')
        require(added.splitlines().count("$$") == 2*count and "$" not in added.splitlines(),
                "Check display maths delimiters")
        require("57.63%" in added and "99%" in added, "Check the two distinct prediction targets")

    for kind, text in zip(("AI-SPINE", "working", "short"), versions):
        require(sha256(text.encode("utf-8")).hexdigest() == PINNED_R007[kind],
                f"Changed r007 {kind}. Supply its exact historical bytes.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--short", type=Path, help="Matching AI-first revision from the separate working branch")
    verify_revision(parser.parse_args().short)
