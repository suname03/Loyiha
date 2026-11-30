"""4-karta. Kafe sharhlari. ishlat("Ovqat juda mazali") -> 0 yoki 1 (1 = yaxshi)"""
import pandas as pd
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score
from sklearn.model_selection import train_test_split

from .common import DATA, RANDOM_STATE, Natija

QIYIN = [("Ovqat mazali emas", 0), ("Yomon emas, yana kelaman", 1),
         ("Kutganimdan ham zo'r chiqdi", 1), ("Pul tashladim, afsus", 0)]


def yarat() -> Natija:
    df = pd.read_csv(DATA / "kafe.csv")
    X_train, X_test, y_train, y_test = train_test_split(
        df["matn"], df["baho"], test_size=0.2, random_state=RANDOM_STATE, stratify=df["baho"])
    vektor = CountVectorizer(lowercase=True)
    model = LogisticRegression(max_iter=1000).fit(vektor.fit_transform(X_train), y_train)
    tp = model.predict(vektor.transform(X_test))
    metrika = float(accuracy_score(y_test, tp))

    def ishlat(matn):
        return int(model.predict(vektor.transform([matn]))[0])

    xatolar = [{"matn": m, "haqiqiy": int(h), "bashorat": int(p), "manba": "test"}
               for m, h, p in zip(X_test, y_test, tp) if h != p]
    xatolar += [{"matn": m, "haqiqiy": h, "bashorat": ishlat(m), "manba": "qiyin misol"}
                for m, h in QIYIN if ishlat(m) != h]
    return Natija(4, "Kafe sharhlari: yaxshi yoki yomon", "CountVectorizer + LogisticRegression",
                  metrika, "aniqlik (accuracy)", ishlat, xatolar, 'ishlat("Ovqat juda mazali")')
