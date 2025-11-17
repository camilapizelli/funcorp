from __future__ import annotations

from dataclasses import dataclass
from typing import Dict, Any, Optional, List

from . import utils


class ParseRowError(Exception):
    def __init__(self, message: str, column: Optional[str] = None) -> None:
        super().__init__(message)
        self.message = message
        self.column = column


@dataclass(frozen=True)
class Game:
    app_id: int
    name: str
    release_year: Optional[int]
    required_age: Optional[int]
    price: Optional[float]
    is_free: bool
    dlc_count: Optional[int]
    # {"Windows": True/False, "Mac": ..., "Linux": ...}
    platforms: Dict[str, bool]
    metacritic_score: Optional[int]
    user_score: Optional[float]
    positive: Optional[int]
    negative: Optional[int]
    genres: List[str]
    categories: List[str]
    tags: List[str]

    @property
    def windows(self) -> bool:
        return bool(self.platforms.get("Windows", False))

    @property
    def mac(self) -> bool:
        return bool(self.platforms.get("Mac", False))

    @property
    def linux(self) -> bool:
        return bool(self.platforms.get("Linux", False))

    @staticmethod
    def from_row(row: Dict[str, Any]) -> "Game":
        try:
            app_id = utils.parse_int(row.get("AppID"))
        except Exception:
            raise ParseRowError("AppID inválido", "AppID")

        name = (row.get("Name") or "").strip()
        if not name:
            raise ParseRowError("Name vazio", "Name")

        release_date_raw = row.get("Release date") or ""
        release_year = utils.extract_year(release_date_raw)

        required_age = utils.parse_int_or_none(row.get("Required age"))
        price = utils.parse_price_or_none(row.get("Price"))

        # Alguns conjuntos marcam jogo grátis com campo Price==0 ou com flag específica.
        is_free = utils.is_free_game(price, row)

        dlc_count = utils.parse_int_or_none(row.get("DLC count"))

        platforms = {
            "Windows": utils.parse_bool(row.get("Windows")),
            "Mac": utils.parse_bool(row.get("Mac")),
            "Linux": utils.parse_bool(row.get("Linux")),
        }

        metacritic_score = utils.parse_int_or_none(row.get("Metacritic score"))
        user_score = utils.parse_float_or_none(row.get("User score"))
        positive = utils.parse_int_or_none(row.get("Positive"))
        negative = utils.parse_int_or_none(row.get("Negative"))

        genres = utils.split_pipe_list(row.get("Genres"))
        categories = utils.split_pipe_list(row.get("Categories"))
        tags = utils.split_pipe_list(row.get("Tags"))

        return Game(
            app_id=app_id,
            name=name,
            release_year=release_year,
            required_age=required_age,
            price=price,
            is_free=is_free,
            dlc_count=dlc_count,
            platforms=platforms,
            metacritic_score=metacritic_score,
            user_score=user_score,
            positive=positive,
            negative=negative,
            genres=genres,
            categories=categories,
            tags=tags,
        )
