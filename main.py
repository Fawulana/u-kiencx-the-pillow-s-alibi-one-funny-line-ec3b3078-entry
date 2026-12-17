"""Write the pillow's alibi: one funny line, spoken by the pillow."""

import os

LINE = (
    "I woke him at seven, despite the drool. He looked at Monday, "
    "looked at me, and chose the one who never sends calendar invites."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
