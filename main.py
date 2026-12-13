"""Taste of Home: one dish, one trick, one line.

The entry is assembled from three spoken beats -- the dish as it
lands on the table, the trick that makes it taste like home, and
the family verdict -- then written as a single UTF-8 line.
"""

from pathlib import Path

# Beat one: what you see and hear when the pan hits the table.
DISH = "Miso-honey lacquered chicken thighs, sizzling, edges charred like candy"

# Beat two: the one concrete move, plus the cook's cover story.
TRICK = (
    "trick: broil the last two minutes and claim "
    "the black bits were intentional"
)

# Beat three: how the table actually reacts.
VERDICT = "everyone fights over them anyway."


def compose() -> str:
    """Join the three beats into the single spoken line."""
    return f"{DISH} \u2014 {TRICK}; {VERDICT}"


def main() -> None:
    line = compose()
    # The gate takes 1-200 UTF-8 characters; refuse to ship outside it.
    if not 1 <= len(line) <= 200:
        raise ValueError(f"entry line is {len(line)} characters, gate is 1-200")
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(line, encoding="utf-8")


if __name__ == "__main__":
    main()
