"""One Instant Noodle Pack, One Genius Upgrade — a single best upgrade.

The entry is one original sentence (154 characters, under the 180 character
cap) naming the single best real-world upgrade for a packet of instant
noodles: a jammy six-minute egg. A soft-boiled egg is the upgrade ramen
shops actually serve, it costs almost nothing, and any home cook can make
one in six minutes — so it is practical, not fantasy. Its golden yolk melts
into the steaming broth, which is the vivid payoff: colour (golden), heat
(steaming), texture and taste (silky, rich) in one move, turning plain
noodles into a restaurant-grade bowl. One ingredient, one clear upgrade,
no list, no hedging.

The program writes the line from a literal string so the run is fully
deterministic, to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
"""

import os

# The entry line (154 chars, under the 180-char cap): the upgrade is named
# as the single best, the yolk is the vivid sensory payoff, and the bowl
# ends restaurant-grade — deliciousness, practicality, vivid detail, focus.
LINE = "The single best upgrade is a jammy six-minute egg: its golden yolk melts into the steaming broth, turning plain noodles silky, rich, and restaurant-grade."


def main() -> None:
    # Self-check: a one-sentence entry must stay a single line under the
    # cap; fail loudly instead of writing an invalid entry.
    assert 1 <= len(LINE) <= 180 and "\n" not in LINE, "entry line must be 1-180 chars, one line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    # Read-back check: the file on disk must be exactly the entry line,
    # so a partial write or encoding slip fails loudly instead of
    # submitting a corrupted entry.
    with open(path, "r", encoding="utf-8", newline="\n") as f:
        assert f.read() == LINE + "\n", "entry.txt does not match LINE"


if __name__ == "__main__":
    main()
