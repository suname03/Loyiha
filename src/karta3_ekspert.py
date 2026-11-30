"""3-karta. Ekspert tizim: kompyuter nosozligi. ishlat({"ekran qora", ...}) -> tavsiyalar ro'yxati

To'g'ri zanjir (forward chaining): yangi fakt chiqmay qolguncha qoidalar qo'llanadi, izoh saqlanadi.
"""
from .common import Natija

BELGI = "TAVSIYA: "
QOIDALAR = [
    ({"kompyuter yoqilmaydi", "quvvat chirog'i o'chiq"}, "elektr ta'minoti nosoz"),
    ({"elektr ta'minoti nosoz"}, BELGI + "rozetka va quvvat kabelini tekshiring, kerak bo'lsa ta'minot blokini almashtiring"),
    ({"ekran qora", "tizim bloki ishlayapti"}, "monitor yoki kabel nosoz"),
    ({"monitor yoki kabel nosoz"}, BELGI + "HDMI/VGA kabelni qayta ulang va boshqa monitor bilan sinab ko'ring"),
    ({"kompyuter sekin ishlaydi", "ventilyator juda shovqinli"}, "qizib ketish"),
    ({"kompyuter o'z-o'zidan qayta yuklanadi", "ventilyator juda shovqinli"}, "qizib ketish"),
    ({"qizib ketish"}, BELGI + "changni tozalang va protsessor termopastasini almashtiring"),
    ({"kompyuter sekin ishlaydi", "xotira to'lgan"}, BELGI + "keraksiz fayllarni o'chiring yoki qo'shimcha RAM o'rnating"),
    ({"internet yo'q", "boshqa qurilmalarda internet bor"}, BELGI + "Wi-Fi adapter drayverini yangilang va tarmoq sozlamalarini tiklang"),
    ({"internet yo'q", "boshqa qurilmalarda ham internet yo'q"}, BELGI + "routerni o'chirib-yoqing, hal bo'lmasa provayderga qo'ng'iroq qiling"),
    ({"kompyuter o'z-o'zidan qayta yuklanadi"}, BELGI + "virusga tekshiring va RAMni memtest dasturi bilan sinab ko'ring"),
    ({"yoqilganda ovozli signal beradi"}, BELGI + "signal kodini anakart qo'llanmasidan toping va RAMni qayta o'rnating"),
]


def xulosa_chiqar(faktlar):
    """(barcha faktlar, izohlar ro'yxati) qaytaradi."""
    fakt = {str(f).strip().lower() for f in faktlar}
    izoh, yangi = [], True
    while yangi:
        yangi = False
        for shart, natija in QOIDALAR:
            if shart <= fakt and natija not in fakt:
                fakt.add(natija)
                izoh.append(f"{' + '.join(sorted(shart))}  =>  {natija}")
                yangi = True
    return fakt, izoh


def ishlat(faktlar):
    fakt, _ = xulosa_chiqar(faktlar)
    return sorted(f[len(BELGI):] for f in fakt if f.startswith(BELGI))


def tushuntir(faktlar):
    return xulosa_chiqar(faktlar)[1] or ["Bu faktlar uchun mos qoida topilmadi."]


SINOV = [
    ({"kompyuter yoqilmaydi", "quvvat chirog'i o'chiq"}, "rozetka"),
    ({"ekran qora", "tizim bloki ishlayapti"}, "HDMI"),
    ({"kompyuter sekin ishlaydi", "ventilyator juda shovqinli"}, "termopasta"),
    ({"kompyuter sekin ishlaydi", "xotira to'lgan"}, "RAM"),
    ({"internet yo'q", "boshqa qurilmalarda ham internet yo'q"}, "router"),
    ({"yoqilganda ovozli signal beradi"}, "signal"),
]
QIYIN = [
    ({"klaviatura yozmayapti"}, "qoidada bunday nosozlik yo'q"),
    ({"printer chop etmaydi"}, "qoidada printer haqida hech narsa yo'q"),
    ({"ekran miltillaydi"}, "faqat 'ekran qora' holati yozilgan"),
    ({"kompyuter yoqilmaydi"}, "bitta fakt yetarli emas: 'quvvat chirog'i' haqida ma'lumot kerak"),
]


def yarat() -> Natija:
    togri = sum(any(k.lower() in t.lower() for t in ishlat(f)) for f, k in SINOV)
    xatolar = [{"faktlar": sorted(f), "natija": ishlat(f), "sabab": s} for f, s in QIYIN if not ishlat(f)]
    return Natija(3, "Ekspert tizim: kompyuter nosozligi", f"Qoidalarga asoslangan tizim ({len(QOIDALAR)} qoida)",
                  togri / len(SINOV), f"o'z sinov misollarida to'g'ri javoblar ulushi ({len(SINOV)} ta)",
                  ishlat, xatolar, 'ishlat({"ekran qora", "tizim bloki ishlayapti"})')
