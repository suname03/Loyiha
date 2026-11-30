"""Ishga tushirish: python main.py [karta_raqami]   (bo'sh qoldirilsa - hammasi)"""
import sys
import warnings

from src import KARTALAR, yukla

warnings.filterwarnings("ignore")

for k in ([int(sys.argv[1])] if len(sys.argv) > 1 else sorted(KARTALAR)):
    n = yukla(k)
    print("=" * 60)
    print(f"{n.karta}-karta. {n.mavzu}\nModel: {n.model}\n{n.metrika_nomi}: {n.metrika:.3f}")
    print("Namuna:", n.namuna)
    print("Xato misollar:")
    for x in n.xatolar[:3]:
        print("  -", x)
