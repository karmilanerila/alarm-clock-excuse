"""Alarm clock excuse entry.

Writes the clock's own one-line excuse to entry.txt.
Standard library only; output is deterministic.
"""

import os


LINE = (
    "I rang at 6:00. Your cat sat on me for 40 minutes "
    "and filed a noise complaint. Case closed."
)


def main():
    # Zero-defect guard: the sealed gate requires 1-100 chars,
    # one line, not only whitespace. Fail loudly instead of
    # shipping an invalid entry.
    assert 1 <= len(LINE) <= 100, len(LINE)
    assert "\n" not in LINE and LINE.strip() == LINE
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as handle:
        handle.write(LINE.encode("utf-8"))
    os.chmod(path, 0o644)
    # Confirm what was written, byte for byte.
    with open(path, "rb") as handle:
        assert handle.read().decode("utf-8") == LINE


if __name__ == "__main__":
    main()
