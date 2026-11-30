"""Har bir karta uchun nbgrader testlariga mos tekshiruvlar:
karta, metrika, ishlat, xatolar."""
import math
import numbers
import warnings

import pytest

from src import yukla

warnings.filterwarnings("ignore")

CHAQIR = {1: lambda f: f(5, 80), 2: lambda f: f(8), 3: lambda f: f([]), 4: lambda f: f("Ovqat juda mazali"),
          5: lambda f: f("NameError nima?"), 6: lambda f: f("Funksiya nima?"), 7: lambda f: f()}
TOGRI = {1: lambda r: isinstance(r, numbers.Real) and not isinstance(r, bool),
         2: lambda r: r in (0, 1), 3: lambda r: isinstance(r, list), 4: lambda r: r in (0, 1),
         5: lambda r: isinstance(r, str) and r.strip() != "", 6: lambda r: isinstance(r, str) and r.strip() != "",
         7: lambda r: isinstance(r, list) and len(r) >= 2}


@pytest.fixture(scope="module", params=range(1, 8))
def n(request):
    return yukla(request.param)


def test_karta(n):
    assert isinstance(n.karta, int) and 1 <= n.karta <= 7


def test_metrika(n):
    assert isinstance(n.metrika, numbers.Real) and not isinstance(n.metrika, bool)
    assert math.isfinite(float(n.metrika))
    assert isinstance(n.metrika_nomi, str) and n.metrika_nomi.strip()


def test_ishlat(n):
    r = CHAQIR[n.karta](n.ishlat)
    assert r is not None, "return yozilmagan"
    assert TOGRI[n.karta](r)


def test_xatolar(n):
    assert isinstance(n.xatolar, list) and len(n.xatolar) >= 2


def test_xususiy():
    assert 0 <= yukla(2).metrika <= 1
    assert yukla(7).metrika >= 0                      # agent BFS dan qisqa bo'lolmaydi
    assert "rozetka" in " ".join(yukla(3).ishlat({"kompyuter yoqilmaydi", "quvvat chirog'i o'chiq"}))
    assert "topilmadi" in yukla(6).ishlat("Futbolda offsayd nima?")
    assert "Manba" in yukla(6).ishlat("Funksiya nima?")


def test_notogri_karta():
    with pytest.raises(ValueError):
        yukla(8)
