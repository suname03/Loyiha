"""Hamma kartalar uchun umumiy narsalar."""
from dataclasses import dataclass, field
from pathlib import Path
from typing import Callable, List

DATA = Path(__file__).resolve().parent.parent / "data"
RANDOM_STATE = 42


@dataclass
class Natija:
    karta: int
    mavzu: str
    model: str
    metrika: float
    metrika_nomi: str
    ishlat: Callable
    xatolar: List[dict] = field(default_factory=list)
    namuna: str = ""
