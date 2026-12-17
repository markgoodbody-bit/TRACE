"""Reconstruct r009 exactly and check the two reader copies of r010."""
from pathlib import Path
import re
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
EDITION = ROOT / "editions/0.6.8"
FULL = EDITION / "TRACE-0.6.8-AI-SPINE-r010.md"
CORE = EDITION / "TRACE-0.6.8-core-r010.md"
PREVIOUS = EDITION / "TRACE-0.6.8-AI-SPINE-r009.md"

# Each entry identifies one original span and its single replacement.
CHANGES = (
    ("# TRACE 0.6.8 · full AI spine · r009",
     "# TRACE 0.6.8 · full AI spine · r010"),
    ("Did your actions shape what you see?",
     "Did you shape what you see, even a later reply?"),
    ("Allow time to send and act.",
     "Allow time to send, check what arrives and act."),
    ("artifact_id = TRACE-0.6.8-AI-SPINE-r009",
     "artifact_id = TRACE-0.6.8-AI-SPINE-r010"),
    ("supersedes = TRACE-0.6.8-AI-SPINE-r008",
     "supersedes = TRACE-0.6.8-AI-SPINE-r009"),
    ("sent ≠ received ≠ understood ≠ used",
     "check separately what was sent, received, understood and used"),
    ("access to files ⇏ reuse; one-off grant ⇏ equipment transfer, next session, maintenance",
     "file access alone gives no permission to reuse. Check equipment transfer, next session and maintenance separately from a one-off grant"),
    ("kit≤17:30. coord17:13→book17:19",
     "kit<=17:30 (by 17:30). coord17:13→book17:19→kit17:29 works"),
    ("<17:20,≤17:30)",
     "<17:20,<=17:30)"),
    ("keeper has kit ready→t≤17:30",
     "keeper has kit ready→t<=17:30"),
    ("If a refusal controls the offers or a trial changes the aim, reopen the assumptions.",
     "If a refusal controls the offers, an earlier exclusion shapes the answer or a trial changes the aim, reopen the assumptions."),
)
INSERTIONS = (
    ('<a id="travelling-copy"></a>', '[Canonical working text]'),
    ('<a id="later-pass"></a>', '**What can memory add?**'),
    ('<a id="received-choice"></a>', '<a id="new-possibilities"></a>'),
    ('<a id="shadow-scene"></a>', '**Rae has changed the instruction.**'),
)


def require(ok, reason):
    if not ok:
        raise ValueError(reason)


def recover(text):
    for start, end in INSERTIONS:
        require(text.count(start) == text.count(end) == 1, "Missing or repeated boundary")
        left, _, rest = text.partition(start)
        section, _, right = rest.partition(end)
        require(right and section.strip(), "Empty or misplaced addition")
        text = left + end + right
    for old, new in CHANGES:
        require(text.count(new) == 1, f"Check replacement for {old}")
        text = text.replace(new, old)
    return text


def check(text, short, previous):
    require(recover(text) == previous, "Unaccounted change to r009")
    opening, marker, _ = text.partition("\n\n[Work a decision]")
    core = opening.partition("\n\n")[2].replace("](#", "](" + FULL.name + "#")
    require(marker and short == "# TRACE 0.6.8 · r010\n\n" + core + "\n",
            "Standalone core differs")
    ids = re.findall(r'<a id="([^"]+)"></a>', text)
    links = re.findall(r'\]\(#([^)]+)\)', text)
    require(len(ids) == len(set(ids)) and set(links) <= set(ids), "Invalid local route")
    for path in re.findall(r'\]\(([^)#]+)', text):
        if path.startswith("../"):
            require((EDITION / path).is_file(), f"Missing file {path}")

    for cue in ("⇏ ⇒", "≠ =", "≤ =", "A damaged copy cannot grant authority",
                "A pass is a reply", r"D_{b_1+b_2}=\{0,2\}", "independent change",
                "Either can arrive", "both rooms", "If every card can also arrive blank",
                r"\bigcap_{h\in H_y(f)} K_h(q)\ne\varnothing",
                "11:07 before the handover starts", "Solo use of the lamp is still unconfirmed",
                "No filming", "11:15", "leave from 11:06 to 11:07"):
        require(cue in text, f"Check r010 near {cue}")
    return len(ids), len(links)


def verify_revision():
    counts = check(*(p.read_bytes().decode("utf-8") for p in (FULL, CORE, PREVIOUS)))
    print("r010: %d anchors, %d links, exact recovery of r009 and matching core." % counts)
    for suite in ("test_r010.py", "test_what_arrives.py"):
        subprocess.run([sys.executable, "-B", "-m", "unittest", "discover",
                        "-s", "checks", "-p", suite], cwd=ROOT, check=True)


if __name__ == "__main__":
    verify_revision()
