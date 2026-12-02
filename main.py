import os
import sys

LINE = "Would not recommend adulthood: it's just paying bills, folding laundry, and getting excited about a new vacuum cleaner."


def main():
    line = LINE
    if "\n" in line or "\r" in line:
        sys.exit("invalid: must be a single line")
    if not line.strip():
        sys.exit("invalid: must not be only whitespace")
    if not (1 <= len(line) <= 160):
        sys.exit("invalid: must be 1-160 characters")
    words = line.split()
    if len(words) > 25:
        sys.exit("invalid: at most 25 words")
    try:
        data = line.encode("utf-8")
    except UnicodeEncodeError:
        sys.exit("invalid: not UTF-8 encodable")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "wb") as f:
        f.write(data)
    print(f"chars={len(line)} words={len(words)}")


if __name__ == "__main__":
    main()
