"""Verify the revision names and content hashes listed in VERSIONS.md."""

import argparse
import hashlib
from pathlib import Path
import re
import subprocess


ROOT = Path(__file__).resolve().parents[1]
FILES = "editions/*/*-AI-SPINE-r*.md"
NAME = re.compile(r"TRACE-(\d+\.\d+\.\d+)-AI-SPINE-r(\d{3,})\.md")
ROW = re.compile(r"^\| \[(TRACE-[^\]]+-AI-SPINE-r\d+\.md)\]\(([^)]+)\) \| [^|\n]+ \| `([0-9a-f]{64})` \|$", re.M)


def require(ok, message):
    if not ok:
        raise SystemExit(message)


def git(*args):
    return subprocess.check_output(["git", *args], cwd=ROOT)


def verify_register():
    index = (ROOT / "VERSIONS.md").read_text(encoding="utf-8")
    registered = {}
    editions = {}
    for row in index.splitlines():
        if re.match(r"^\s*\|?\s*\[TRACE-[^\]]+-AI-SPINE-r\d+\.md\]", row):
            require(ROW.fullmatch(row), "Malformed row in the revision register")
    for filename, path, digest in ROW.findall(index):
        match = NAME.fullmatch(filename)
        require(match and path == f"editions/{match[1]}/{filename}", f"Invalid spine path: {path}")
        edition, digits = match.groups()
        number = int(digits)
        require(number > 0 and digits == f"{number:03d}", f"Invalid revision: {filename}")
        require(path not in registered, f"Duplicate revision: {path}")
        payload = (ROOT / path).read_bytes()
        require(hashlib.sha256(payload).hexdigest() == digest, f"SHA-256 mismatch: {path}")
        # The first three archived files predate the in-document ID.
        if edition != "0.6.6" or number > 3:
            lines = payload.decode("utf-8").splitlines()
            require(lines and lines[0] == f"# TRACE {edition} · full AI spine · r{digits}", f"Title mismatch: {path}")
            require(f"artifact_id = {Path(filename).stem}" in lines, f"Missing artifact ID: {path}")
        registered[path] = digest
        editions.setdefault(edition, []).append(number)
    actual = {p.relative_to(ROOT).as_posix() for p in ROOT.glob(FILES)}
    require(registered and set(registered) == actual, f"Register/file mismatch: {set(registered) ^ actual}")
    for edition, numbers in editions.items():
        last = max(numbers)
        require(sorted(numbers) == list(range(1, last + 1)), f"Revision gap for TRACE {edition}")
        row = next((line for line in index.splitlines() if line.startswith(f"| {edition} |")), "")
        latest = f"editions/{edition}/TRACE-{edition}-AI-SPINE-r{last:03d}.md"
        require(f"]({latest})" in row, f"Current edition row must link to {latest}")
    legacy = "editions/0.6.6/TRACE-0.6.6-AI-SPINE.md"
    frozen = legacy.removesuffix(".md") + "-r003.md"
    require(hashlib.sha256((ROOT / legacy).read_bytes()).hexdigest() == registered.get(frozen),
            f"The unnumbered historical path is frozen at r003: {legacy}")
    return registered


def verify_history(registered):
    require(git("rev-parse", "--is-shallow-repository").strip() == b"false", "History check requires a full checkout.")
    history = git("log", "--full-history", "--reverse", "--topo-order", "--diff-merges=first-parent", "--no-renames",
                  "--diff-filter=A", "--format=commit %H", "--name-only", "--", ":(glob)" + FILES)
    first = {}
    for line in history.decode().splitlines():
        if line.startswith("commit "):
            commit = line.split()[1]
        elif line:
            first.setdefault(line, commit)
    missing = set(registered) - set(first)
    require(not missing, f"Registered revision missing from committed history: {sorted(missing)}")
    for path, commit in first.items():
        require(path in registered, f"Previously published revision removed: {path}")
        original = git("show", f"{commit}:{path}")
        require(hashlib.sha256(original).hexdigest() == registered[path],
                f"Published revision changed: {path}. Put the edit in the next revision.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--history", action="store_true", help="compare registered files with their first Git blobs")
    args = parser.parse_args()
    revisions = verify_register()
    if args.history:
        verify_history(revisions)
    if "editions/0.6.8/TRACE-0.6.8-AI-SPINE-r007.md" in revisions:
        if __package__:
            from .verify_r007 import verify_revision
        else:
            from verify_r007 import verify_revision
        verify_revision()
    if "editions/0.6.8/TRACE-0.6.8-AI-SPINE-r008.md" in revisions:
        if __package__:
            from .verify_r008 import verify_revision as verify_r008
        else:
            from verify_r008 import verify_revision as verify_r008
        verify_r008()
    if "editions/0.6.8/TRACE-0.6.8-AI-SPINE-r009.md" in revisions:
        if __package__:
            from .verify_r009 import verify_revision as verify_r009
        else:
            from verify_r009 import verify_revision as verify_r009
        verify_r009()
    if "editions/0.6.8/TRACE-0.6.8-AI-SPINE-r010.md" in revisions:
        if __package__:
            from .verify_r010 import verify_revision as verify_r010
        else:
            from verify_r010 import verify_revision as verify_r010
        verify_r010()
    if "editions/0.6.8/TRACE-0.6.8-AI-SPINE-r011.md" in revisions:
        if __package__:
            from .verify_r011 import verify_revision as verify_r011
        else:
            from verify_r011 import verify_revision as verify_r011
        verify_r011()
    print(f"Verified {len(revisions)} AI spine revisions.")
