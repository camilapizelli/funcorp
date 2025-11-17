from __future__ import annotations

import csv
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "src"

if str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))

from funsteam.repository import GameRepository  # noqa: E402

FULL = ROOT / "data" / "steam_games.csv"
SAMPLE = ROOT / "data" / "sample20.csv"


def main() -> None:
    repo = GameRepository(FULL)
    sample_games = repo.sample_fixed(20, seed=20240523)
    sample_ids = {g.app_id for g in sample_games}

    with FULL.open("r", encoding="utf-8-sig", newline="") as fin, \
            SAMPLE.open("w", encoding="utf-8", newline="") as fout:

        reader = csv.DictReader(fin)
        fieldnames = reader.fieldnames or []

        writer = csv.DictWriter(fout, fieldnames=fieldnames)
        writer.writeheader()

        for row in reader:
            raw_id = row.get("AppID")
            try:
                app_id = int(raw_id) if raw_id is not None else None
            except ValueError:
                continue

            if app_id in sample_ids:
                writer.writerow(row)

    print("OK: sample20.csv.")


if __name__ == "__main__":
    main()
