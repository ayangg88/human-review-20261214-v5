"""A one-line review of being human.

The joke is the drop from romance to plumbing supplies: falling in
love promises something grand and cinematic, but the actual sequel is
two people in a bathroom doorway, each insisting the other one was
supposed to remember the toilet paper. Four stars, because the love
is real -- it is just chronically badly stocked.
"""

from pathlib import Path


def main() -> None:
    review = (
        "You fall in love, then argue about whose turn it is "
        "to buy toilet paper. ★★★★☆"
    )
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(review + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
