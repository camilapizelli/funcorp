from __future__ import annotations
from pathlib import Path
import random
from typing import Iterable, List

from .models import Game
from .reader import SteamCSVReader


class GameRepository:

    def __init__(self, csv_path: str | Path):
        self.csv_path = Path(csv_path)
        self.reader = SteamCSVReader(self.csv_path)

    def stream(self) -> Iterable[Game]:
        """Retorna um iterador de jogos."""
        return self.reader.iter_games()

    def sample_fixed(self, n: int, seed: int = 202311) -> List[Game]:
        """Retorna uma amostra determinística de n jogos."""
        items = list(self.stream())
        rng = random.Random(seed)
        return rng.sample(items, k=min(n, len(items)))
