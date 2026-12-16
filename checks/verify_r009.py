"""Check r009 against r008, allowing exactly the documented body changes."""
from collections import Counter
from pathlib import Path
import re
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
EDITION = ROOT / "editions/0.6.8"
FULL = EDITION / "TRACE-0.6.8-AI-SPINE-r009.md"
CORE = EDITION / "TRACE-0.6.8-core-r009.md"
PREVIOUS = EDITION / "TRACE-0.6.8-AI-SPINE-r008.md"
MARKER = "\n\n[Work a decision]"
START = '<a id="message-in-time"></a>'
END = '<a id="new-possibilities"></a>'


def require(test, reason):
    if not test:
        raise ValueError(reason)


def prior_body(previous):
    """Remove a second copy only when the two spans match exactly."""
    body = previous.split(MARKER, 1)[1]
    for start, end in (("**What can the observer establish about its own part?",
                        "Fix one person, one round"),
                       ("**What is a second worth?", "[Selection](#b05) · [Clocks]")):
        first = body.index(start)
        second = body.index(start, first + 1)
        stop = body.index(end, second)
        require(body[first:second] == body[second:stop], "Nonidentical passages")
        body = body[:first] + body[second:]
    for phrase in ("(local to this edition, match the source before carrying a number forward)",
                   "If that time instead belongs to another duty, check cover with the rota holder before offering it.",
                   "Include the cost as well as the remaining budget. A queued change still needs a dispatch check."):
        pair = phrase + " " + phrase
        require(body.count(pair) == 1, "Check the earlier repetition")
        body = body.replace(pair, phrase)
    return (body.replace("artifact_id = " + PREVIOUS.stem, "artifact_id = " + FULL.stem, 1)
            .replace("supersedes = TRACE-0.6.8-AI-SPINE-r007", "supersedes = " + PREVIOUS.stem, 1))


def check(text, short, previous):
    opening, marker, body = text.partition(MARKER)
    require(marker and body.count(START) == body.count(END) == 1, "Missing or repeated section")
    prefix, _, rest = body.partition(START)
    extra, _, suffix = rest.partition(END)
    require(prefix + END + suffix == prior_body(previous), "Unaccounted change to inherited text")
    for item in ("before minute six", "Each open room takes two minutes",
                 "0 means “prepare A”", "1 means “prepare B”", "Both keep their solo turns",
                 "three different offers", "m(s+tb)", "Keep the caption", "displayed credit separately", "A dropped message grants no permission"):
        require(item in extra, f"Review the room example near {item}")
    ids = re.findall(r'<a id="([^"]+)"></a>', text)
    require(len(ids) == len(set(ids)), "Duplicate anchor")
    links = Counter(re.findall(r'\]\(#([^)]+)\)', text))
    require(set(links) <= set(ids), "Unresolved link")
    require(not (Counter(re.findall(r'\]\(#([^)]+)\)', previous)) - links), "Lost an old route")
    part = opening.partition("\n\n")[2]
    expected = "# TRACE 0.6.8 · r009\n\n" + part.replace("](#", "](" + FULL.name + "#") + "\n"
    require(short == expected, "Standalone core diverges")
    plain = re.sub(r"\[([^]]+)\]\([^)]+\)", r"\1", short).replace("**", "")
    require("](" not in plain and "http" not in plain, "Check the detached text")
    for item in ("voluntary", "improve it or decline", "observations and inferences",
                 "Include yourself.", "make possible together", "refuse", "change their mind",
                 "acting and waiting", "consent, authority and resources", "send or receive",
                 "unresolved differences", "What still stands?", "return the result", "earlier commitments",
                 "another person’s position", "Change scale", "y = u × r", "u = 0", "u = 1",
                 "no permission to contact", "Πᵢ", "Uᵢ", "Qᵢ", "σᵢ", "Φ", "Πⱼ", "↩", "ζ⁺", "ζ⁻",
                 "ΔH = harm under plan − harm under comparison", "Keep unlike harms separate",
                 "18:00:01", "original in time", "both must be offered"):
        require(item in plain, f"Missing from link-free core: {item}")
    return len(ids), sum(links.values())


def verify_revision():
    counts = check(*(p.read_bytes().decode() for p in (FULL, CORE, PREVIOUS)))
    print("r009: %d anchors, %d links, prior body accounted for and core matched." % counts)
    subprocess.run([sys.executable, "-B", "-m", "unittest", "discover", "-s", "checks",
                    "-p", "test_message_in_time.py"], cwd=ROOT, check=True)


if __name__ == "__main__":
    verify_revision()
