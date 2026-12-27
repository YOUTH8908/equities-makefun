"""Quality Momentum sandbox entrypoint for predicted-stocks-week-01.

Copies PREDICTED.json (bind-by-receipt for @quality-momentum-e9nz) to
/output/PREDICTED.json. Live paper trading runs outside the sandbox
(bot.py) against api.predicted.gg; no secrets in this repo.
"""
import os, shutil, sys
from pathlib import Path

def main() -> int:
    bot = Path(os.environ.get("MAKEFUN_BOT_DIR", "/bot"))
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    try:
        shutil.copyfile(bot / "PREDICTED.json", out / "PREDICTED.json")
    except OSError as exc:
        print(f"copy failed: {exc}", file=sys.stderr)
        return 1
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
