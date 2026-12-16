"""Check the standalone core and the words inside the r008 worked offers.

These are checks on a fixed Markdown layout. They cannot establish receipt,
understanding or a benefit to the next reader.
"""
from collections import Counter
from pathlib import Path
import re


EDITION = Path(__file__).resolve().parents[1] / "editions/0.6.8"
FULL = EDITION / "TRACE-0.6.8-AI-SPINE-r008.md"
CORE = EDITION / "TRACE-0.6.8-core-r008.md"
PREVIOUS = EDITION / "TRACE-0.6.8-AI-SPINE-r007.md"


def require(value, reason):
    if not value:
        raise ValueError(reason)


def quoted_offer(text, marker, terms):
    """Both offers in this edition occupy exactly one quoted source line."""
    require(text.count(marker) == 1, f"Expected one lead-in for {marker}")
    lead, gap, rest = text.split(marker)[1].partition("\n\n")
    line, boundary, _ = rest.partition("\n\n")
    require(lead and gap and boundary and line.startswith("> ") and "\n" not in line,
            f"Check the quote after {marker}")
    for term in terms:
        require(term in line, f"Offer after {marker} lost {term!r}")


def check(text, short, previous):
    ids = re.findall(r'<a id="([^"]+)"></a>', text)
    require(ids == re.findall(r'<a id="([^"]+)"></a>', previous), "Changed anchor sequence")
    require(ids and len(set(ids)) == len(ids), "Duplicate or missing anchors")
    links = re.findall(r'\]\(#([^)]+)\)', text)
    require(not set(links) - set(ids), "Unresolved internal destination")
    older_links = Counter(re.findall(r'\]\(#([^)]+)\)', previous))
    require(not (older_links - Counter(links)), "Lost a route from the previous spine")
    start, marker, _ = text.partition("\n\n[Work a decision]")
    body = start.partition("\n\n")[2]
    require(marker and body, "Missing r008 core")
    plain = re.sub(r"\[([^]]+)\]\(#[^)]+\)", r"\1", body).replace("**", "")
    require("](#" not in plain and "http" not in plain, "Core still depends on link syntax")
    for term in ("TRACE is voluntary.", "improve it or decline.", "events, observations and inferences",
                 "Include yourself.", "make possible together", "refuse", "acting and waiting", "send or receive",
                 "Carry unresolved differences forward.", "earlier commitments", "return the result",
                 "xᵢ = Πᵢ(w)", "aᵢ = σᵢ(qᵢ,policy)", "w′ = Φ(w,a,ε)", "xⱼ′ = Πⱼ(w′)",
                 "↩", "ζ⁺", "ζ⁻", "ΔH = harm under plan − harm under comparison"):
        require(term in plain, f"Core lost {term!r}")
    entry = "# TRACE 0.6.8 · r008\n\n" + body.replace("](#", "](" + FULL.name + "#") + "\n"
    require(short == entry, "Detached core differs from the numbered reading")
    quoted_offer(text, "**What reaches Lin at 14:46?**", (
        "J2 at 09:30 tomorrow for free", "held until 18:00 today even if H4 works",
        "reply here before 18:00 today", "Your reply arrives instantly.",
        "You can decline both.", "15:10 today is still unconfirmed",
        "I’ll update you here at 14:52 either way."))
    quoted_offer(text, "**What to do now.** For a later workshop", (
        "Your free place", "tomorrow, 10:00 to 10:30",
        "your reply needs to reach me here before 16:00 today.", "You can pass."))
    return len(ids), len(links)


def sections(text):
    parts = re.split(r'^<a id="([^"]+)"></a>\n', text, flags=re.M)
    return dict(zip(parts[1::2], parts[2::2]))


def check_history(text, previous):
    """Limit changes by section. Reference numbers belong to one edition."""
    before, after = sections(previous), sections(text)
    reviewed = {"b07", "b37", "forecast-and-choice", "fn06", "forecast-replay",
                "keeping-the-choice", "new-possibilities", "choice-readback"}
    require({k for k in before if before[k] != after.get(k)} == reviewed,
            "Revisit the eight changed passages in the r008 reading notes")
    # Match source addresses, including fragments. Older reading branches may move.
    def refs(p):
        return dict(re.findall(r"^R(\d+) · \[.*?\]\((.+?)\)$", p, re.M))
    current = refs(text)
    require(len(current) == 69, "Check r008 source list")
    dated = {"01", "07", "11", "16", "18", "27", "32", "38", "43", "44"}
    for earlier in EDITION.parent.glob("*/*-AI-SPINE-r*.md"):
        edition = earlier.parent.name
        if edition not in {"0.6.6", "0.6.7", "0.6.8"} or earlier.name > FULL.name:
            continue
        source = earlier.read_text(encoding="utf-8")
        old = refs(source)
        if earlier.name == "TRACE-0.6.6-AI-SPINE-r001.md":
            continue  # first decision outline, no numbered source list
        require(len(old) == (68 if edition == "0.6.6" else 69), earlier.name)
        require(set(sections(source)) <= set(after), f"Lost an entry from {earlier.name}")
        for k, address in old.items():
            n = int(k)
            if edition == "0.6.6" and n >= 11:
                n += 1  # a lesson source entered at R11 in 0.6.7
            target = f"{n:02d}"
            if edition != "0.6.8" and target in dated:
                require(address != current[target], f"Expected an edition-specific link at {target}")
            else:
                require(address == current[target], f"Check {earlier.name} R{k} against R{target}")


def verify_revision():
    ids, links = check(*(p.read_bytes().decode() for p in (FULL, CORE, PREVIOUS)))
    check_history(FULL.read_text(encoding="utf-8"), PREVIOUS.read_text(encoding="utf-8"))
    print(f"r008: {ids} anchors, {links} local links, matching core and two quoted offers.")


if __name__ == "__main__":
    verify_revision()
