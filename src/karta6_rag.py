"""6-karta. Hujjat bo'yicha savol-javob (RAG). ishlat("Funksiya nima?") -> javob + manba"""
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

from .common import DATA, Natija

FAYL = "python_qollanma.txt"
CHEGARA = 0.2
TOPILMADI = "Qo'llanmada bu savolga javob topilmadi."

# (savol, javob qaysi bo'lakda bo'lishi kerak: 1 dan boshlab, yoki None - qo'llanmada yo'q)
SINOV = [
    ("Funksiya nima?", 7),
    ("Lug'at nima va undan qiymat qanday olinadi?", 3),
    ("Ro'yxatga yangi element qanday qo'shiladi?", 2),
    ("Faylni qanday o'qiladi?", 10),
    ("Futbolda offsayd nima?", None),
    ("Tashkentda ob-havo qanday?", None),
]
# O'zimiz o'ylab topgan qiyin savollar: so'zlar qo'llanmadagi bilan mos emas
QIYIN = [
    ("Qiymat saqlash uchun nima ishlatiladi?", 1),      # "o'zgaruvchi" so'zi yo'q
    ("Dastur xatoda to'xtab qolmasligi uchun nima qilish kerak?", 9),
    ("Python nima?", None),
    ("Nega kod hech qachon tugamayapti?", 6),            # ma'no bor, so'z yo'q
    ("Yig'indini hisoblab qaytaradigan kod yozish", 7),
]


def yarat() -> Natija:
    matn = (DATA / FAYL).read_text(encoding="utf-8").replace("\r\n", "\n")
    bolaklar = [b.strip() for b in matn.split("\n\n") if b.strip()]
    vektor = TfidfVectorizer(analyzer="char_wb", ngram_range=(3, 5), lowercase=True)
    M = vektor.fit_transform(bolaklar)

    def top(savol):
        s = cosine_similarity(vektor.transform([savol]), M)[0]
        i = int(s.argmax())
        return i, float(s[i])

    def ishlat(savol):
        i, ox = top(savol)
        if ox < CHEGARA:
            return TOPILMADI
        return f"{bolaklar[i]}\n\n[Manba: {FAYL}, {i + 1}-bo'lak]"

    def togrimi(savol, kutilgan):
        i, ox = top(savol)
        if kutilgan is None:
            return ox < CHEGARA
        return ox >= CHEGARA and i + 1 == kutilgan

    metrika = sum(togrimi(s, k) for s, k in SINOV) / len(SINOV)
    xatolar = []
    for savol, kutilgan in SINOV + QIYIN:
        if not togrimi(savol, kutilgan):
            i, ox = top(savol)
            xatolar.append({"savol": savol, "kutilgan_bolak": kutilgan if kutilgan else "(topilmasligi kerak)",
                            "topilgan_bolak": i + 1, "oxshashlik": round(ox, 3)})
    return Natija(6, "Hujjat bo'yicha savol-javob (RAG)", "TfidfVectorizer(char_wb, 3-5) + cosine_similarity",
                  float(metrika), f"o'z sinov misollarida to'g'ri javoblar ulushi ({len(SINOV)} ta, 2 tasi mavzuga aloqasiz)",
                  ishlat, xatolar, 'ishlat("Funksiya nima?")')
