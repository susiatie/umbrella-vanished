"""The umbrella explains itself, one line for /output/entry.txt.

Greg keeps it by the door. This is documented.
Sarah may collect it with photo identification.
"""

from pathlib import Path

EXCUSE = (
    "Sarah, your umbrella did not vanish: at 8:03 on Platform 2 you "
    "handed it to Greg, who now keeps it by his door like a trophy, "
    "bent rib and all."
)


def main():
    out = Path("/output")
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(EXCUSE, encoding="utf-8")


if __name__ == "__main__":
    main()
