# funsteam/utils.py
from __future__ import annotations

from datetime import date, datetime
import random
import re
from typing import Any, Dict, Iterable, List, Optional


_WARNED: set[str] = set()


def warn_once(msg: str) -> None:
    if msg not in _WARNED:
        _WARNED.add(msg)
        print(msg)


def parse_int(val: Any) -> int:
    if val is None:
        raise ValueError("valor None")
    s = str(val).strip()
    s = s.replace(",", "").replace(" ", "")
    return int(s)


def parse_int_or_none(val: Any) -> Optional[int]:
    try:
        return parse_int(val)
    except Exception:
        return None


def parse_float_or_none(val: Any) -> Optional[float]:
    if val is None:
        return None
    s = str(val).strip()
    if s == "":
        return None
    s = s.replace(",", ".")
    try:
        return float(s)
    except Exception:
        return None


def parse_bool(val: Any) -> bool:
    s = str(val).strip().lower()
    return s in {"true", "1", "yes", "y", "sim"}


def parse_price_or_none(val: Any) -> Optional[float]:
    """
    Converte '19.99', 'R$ 19,99', '0', '' -> float ou None
    """
    if val is None:
        return None
    s = str(val).strip()
    if s == "":
        return None
    # remove símbolo de moeda e espaços
    s = re.sub(r"[^\d,.\-]", "", s)
    # normaliza vírgula pra ponto
    s = s.replace(",", ".")
    try:
        return float(s)
    except Exception:
        return None


def extract_year(date_str: str) -> Optional[int]:
    """
    Aceita formatos diversos, tenta achar um ano AAAA.
    """
    if not date_str:
        return None
    m = re.search(r"(19|20)\d{2}", date_str)
    if not m:
        return None
    try:
        return int(m.group(0))
    except Exception:
        return None


def is_free_game(price: Optional[float], row: Dict[str, Any]) -> bool:
    """
    Se Price==0.0 ou campo 'Is Free' (caso exista) indicar True.
    """
    is_free_flag = str(row.get("Is Free", "")).strip().lower() in {
        "true", "1", "yes", "y", "sim"}
    return bool(is_free_flag or (price is not None and price == 0.0))


def split_pipe_list(val: Any) -> List[str]:
    if not val:
        return []
    parts = [p.strip() for p in str(val).split("|")]
    return [p for p in parts if p]


def stable_sample(rows: List[dict], k: int, seed: Optional[int]) -> List[dict]:
    if k <= 0:
        return []
    rng = random.Random(seed if seed is not None else 1337)
    if k >= len(rows):
        return list(rows)
    # amostra determinística
    idxs = list(range(len(rows)))
    rng.shuffle(idxs)
    pick = idxs[:k]
    return [rows[i] for i in pick]


DATE_FORMATS = ["%Y-%m-%d", "%b %d, %Y",
                "%d %b, %Y", "%d %b %Y", "%Y"]  # ajustável


def parse_date(raw: str) -> date | None:
    raw = (raw or "").strip()
    if not raw:
        return None
    for fmt in DATE_FORMATS:
        try:
            return datetime.strptime(raw, fmt).date()
        except ValueError:
            continue
    return None
