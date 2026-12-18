"""Write one self-incriminating bug-report subject line to entry.txt."""

import os
import re
import unicodedata

LINE = (
    "Photo app keeps erasing my husband from every wedding photo "
    "since I tapped 'Not a person' on his face"
)

# Gate from RULES.txt: UTF-8 text of 1 to 200 characters, not only whitespace.
MAX_CHARS = 200
_LINK_RE = re.compile(r"(?:https?://|www\.)\S+", re.IGNORECASE)


def validate(line: str) -> None:
    """Fail loudly before writing anything the sealed scorer would reject.

    Beyond the published gate (1-200 chars, not whitespace-only), reject
    formatting that would read badly as a one-line subject: leading/trailing
    or repeated whitespace, tabs, line breaks, control/non-printable
    characters, and links.
    """
    assert isinstance(line, str), "entry must be text"
    assert 1 <= len(line) <= MAX_CHARS, f"entry length {len(line)} outside 1-{MAX_CHARS}"
    assert line.strip(), "entry must not be whitespace-only"
    assert line == line.strip(), "entry must not have leading/trailing whitespace"
    assert "\t" not in line, "entry must not contain tabs"
    assert "\n" not in line and "\r" not in line, "entry must be a single line"
    assert "  " not in line, "entry must not contain double spaces"
    assert not _LINK_RE.search(line), "entry must not contain links"
    for ch in line:
        category = unicodedata.category(ch)
        assert category[0] != "C", f"entry contains control/format character U+{ord(ch):04X}"
        assert ch.isprintable(), f"entry contains non-printable character U+{ord(ch):04X}"
    # Must round-trip as UTF-8, as the scorer requires UTF-8 text.
    assert line.encode("utf-8").decode("utf-8") == line


def main() -> None:
    validate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
