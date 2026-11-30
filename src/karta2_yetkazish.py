"""2-karta. Yetkazish kechikadimi? ishlat(8) -> 0 yoki 1 (1 = 30 daqiqadan oshadi)"""
import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier
from sklearn.tree import DecisionTreeClassifier

from .common import DATA, RANDOM_STATE, Natija


def yarat() -> Natija:
    df = pd.read_csv(DATA / "yetkazish.csv")
    df["kechikdi"] = (df["daqiqa"] > 30).astype(int)
    # "daqiqa" belgi sifatida olinmaydi: javob aynan shundan hisoblangan (ma'lumot sizib chiqishi)
    X, y = df[["km"]], df["kechikdi"]
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=RANDOM_STATE, stratify=y)
    modellar = {"LogisticRegression": LogisticRegression(),
                "DecisionTreeClassifier": DecisionTreeClassifier(max_depth=3, random_state=RANDOM_STATE),
                "KNeighborsClassifier": KNeighborsClassifier(n_neighbors=5)}
    aniqlik = {}
    for nom, m in modellar.items():
        m.fit(X_train, y_train)
        aniqlik[nom] = accuracy_score(y_test, m.predict(X_test))
    eng = max(aniqlik, key=aniqlik.get)
    model = modellar[eng]

    def ishlat(km):
        return int(model.predict(pd.DataFrame([{"km": km}]))[0])

    xatolar = []

    def qosh(idx, manba):
        xatolar.append({"qator": int(idx), "km": float(df.loc[idx, "km"]), "haqiqiy_daqiqa": int(df.loc[idx, "daqiqa"]),
                        "haqiqiy": int(y[idx]), "bashorat": int(model.predict(X.loc[[idx]])[0]), "manba": manba})

    tp = pd.Series(model.predict(X_test), index=X_test.index)
    for idx in y_test.index[tp != y_test]:
        qosh(idx, "test")
    if len(xatolar) < 2:
        hamma = pd.Series(model.predict(X), index=X.index)
        for idx in y.index[hamma != y]:
            if idx not in {x["qator"] for x in xatolar}:
                qosh(idx, "butun ma'lumot")
            if len(xatolar) >= 3:
                break
    return Natija(2, "Yetkazish kechikadimi?", eng, float(aniqlik[eng]), "aniqlik (accuracy)",
                  ishlat, xatolar, "ishlat(8)")
