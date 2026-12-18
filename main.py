"""Write one self-incriminating bug-report subject line to entry.txt."""

import os

LINE = (
    "Photo app keeps erasing my husband from every wedding photo "
    "since I tapped 'Not a person' on his face"
)


def main() -> None:
    assert 1 <= len(LINE) <= 200
    assert LINE.strip()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
