"""Compare two agreed one-edit plans for a game that a new player could not finish."""

import argparse
from dataclasses import dataclass
from fractions import Fraction


@dataclass(frozen=True)
class Prospects:
    change_now: Fraction
    check_with_fallback: Fraction
    check_without_fallback: Fraction


def prospects(texture: Fraction, clear_texture: Fraction, clear_rules: Fraction) -> Prospects:
    """A clear report identifies the cause in time. An unclear report may leave a fallback."""
    values = (texture, clear_texture, clear_rules)
    if any(type(value) not in (Fraction, int) or not 0 <= value <= 1 for value in values):
        raise ValueError("Supply exact probabilities between zero and one.")
    rule = 1 - texture
    correct_on_clear_report = texture * clear_texture + rule * clear_rules
    correct_on_unclear_report = texture * (1 - clear_texture)
    return Prospects(texture, correct_on_clear_report + correct_on_unclear_report, correct_on_clear_report)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--texture", type=Fraction, default=Fraction(1, 2),
                        help="chance the only obstacle is the pieces' texture")
    parser.add_argument("--clear-texture", type=Fraction, default=Fraction(1, 2),
                        help="chance of an informative timely report if texture is the obstacle")
    parser.add_argument("--clear-rules", type=Fraction, default=Fraction(1, 2),
                        help="chance of an informative timely report if the setup rule is the obstacle")
    args = parser.parse_args()
    try:
        result = prospects(args.texture, args.clear_texture, args.clear_rules)
    except ValueError as exc:
        parser.error(str(exc))
    print("Model outcome: the new player can finish this copy unaided on the next trial.")
    print("Change the textures now:", result.change_now)
    print("Check, with the texture change still available on an unclear return:", result.check_with_fallback)
    print("Check, with the edit slot lost on an unclear return:", result.check_without_fallback)
    print("The three plans assume the maker and next player have agreed to their part.")


if __name__ == "__main__":
    main()
