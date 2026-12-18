"""Check a TRACE 0.6.0 research text locally. No network or publishing step."""
import argparse
import hashlib
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SHA = "8a9134aed6add06c1bc687bb4da089986dff3f13b698233498ff061e245b0bad"
MARKER = '<a id="spec-trace-v05--research-specification"></a>'


def require(ok, label):
    if not ok:
        raise SystemExit("FAIL " + label)


def digest(data):
    return hashlib.sha256(data).hexdigest()


def anchors(text):
    return re.findall(r'<a id="([^"]+)"></a>', text)


def examples(text):
    return re.findall(r'\x60\x60\x60(?:application/)?json\n(.*?)\n\x60\x60\x60', text, re.S)


def check_files(base, names):
    for filename, checksum in names.items():
        path = (base / filename).resolve()
        require(path.is_relative_to(base.resolve()) and path.is_file(), filename)
        require(digest(path.read_bytes()) == checksum, filename)


def section_ranges(text):
    lines = text.splitlines()
    ids = [(i, m[1]) for i, line in enumerate(lines, 1)
           if (m := re.fullmatch(r'<a id="([^"]+)"></a>', line))]
    ends = ids[1:] + [(len(lines) + 1, None)]
    return {key: (start, after - 1) for (start, key), (after, _) in zip(ids, ends)}


def section(text, name):
    tag = '<a id="' + name + '"></a>'
    require(text.count(tag) == 1, "required section " + name)
    return text.split(tag, 1)[1].split('<a id="', 1)[0].strip()


def check_offer(reading):
    # Scope is this worked offer. Recompute the words as well as the result.
    # No attempt is made to certify arbitrary prose or any real appointment.
    def minute(value):
        h, m = map(int, value.split(":"))
        require(0 <= h < 24 and 0 <= m < 60, "studio clock")
        return 60 * h + m

    def times(line):
        return [minute(t) for t in re.findall(r'\b\d\d:\d\d\b', line)]

    def row(prefix):
        found = [x for x in reading.splitlines() if x.startswith(prefix)]
        require(len(found) == 1, "B15 missing or duplicate " + prefix)
        return found[0]

    for term in (r"F=\max(c,r_1,\ldots,r_k)+s+u .", "held on compatible terms through their part",
                 "by $h-s-u$", "For a strict finish, equality misses."):
        require(term in reading, "B15 rule " + term)
    premise = row("Sima wants to record")
    require("three minutes to set the level after Sima chooses" in premise and
            "five minutes to read" in premise and "finishing at 15:30 is allowed" in premise
            and "engineer is committed for the whole slot" in premise, "B15 duration and permission")
    start, stop, allowed = times(premise)
    require((start, stop, allowed) == (minute("15:21"), minute("15:30"), minute("15:30")),
            "B15 window")
    setup, activity = 3, 5

    def finish(answer, engineer):
        return max(answer, start, engineer) + setup + activity

    last = stop - setup - activity
    yes = row("| Sima can get")
    require("get your yes to the engineer by 15:22" in yes and
            times(yes) == [last, last, last, finish(last, start), last+1, finish(last+1, start)]
            and finish(last, start) == stop < finish(last+1, start), "B15 spoken deadline")
    ask = row("| The room is held")
    require(times(ask) == [start, stop] and "hours for Sima are unknown" in ask and
            "Wait for the answer before offering their time." in ask, "B15 check before promising")
    late = row("| The engineer can first")
    ready = minute("15:24")
    require(times(late) == [ready, stop, ready, finish(ready, ready), stop] and
            finish(ready, ready) > stop and "cannot fit" in late and
            "Check both resources before promising" in late, "B15 late start")


