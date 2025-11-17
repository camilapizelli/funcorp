from collections import defaultdict
from typing import Dict, Iterable, List, Tuple
from .models import Game

Number = float


class GameAnalytics:
    """
    Regras de negócio usadas:
      - Jogo grátis: price <= 0.0 (tratado pelo reader/utils).
      - Ano de lançamento: inteiro em game.release_year (pode ser None).
      - Plataformas: game.windows/mac/linux são bool.
    """

    @staticmethod
    def percent_free_paid(games: Iterable[Game]) -> Dict[str, Number]:
        """Q1: percentual de jogos grátis vs pagos."""
        total = 0
        free = 0
        for g in games:
            total += 1
            if g.price is not None and g.price <= 0.0:
                free += 1

        if total == 0:
            return {"free_pct": 0.0, "paid_pct": 0.0}

        free_pct = 100.0 * free / total
        paid_pct = 100.0 - free_pct
        return {"free_pct": round(free_pct, 2), "paid_pct": round(paid_pct, 2)}

    @staticmethod
    def years_with_most_releases(games: Iterable[Game]) -> Tuple[int, List[int]]:
        """Q2: ano(s) com maior número de novos jogos.
        Retorna (max_count, [anos]).
        """
        counts: Dict[int, int] = defaultdict(int)
        for g in games:
            if g.release_year is not None:
                counts[g.release_year] += 1

        if not counts:
            return 0, []

        max_count = max(counts.values())
        winners = sorted([y for y, c in counts.items() if c == max_count])
        return max_count, winners

    @staticmethod
    def free_ratio_by_platform(games: Iterable[Game]) -> Dict[str, Dict[str, Number]]:
        """
        Q3: proporção de jogos grátis por plataforma.
        Retorna um dict:
          {
            "windows": {"free": X, "total": Y, "ratio_pct": Z},
            "mac": {...},
            "linux": {...},
          }
        """
        agg = {
            "windows": {"free": 0, "total": 0},
            "mac": {"free": 0, "total": 0},
            "linux": {"free": 0, "total": 0},
        }

        for g in games:
            is_free = (g.price is not None and g.price <= 0.0)

            if g.windows:
                agg["windows"]["total"] += 1
                if is_free:
                    agg["windows"]["free"] += 1

            if g.mac:
                agg["mac"]["total"] += 1
                if is_free:
                    agg["mac"]["free"] += 1

            if g.linux:
                agg["linux"]["total"] += 1
                if is_free:
                    agg["linux"]["free"] += 1

        out: Dict[str, Dict[str, Number]] = {}
        for k, v in agg.items():
            total = v["total"]
            ratio = 0.0 if total == 0 else 100.0 * v["free"] / total
            out[k] = {"free": v["free"], "total": total,
                      "ratio_pct": round(ratio, 2)}
        return out
