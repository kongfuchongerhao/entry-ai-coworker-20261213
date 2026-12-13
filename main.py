"""One funny line about an AI coworker: time saved vs. time spent checking."""

import os

LINE = "My AI coworker saved me two hours of writing and cost me three hours of fact-checking."


def main() -> None:
    # Single-line field: keep the line inside the byte limit.
    assert 1 <= len(LINE) <= 140 and "\n" not in LINE
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
