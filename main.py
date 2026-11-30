"""Funniest Robot Vacuum Dating Bio.

Writes one original one-line dating bio to /output/entry.txt.
The bio is written by the vacuum itself: it maps, it snacks on
socks, and it always comes back to its dock.
"""

from pathlib import Path

BIO = (
    "Swipe right if you like a guy who maps your flat on date one, "
    "eats one sock, and always comes back "
    "\u2014 mostly to recharge, partly for you."
)


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(BIO, encoding="utf-8")
    print(BIO)


if __name__ == "__main__":
    main()