def check_readings(text, spine, opening):
    """Check both directions. Line references alone cannot protect a changed promise."""
    book_clock = section(text, "book-5-clocks-correction-and-construction")
    short_clock = section(spine, "b15")
    require("before the lesson starts" in book_clock and "exactly at the stated cutoff" in book_clock
            and "student enters before lesson start (<)" in short_clock
            and "tutor receives replacement request by cutoff (≤)" in short_clock, "ME clock boundary")
    for view in (book_clock, short_clock):
        check_offer(view)
    for view in (text, spine):
        for phrase in ("A received “no” or “only if” gives y = 1.", "Receipt y = u × r × d.",
                       "Uncertainty alone never authorises contact.", "If neither has one, the times still add up",
                       "at least one shop can supply it through collection",
                       r"\cdot 2^{-\ell}\le 1", r"\underset{\text{something usable in every case}}",
                       r"\underset{\text{all together in at least one case}}",
                       "B_{N+1}=f+(1-2f)[q+(1-q)B_N]", "Keep assessors blind"):
            require(phrase in view, "required wording or formula " + phrase)
    require("It grants no authority." in opening and "Practical efficacy remains unvalidated." in opening,
            "Core limits")
    # Translate the handful of index names whose destination has a longer name in the book.
    routes = {}
    for key in anchors(spine):
        match = re.search(r'^\[L\d+–\d+\]\(TRACE-v0\.6\.md#([^)]+)\)', section(spine, key), re.M)
        if match:
            routes[key] = match[1]
    def redirect(m):
        return '](#' + routes.get(m[1], m[1]) + ')'
    expected = re.sub(r'\]\(#([^)]+)\)', redirect, opening)
    require(section(text, "core").endswith("\n\n" + expected), "Core expansion to the specification")

    def plain(line):
        return re.sub(r'\]\([^)]+\)', ']', line).strip()

    # Prose and tables are checked within the cited source section. The index, local
    # routing notes, and compact fenced notation have distinct roles. Formula and code
    # references are checked separately, as are the numbered rows of the index.
    ranges = section_ranges(text)
    lines = text.splitlines()
    literal_count = checked = 0
    source = None
    fence = None
    for pos, line in enumerate(spine.splitlines(), 1):
        if line.startswith(("\x60\x60\x60", "~~~")):
            if fence is None:
                fence = line[:3]
            elif fence == line[:3]:
                fence = None
            continue
        if fence or not line:
            continue
        if m := re.match(r'^\[L\d+–\d+\]\(TRACE-v0\.6\.md#([^)]+)\)', line):
            source = m[1]
            first, last = ranges[source]
            current = lines[first-1:last]
            corpus = set(map(plain, current))
            continue
        if line.startswith("Literals · "):
            literals = re.findall(r'\x60([^\x60]+)\x60', line)
            require(literals and all(value in "\n".join(current) for value in literals),
                    "quoted literal at Spine " + str(pos))
            literal_count += len(literals)
            continue
        if (source in (None, "changes-in-06", "core") or
                line.startswith(("<a id=", "#", "**Further reference**", "[Navigation](#b01)")) or
                re.match(r'^(@?L\d+ |R\d+ · )', line)):
            continue
        require(plain(line) in corpus, f"Spine {pos} outside {source}: {line[:55]}")
        checked += 1
    require(fence is None and literal_count == 37 and checked == 411, "Spine reading coverage")
    print(f"PASS canonical Core and {checked} lines of Spine prose, tables and displays, "
          f"{literal_count} literals, B15 wording, clock, terms and unknown hours.")


