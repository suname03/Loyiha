"""1-karta. Imtihon bali bashoratchisi. ishlat(5, 80) -> son (ball)"""
import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeRegressor

from .common import DATA, RANDOM_STATE, Natija


def yarat() -> Natija:
    df = pd.read_csv(DATA / "imtihon.csv")
    y = df[df.columns[-1]]
    X = pd.get_dummies(df.drop(columns=[df.columns[-1]]))
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=RANDOM_STATE)
    lin = LinearRegression().fit(X_train, y_train)
    tree = DecisionTreeRegressor(random_state=RANDOM_STATE).fit(X_train, y_train)
    mae_lin = mean_absolute_error(y_test, lin.predict(X_test))
    mae_tree = mean_absolute_error(y_test, tree.predict(X_test))
    if mae_lin <= mae_tree:
        model, nom, metrika = lin, "LinearRegression", float(mae_lin)
    else:
        model, nom, metrika = tree, "DecisionTreeRegressor", float(mae_tree)

    def ishlat(soat, davomat):
        qator = pd.DataFrame([{"soat": soat, "davomat": davomat}], columns=X.columns)
        return float(model.predict(qator)[0])

    pred = pd.Series(model.predict(X_test), index=X_test.index)
    xato = (y_test - pred).abs()
    xatolar = [{"qator": int(i), "soat": float(df.loc[i, "soat"]), "davomat": float(df.loc[i, "davomat"]),
                "haqiqiy": float(y_test[i]), "bashorat": round(float(pred[i]), 2), "xato": round(float(xato[i]), 2)}
               for i in xato.sort_values(ascending=False).head(3).index]
    return Natija(1, "Imtihon bali bashoratchisi", nom, metrika, "MAE (o'rtacha xato, ball)",
                  ishlat, xatolar, "ishlat(5, 80)")
