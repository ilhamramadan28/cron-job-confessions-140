#!/usr/bin/env python3
"""Cron Job Confessions: one excuse, at most 140 characters."""

import os
from pathlib import Path

# Final cut: excuse framing first, monthly/minutely wordplay plus the
# five-star cron expression as the twist, 1,440-a-day for scale, and
# "all punctual" saved for the punchline at the very end.
LINE = (
    "In my defense, I read 'monthly' as 'minutely' and `* * * * *` "
    "as five stars — hence 1,440 encores a day, all punctual."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140, len(LINE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(LINE + "\n", encoding="utf-8")
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()
