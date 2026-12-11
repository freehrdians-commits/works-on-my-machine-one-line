import os
from pathlib import Path

LINE = (
    "It works on my machine — because mine has FEATURE_NEW_CHECKOUT=true "
    "since March, Jakarta time, a warm cache, and no CEO double-clicking "
    "Pay at 3:04 a.m."
)


def main():
    # Gate: one line, 1-200 characters. Guard it so an edit can never
    # silently push the excuse over the limit.
    assert "\n" not in LINE
    assert 1 <= len(LINE) <= 200, len(LINE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