def check_companions(record, text, release):
    b = record["companions"]
    sn, cn = b["spine"], b["core"]
    require((sn, cn, b["revision"], b["for"]) ==
            ("TRACE-Spine-r022.md", "TRACE-Core-r022.md", "r022", "0.6.0"), "companion identity")
    for name in (sn, cn):
        data = (ROOT / name).read_bytes()
        require({"sha256": digest(data), "bytes": len(data)} == b["files"][name], name)
    spine, core = ((ROOT / n).read_bytes().decode("utf-8") for n in (sn, cn))
    require(SHA in spine and cn in text and sn in text, "reference for both companions")
    opening = spine.split('\n\n<a id="changes-in-06"></a>', 1)[0].split('\n\n', 1)[1]
    require(core == "# TRACE Core · r022 for v0.6.0\n\n" +
            opening.replace("](#", "](" + sn + "#") + "\n", "Core is the Spine opening")
    size = len(core.replace("\n", "\r\n").encode("utf-8-sig"))
    require(size == b["transport_bytes_crlf_bom"] and size <= 4096, "Core transport")
    require(len(anchors(spine)) == len(set(anchors(spine))) == b["spine_anchors"], "Spine anchors")
    require(spine.count("](#") == b["spine_internal_links"] and core.count("](") == b["core_links"],
            "Spine and Core links")
    require(examples(text) == examples(spine), "Spine JSON and order")
    rs = section_ranges(text)
    rows = re.findall(r'^\[L(\d+)–(\d+)\]\(TRACE-v0\.6\.md#([^)]+)\) · `([^`]+)`', spine, re.M)
    require(len(rows) == len(rs) == b["section_ranges"] and {r[2] for r in rows} == set(rs),
            "section coverage")
    require(all(k == label and rs[k] == (int(a), int(z)) for a, z, k, label in rows), "section coordinates")
    src = text.splitlines()
    require(len(src) == b["source_lines"], "source line count")
    n = count = 0
    start = end = 0
    def block(lines, i):
        while i < len(lines) and not lines[i]:
            i += 1
        require(i < len(lines) and lines[i].startswith(("```", "~~~", "$$")), "payload delimiter")
        close = lines[i][:3]
        require(close in lines[i+1:], "unterminated payload")
        return lines[i+1:lines.index(close, i+1)]
    compact = spine.splitlines()
    matched = 0
    for index, line in enumerate(compact):
        if m := re.match(r'^\[L(\d+)–(\d+)\]', line):
            start, end = map(int, m.groups())
        if m := re.match(r'^(@?)L(\d+) (.*)', line):
            n += 1
            k = int(m[2])
            require(start <= k <= end, "out of section " + line[:28])
            witness = src[k-1]
            if m[1]:
                require(witness.startswith("|"), "table row " + str(k))
            elif m[3] == "↓":
                require(block(src, k-1) == block(compact, index+1), "changed block at " + str(k))
                matched += 1
            else:
                tokens = re.findall(r'\$[^$]+\$', m[3])
                require(tokens and all(word in witness for word in tokens), "formula " + str(k))
    check_readings(text, spine, opening)
    require(matched == 52, "verbatim code and display blocks")
    require(n == b["row_and_math_refs"], "individual source coordinates")
    images = {record["file"]: text, sn: spine, cn: core, "RELEASE_v0.6.0.md": release.decode("utf-8")}
    additional = set(record["examples"]) | {"checks/trace06-v0.6.0.json", "SHA256SUMS-v0.6.0.txt"}
    for name, item in images.items():
        for private in ("campfire-relay", "chatgpt.com/library", "/workspace/", "/mnt/data/"):
            require(private not in item, "private path in " + name)
        for target in re.findall(r'\]\(([^)\n]+)\)', item):
            if target.startswith(("http://", "https://")):
                continue
            file, _, fragment = target.partition("#")
            file = file or name
            require(file in images or file in additional, name + " to " + target)
            if fragment:
                require(file in images and fragment in anchors(images[file]), name + " to " + target)
            count += 1
    print(f"PASS Core matches opening, {size} bytes with CRLF and UTF-8 BOM. {count} local Markdown links.")
    print(f"PASS {len(rs)} source sections, {n} references including {matched} verbatim blocks, {len(examples(text))} paired JSON blocks.")


