from importlib import import_module

KARTALAR = {1: "karta1_imtihon", 2: "karta2_yetkazish", 3: "karta3_ekspert",
            4: "karta4_kafe", 5: "karta5_faq", 6: "karta6_rag", 7: "karta7_labirint"}


def yukla(karta: int):
    """Karta raqami bo'yicha modulni topib, `yarat()` ni ishga tushiradi."""
    if karta not in KARTALAR:
        raise ValueError("Karta 1 dan 7 gacha bo'lishi kerak")
    return import_module(f"src.{KARTALAR[karta]}").yarat()
