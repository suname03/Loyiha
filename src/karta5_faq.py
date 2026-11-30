"""5-karta. Python xatolari FAQ-boti. ishlat("NameError nima?") -> javob matni"""
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

from .common import DATA, Natija

CHEGARA = 0.25
TOPILMADI = "Kechirasiz, bu savolga javob topa olmadim. Python xatolari haqida so'rang."
SINOV = [
    ("NameError nima?", "NameError xatosi nima?"),
    ("IndentationError ni qanday tuzataman?", "IndentationError qanday tuzatiladi?"),
    ("ZeroDivisionError qachon chiqadi?", "ZeroDivisionError qachon chiqadi?"),
    ("Lug'atda KeyError nega chiqyapti?", "KeyError lug'atda nega chiqadi?"),
    ("Bugun ob-havo qanday bo'ladi?", None),
    ("Toshkentda eng yaxshi restoran qayerda?", None),
]
QIYIN = [("Indentatsiya xatosi nima", "IndentationError qanday tuzatiladi?"),
         ("Xato chiqdi", "SyntaxError chiqdi nima qilay?"),
         ("What is a NameError?", "NameError xatosi nima?")]


def yarat() -> Natija:
    df = pd.read_csv(DATA / "xatolar_faq.csv")
    vektor = TfidfVectorizer(lowercase=True)
    M = vektor.fit_transform(df["savol"])

    def top(savol):
        s = cosine_similarity(vektor.transform([savol]), M)[0]
        i = int(s.argmax())
        return i, float(s[i])

    def ishlat(savol):
        i, ox = top(savol)
        return df["javob"].iloc[i] if ox >= CHEGARA else TOPILMADI

    def togrimi(savol, kutilgan):
        if kutilgan is None:
            return ishlat(savol) == TOPILMADI
        return ishlat(savol) == df.loc[df["savol"] == kutilgan, "javob"].iloc[0]

    metrika = sum(togrimi(s, k) for s, k in SINOV) / len(SINOV)
    xatolar = []
    for savol, kutilgan in SINOV + QIYIN:
        if not togrimi(savol, kutilgan):
            i, ox = top(savol)
            xatolar.append({"savol": savol, "kutilgan": kutilgan or "(javob topilmasligi kerak)",
                            "bot_tanladi": df["savol"].iloc[i], "oxshashlik": round(ox, 3)})
    return Natija(5, "Python xatolari bo'yicha FAQ-bot", "TfidfVectorizer + cosine_similarity", float(metrika),
                  f"o'z sinov misollarida to'g'ri javoblar ulushi ({len(SINOV)} ta, 2 tasi mavzuga aloqasiz)",
                  ishlat, xatolar, 'ishlat("NameError nima?")')
