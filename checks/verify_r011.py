"""Account for the r011 extension, then verify the two-desk examples."""
from pathlib import Path
import re
import subprocess
import sys


ROOT = Path(__file__).resolve().parents[1]
EDITION = ROOT / "editions/0.6.8"
FULL = EDITION / "TRACE-0.6.8-AI-SPINE-r011.md"
CORE = EDITION / "TRACE-0.6.8-core-r011.md"
PRIOR = EDITION / "TRACE-0.6.8-AI-SPINE-r010.md"
QUESTION = "Can they coordinate using only what reaches each of them in time?"
START = '<a id="one-call"></a>'
END = '<a id="new-possibilities"></a>'


def require(ok, message):
    if not ok:
        raise ValueError(message)


def check(text, core, prior):
    require(text.count(START) == text.count(END) == 1, "Check the two-desk boundaries")
    before, _, rest = text.partition(START)
    new, _, after = rest.partition(END)
    for item in ("exactly one call", "unanswered attempt counts", "Send the agreed text",
                 "Any two rows", "14:59:30", "14:59:31", "If a transfer can be lost",
                 "before promising", "Check the attempt", r"\bigcap_{h\in C}P_h",
                 "Try three desks", "../../examples/one_call.py"):
        require(item in new, f"Review the new example near {item}")
    recovered = before + END + after
    for current, original in (
        ("full AI spine · r011", "full AI spine · r010"),
        ("artifact_id = " + FULL.stem, "artifact_id = " + PRIOR.stem),
        ("supersedes = " + PRIOR.stem, "supersedes = TRACE-0.6.8-AI-SPINE-r009"),
        (" " + QUESTION, ""),
        (" · [Coordinate a single call](#one-call)", ""),
    ):
        require(recovered.count(current) == 1, f"Check the edit near {current}")
        recovered = recovered.replace(current, original, 1)
    require(recovered == prior, "Unaccounted change to r010")
    opening, marker, _ = text.partition("\n\n[Work a decision]")
    body = opening.partition("\n\n")[2].replace("](#", "](" + FULL.name + "#")
    require(marker and QUESTION in body and core == "# TRACE 0.6.8 · r011\n\n" + body + "\n",
            "Standalone core differs")
    ids = re.findall(r'<a id="([^"]+)"></a>', text)
    links = re.findall(r'\]\(#([^)]+)\)', text)
    require(len(ids) == len(set(ids)) and set(links) <= set(ids), "Invalid internal route")
    return len(ids), len(links)


def verify_revision():
    counts = check(*(p.read_bytes().decode("utf-8") for p in (FULL, CORE, PRIOR)))
    print("r011: %d anchors, %d links, exact recovery of r010 and matching core." % counts)
    for suite in ("test_one_call.py", "test_r011.py"):
        subprocess.run([sys.executable, "-B", "-m", "unittest", "discover", "-s", "checks",
                        "-p", suite], cwd=ROOT, check=True)


if __name__ == "__main__":
    verify_revision()
