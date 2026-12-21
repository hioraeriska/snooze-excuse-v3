import os
from pathlib import Path

LINE = (
    "Five more minutes: at 6:00 I told Denise you had died, "
    "at 6:01 she booked the hall, and at 6:02 your replacement "
    "gave the eulogy."
)


def main() -> None:
    # Gate: one UTF-8 line of 1-200 characters.
    assert 1 <= len(LINE) <= 200 and "\n" not in LINE
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
