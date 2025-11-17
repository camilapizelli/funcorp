from __future__ import annotations

import csv
from pathlib import Path
from typing import Iterator

from .exceptions import DataFormatError, DatasetNotFound

from .models import Game


class SteamCSVReader:
    """
    Leitor simples que converte cada linha do CSV em Game.
    """

    def __init__(self, csv_path: str | Path, encoding: str = "utf-8"):
        self.csv_path = Path(csv_path)
        self.encoding = encoding

        if not self.csv_path.exists():
            raise DatasetNotFound(
                f"Arquivo CSV não encontrado: {self.csv_path}")

    def iter_games(self) -> Iterator[Game]:
        """Itera o CSV e cria instâncias de Game."""
        with self.csv_path.open("r", encoding=self.encoding, newline="") as f:
            reader = csv.DictReader(f)
            for row in reader:
                try:
                    yield Game.from_row(row)
                except DataFormatError:
                    continue
                except Exception:
                    continue
