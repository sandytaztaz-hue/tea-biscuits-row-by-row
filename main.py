"""Leave one very polite note after one very large mistake."""

import os

LINE = (
    "Terribly sorry — I deleted the production database, entirely my fault. "
    "Please let me stay all night rebuilding it row by row, keeping tea and "
    "biscuits coming. Thank you for your patience."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
