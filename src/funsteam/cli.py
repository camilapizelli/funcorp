from __future__ import annotations
import argparse
from pathlib import Path
from funsteam.repository import GameRepository
from funsteam.analytics import GameAnalytics


def main() -> None:
    parser = argparse.ArgumentParser(
        prog="funcorp", description="Consultas na base Steam")
    parser.add_argument("--data", type=Path, default=Path("data/steam_full.csv"),
                        help="Caminho do CSV a processar (default: data/steam_full.csv)")
    parser.add_argument("--sample", action="store_true",
                        help="Usa a amostra de 20 jogos (data/sample20.csv)")
    args = parser.parse_args()

    csv_path = Path("data/sample20.csv") if args.sample else args.data
    repo = GameRepository(csv_path)

    # Q1
    q1 = GameAnalytics.percent_free_paid(repo.stream())
    print(f"Q1 - % grátis/pagos: {q1}")

    # Q2
    max_count, years = GameAnalytics.years_with_most_releases(repo.stream())
    print(f"Q2 - ano(s) com mais lançamentos ({max_count}): {years}")

    # Q3
    q3 = GameAnalytics.free_ratio_by_platform(repo.stream())
    print("Q3 - proporção de jogos grátis por plataforma (%):")
    for k, v in q3.items():
        print(
            f"  {k}: {v['ratio_pct']}%  (free={v['free']}, total={v['total']})")


if __name__ == "__main__":
    main()
