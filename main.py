"""Write the Friday-deploy one-liner to the output directory."""

import os
from pathlib import Path

ENTRY = (
    "4:47pm Friday, Maya shipped v2.3.1, a 'one-line CSS fix' to checkout; "
    "by 5:03 the rollback needed a rollback \u2014 PagerDuty brought popcorn."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
