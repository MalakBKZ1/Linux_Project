"""Application Flask : analyse du dataset Breast Cancer Wisconsin."""
from pathlib import Path
import numpy as np
import pandas as pd
from flask import Flask, jsonify, render_template, request
from sklearn.cluster import KMeans
from sklearn.decomposition import PCA
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import silhouette_score
from sklearn.model_selection import cross_val_score

CSV = Path(__file__).parent / "data" / "breast_cancer_clean.csv"
app = Flask(__name__)


def build():
    df = pd.read_csv(CSV).dropna()
    feats = list(df.columns[1:10])
    X = df[feats].to_numpy(dtype=float)
    y = (df["Class"] == 4).astype(int).to_numpy()
    Z = PCA(n_components=2).fit(X)
    pts = Z.transform(X)
    cl = KMeans(n_clusters=2, n_init=10, random_state=42).fit_predict(pts)
    if (cl == y).mean() < 0.5:
        cl = 1 - cl
    lr = LogisticRegression(max_iter=2000)
    cv = cross_val_score(lr, X, y, cv=5).mean()
    lr.fit(X, y)
    data = dict(
        n=len(df), nb=int((y == 0).sum()), nm=int((y == 1).sum()), f=feats,
        mb=[round(v, 2) for v in X[y == 0].mean(0)],
        mm=[round(v, 2) for v in X[y == 1].mean(0)],
        corr=[round(float(np.corrcoef(X[:, i], y)[0, 1]), 3) for i in range(9)],
        var=[round(v * 100, 1) for v in Z.explained_variance_ratio_],
        agree=round(float((cl == y).mean()) * 100, 1),
        sil=round(float(silhouette_score(pts, cl)), 3), cv=round(cv * 100, 1),
        hist={f: [[int(((df[f] == v) & (y == c)).sum()) for v in range(1, 11)] for c in (0, 1)] for f in feats},
        pts=[[round(float(a), 1), round(float(b), 1), int(c), int(k)] for (a, b), c, k in zip(pts, y, cl)],
        fp=int(((cl == 1) & (y == 0)).sum()), fn=int(((cl == 0) & (y == 1)).sum()),
    )
    return data, lr


DATA, MODEL = build()


@app.route("/")
def index():
    return render_template("index.html", data=DATA)


@app.route("/api/data")
def api_data():
    return jsonify(DATA)


@app.route("/api/predict", methods=["POST"])
def api_predict():
    vals = (request.get_json(silent=True) or {}).get("values")
    if not isinstance(vals, list) or len(vals) != 9 or not all(isinstance(v, (int, float)) and 1 <= v <= 10 for v in vals):
        return jsonify(error="values doit contenir 9 nombres entre 1 et 10"), 400
    p = float(MODEL.predict_proba([vals])[0][1])
    return jsonify(probability_malignant=round(p, 4), label="malin" if p > 0.5 else "bénin")


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)