def check_list(record):
    expected = {record["file"], "RELEASE_v0.6.0.md", "checks/trace06-v0.6.0.json",
                "checks/verify_v060.py", *record["examples"], *record["companions"]["files"]}
    entries = {}
    for row in (ROOT / "SHA256SUMS-v0.6.0.txt").read_bytes().decode("utf-8").splitlines():
        checksum, name = row.split("  ", 1)
        require(name not in entries, "duplicate in portable list")
        entries[name] = checksum
    require(set(entries) == expected, "portable list coverage")
    check_files(ROOT, entries)
    print("PASS portable list including the running verifier. Check its identity against the published source.")


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    mode = cli.add_mutually_exclusive_group()
    mode.add_argument("--repo", type=Path, help="Separate checkout with earlier releases (default: this tree)")
    mode.add_argument("--candidate-only", action="store_true", help="Check just the portable v0.6.0 package")
    mode.add_argument("--staged", action="store_true", help="Also verify navigation at release time in this tree")
    cli.add_argument("--working", type=Path, help="TRACE working checkout at 569eaaf0")
    args = cli.parse_args()
    source_record = (ROOT / "checks/trace06-v0.6.0.json").read_bytes()
    require(digest(source_record) == "022d7d5eb8e8e6cd1281ebd6ca32cd667d32f6a1308d44e1faca6106bb3879c4", "source record identity")
    record = json.loads(source_record)
    release = (ROOT / "RELEASE_v0.6.0.md").read_bytes()
    require(digest(release) == record["release_note_sha256"], "release note identity")
    require(SHA.encode() in release and format(record["bytes"], ",").encode() in release
            and all(name.encode() in release for name in record["examples"]), "release description")
    data = (ROOT / "TRACE-v0.6.md").read_bytes()
    require(record["edition"] == "0.6.0" and record["file"] == "TRACE-v0.6.md", "edition")
    require(len(data) == record["bytes"] and digest(data) == record["sha256"] == SHA, "specification bytes")
    require(set(record["examples"]) == {"examples/arrival_v060.py", "examples/check_order_v060.py"},
            "example identities in pinned source record")
    check_files(ROOT, record["examples"])
    text = data.decode("utf-8")
    first, sep, history = text.partition(MARKER)
    require(sep and digest(history.encode()) == record["historical_section_sha256"], "v0.5 reading")
    for phrase in ("Edition 0.6.0", "Practical efficacy UNVALIDATED", "in their own words", "optional interfaces remain proposals"):
        require(phrase in first, phrase)
    for forbidden in ("campfire-relay", "chatgpt.com/library", "/workspace/", "/mnt/data/"):
        require(forbidden not in text, "private path " + forbidden)
    ids = anchors(text)
    links = re.findall(r'\]\(#([^)]+)\)', text)
    require(len(ids) == len(set(ids)) and set(links) <= set(ids), "internal links")
    require({"changes-in-06", "after-a-no", "my-offer", "one-call", "sealed-cards",
             "check-order", "checked-inputs", "already-asked", "false-ticket", "combined-view", "whose-time", "make-room",
             "forecast-and-choice", "new-possibilities", "a-bench-today", "first-duet", "math-mathematical-companion",
             "found-mathematical-foundations"} <= set(ids), "entry points")
    require(all(x.startswith(("https://", "http://", "#")) for x in re.findall(r'\]\(([^)\n]+)\)', text)), "standalone link")
    blocks = examples(text)
    for block in blocks:
        json.loads(block)
    require({"anchors": len(ids), "internal_links": len(links), "json_blocks": len(blocks)} == record["counts"], "counts")
    require([digest(j.encode()) for j in blocks[-4:]] == record["embedded_json_sha256"], "earlier JSON")
    print(f"PASS 0.6.0 / {len(data)} bytes / SHA256 {SHA}")
    print(f"PASS {len(ids)} anchors, {len(links)} internal links, {len(blocks)} JSON examples, historical reading")
    check_companions(record, text, release)
    check_list(record)
    if not args.candidate_only:
        repo = args.repo or ROOT
        check_files(repo, record["preserve"])
        require(examples((repo / "TRACE-v0.5.md").read_bytes().decode()) == blocks[-4:], "historical examples differ")
        print("PASS v0.3, v0.4, v0.5, training permission and four v0.5 JSON blocks unchanged")
    else:
        print("CANDIDATE ONLY. No comparison with earlier standalone files.")
    if args.staged:
        check_files(ROOT, record["staged_navigation"])
        print("PASS staged README, version index, history and change log")
    if args.working:
        basis = record["basis"]
        check_files(args.working, basis["working_files"])
        manifest = args.working / "SHA256SUMS-r020.txt"
        check_files(args.working, {manifest.name: basis["working_manifest_sha256"]})
        covered = {}
        for line in manifest.read_text(encoding="utf-8").splitlines():
            checksum, name = line.split("  ", 1)
            require(name not in covered, "duplicate working path")
            covered[name] = checksum
        check_files(args.working, covered)
        ms = args.working / "editions/0.6.8/TRACE-0.6.8-working-r020.md"
        older = ms.read_bytes().decode()
        require(older.partition(MARKER)[2] == history, "historical section changed")
        require(set(anchors(older)) == set(ids) - {"core", "changes-in-06", "checked-inputs", "check-order", "a-bench-today", "first-duet"}, "working anchors changed")
        prefix = "https://github.com/" + basis["repository"] + "/blob/" + basis["working"] + "/"
        paths = set(re.findall(re.escape(prefix) + r'([^)\n#]+)', text))
        require(paths and paths <= covered.keys(), "working links")
        old_spine = (args.working / "editions/0.6.8/TRACE-0.6.8-AI-SPINE-r020.md").read_text(encoding="utf-8")
        old_core = (args.working / "editions/0.6.8/TRACE-0.6.8-core-r020.md").read_text(encoding="utf-8")
        sn, cn = record["companions"]["spine"], record["companions"]["core"]
        new_spine, new_core = ((ROOT / path).read_text(encoding="utf-8") for path in (sn, cn))
        require(set(anchors(old_spine)) <= set(anchors(new_spine)), "earlier Spine anchors")
        def jumps(copy):
            return set(re.findall(r'\]\([^#)]*#([^)]+)\)', copy))
        require(jumps(old_core) <= jumps(new_core), "earlier Core destinations")
        print("PASS all previous Core destinations and all earlier Spine anchors")
        print(f"PASS {len(covered)} r020 checksums, all working anchors and {len(paths)} linked working files")
    else:
        print("SKIP working comparison (supply --working)")


if __name__ == "__main__":
    main()
