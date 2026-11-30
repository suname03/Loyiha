# Yakuniy loyiha — 7 ta karta

Har bir karta: **ma'lumot → model → tekshirish → ishlat → model qayerda adashadi**.

| № | Mavzu | Modul | `ishlat` |
|---|---|---|---|
| 1 | Imtihon bali bashoratchisi | `src/karta1_imtihon.py` | `ishlat(5, 80)` → ball |
| 2 | Yetkazish kechikadimi? | `src/karta2_yetkazish.py` | `ishlat(8)` → 0/1 |
| 3 | Ekspert tizim | `src/karta3_ekspert.py` | `ishlat({"ekran qora", ...})` → ro'yxat |
| 4 | Kafe sharhlari | `src/karta4_kafe.py` | `ishlat("Ovqat juda mazali")` → 0/1 |
| 5 | FAQ-bot | `src/karta5_faq.py` | `ishlat("NameError nima?")` → matn |
| 6 | RAG | `src/karta6_rag.py` | `ishlat("Funksiya nima?")` → javob + manba |
| 7 | Labirint agenti | `src/karta7_labirint.py` | `ishlat()` → yo'l |

```bash
pip install -r requirements.txt
python main.py        # hamma kartalar
python main.py 6      # bitta karta
pytest -v             # testlar
```

Har bir `yarat()` `Natija` qaytaradi: `karta`, `metrika`, `metrika_nomi`, `ishlat`, `xatolar`.

## Eslatmalar
- 2-karta: `daqiqa` belgi sifatida olinmaydi (javob shundan hisoblangan — ma'lumot sizib chiqishi).
- 7-karta: Q-learning faqat startdan o'qitiladi, shuning uchun ba'zi kataklarda agent adashadi (`xatolar`).
- Tahlil matnlarini (7-qadam) o'z so'zingiz bilan daftarga yozing — ularni kod avtomatik yozmaydi.
