"""One Line, One Excuse — entry program (stdlib only).

Writes a single 173-character sentence excusing a game-studio delay
to $MAKEFUN_OUTPUT_DIR/entry.txt (and a mirror answer.txt), then
reads it back and verifies it byte-for-byte.
"""

import hashlib
import os
import sys

LINE = (
    "The launch trailer is finished, the merch is printed, and the game "
    "itself is still negotiating with the final boss \u2014 he unionised, "
    "and now every bug fix needs his signature."
)


def validate_line(line: str) -> None:
    """Gate checks on the line itself before writing anything."""
    assert 1 <= len(line) <= 200, f"length {len(line)} outside 1..200"
    assert "\n" not in line and "\r" not in line, "line must be single-line"
    assert line.strip(), "line must not be only whitespace"


def write_output(out_dir: str, payload: str) -> tuple[str, str]:
    os.makedirs(out_dir, exist_ok=True)
    entry_path = os.path.join(out_dir, "entry.txt")
    answer_path = os.path.join(out_dir, "answer.txt")
    for path in (entry_path, answer_path):
        with open(path, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(payload)
    return entry_path, answer_path


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    validate_line(LINE)

    payload = LINE + "\n"
    entry_path, answer_path = write_output(out_dir, payload)

    # Read back and verify byte-for-byte, both files.
    for path in (entry_path, answer_path):
        with open(path, "r", encoding="utf-8") as fh:
            back = fh.read()
        assert back == payload, f"{path} read-back mismatch"
        assert back.rstrip("\n") == LINE, f"{path} content mismatch"

    # Byte-level UTF-8 check: the file must be exactly LINE + "\n".
    raw = open(entry_path, "rb").read()
    assert raw == payload.encode("utf-8"), "entry.txt bytes mismatch"
    assert len(raw.decode("utf-8")) == len(LINE) + 1, "byte/char count mismatch"

    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()
    print(f"chars: {len(LINE)}")
    print(f"words: {len(LINE.split())}")
    print(f"sha256: {digest[:16]}")
    print(f"wrote: {entry_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
