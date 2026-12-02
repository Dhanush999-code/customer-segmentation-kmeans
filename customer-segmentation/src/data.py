"""Data + model layer. Mirrors the original notebook exactly:
X = [Annual Income (k$), Spending Score (1-100)], no scaling, KMeans(k=5)."""
from pathlib import Path
import pickle
import numpy as np
import pandas as pd
import streamlit as st

ROOT = Path(__file__).resolve().parent.parent
MODEL_PATH = ROOT / "model" / "kmeans_model.pkl"
INCOME, SPEND = "Annual Income (k$)", "Spending Score (1-100)"
FEATURES = [INCOME, SPEND]          # order used in the notebook: iloc[:, [3, 4]]
DATA_CANDIDATES = [ROOT / "data" / "Mall_Customers.csv", ROOT / "data" / "customer_data.csv"]


@st.cache_resource(show_spinner=False)
def load_model():
    with open(MODEL_PATH, "rb") as f:
        model = pickle.load(f)
    if getattr(model, "n_clusters", None) != 5 or model.n_features_in_ != 2:
        raise ValueError("Unexpected model: expected KMeans with 5 clusters and 2 features.")
    return model


@st.cache_data(show_spinner=False)
def load_customers() -> pd.DataFrame:
    path = next((p for p in DATA_CANDIDATES if p.exists()), None)
    if path is None:
        raise FileNotFoundError("No dataset found in /data (Mall_Customers.csv or customer_data.csv).")
    df = pd.read_csv(path)
    missing = [c for c in FEATURES if c not in df.columns]
    if missing:
        raise ValueError(f"Dataset is missing required columns: {missing}")
    df = df.dropna(subset=FEATURES).copy()
    df[FEATURES] = df[FEATURES].apply(pd.to_numeric, errors="coerce")
    df = df.dropna(subset=FEATURES).reset_index(drop=True)
    if "CustomerID" not in df.columns:
        df.insert(0, "CustomerID", np.arange(1, len(df) + 1))
    model = load_model()
    df["Cluster"] = model.predict(df[FEATURES].to_numpy())   # raw array, same as notebook
    return df


def predict(income: float, spending: float):
    """Returns (cluster_id, distances_to_each_centroid)."""
    model = load_model()
    x = np.array([[income, spending]], dtype=float)
    cid = int(model.predict(x)[0])
    dist = np.linalg.norm(model.cluster_centers_ - x, axis=1)
    return cid, dist
