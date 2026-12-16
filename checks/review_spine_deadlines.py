"""Check B15's lesson and replacement deadlines in a numbered 0.6.7 or 0.6.8 spine."""

import argparse
import hashlib
from pathlib import Path
import re
import sys

from review_spine_067 import CASES, SOURCE_SHA256, expect, one, review_cases


EDITIONS = Path(__file__).resolve().parents[1] / "editions"
SOURCE_PINS = {
    "0.6.7": SOURCE_SHA256,
    "0.6.8": "64ef29023ce3d109c78f71232b28c1c993a867fdfc512150305623540a685251",
}


def check_draft(path):
    spine = path.read_text(encoding="utf-8")
    title = spine.partition("\n")[0]
    match = re.fullmatch(r"# TRACE (0\.6\.[78]) · full AI spine · r\d{3,}", title)
    if not match:
        raise ValueError("expected a numbered TRACE 0.6.7 or 0.6.8 AI spine")
    edition = match[1]
    pin = one(r"^\[Canonical working text\]\([^)]+\) · SHA-256 `([0-9a-f]{64})`$",
              spine, "canonical source pin")
    expect("draft's manuscript pin", pin, SOURCE_PINS[edition])
    raw = (EDITIONS / edition / f"TRACE-{edition}.md").read_bytes()
    expect("local manuscript SHA-256", hashlib.sha256(raw).hexdigest(), pin)
    findings, _ = review_cases(spine, raw.decode("utf-8"), {"B15": CASES["B15"]})
    if findings:
        raise ValueError(findings[0])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("drafts", type=Path, nargs="+", help="numbered spine or candidate draft")
    failed = False
    for path in parser.parse_args().drafts:
        try:
            check_draft(path)
        except (OSError, ValueError) as error:
            print(f"{path.name}: review required: {error}", file=sys.stderr)
            failed = True
        else:
            print(f"{path.name}: B15's general rules and both worked deadlines agree with the manuscript.")
    return int(failed)


if __name__ == "__main__":
    raise SystemExit(main())
