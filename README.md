# Customer Intelligence Dashboard

Premium Streamlit dashboard on top of your trained K-Means customer segmentation model.

## ML workflow (taken from your notebook)
- Dataset: Mall Customers (200 rows: CustomerID, Gender, Age, Annual Income (k$), Spending Score (1-100)); no nulls.
- Features, in order: `Annual Income (k$)`, `Spending Score (1-100)` (`iloc[:, [3, 4]]`).
- No scaling. `KMeans(n_clusters=5, init="k-means++", random_state=0)`, elbow method chose k=5.
- The dashboard loads `model/kmeans_model.pkl` and calls `.predict()` on raw values. Nothing is retrained.
- Cluster N in the app = notebook "Cluster N" (model label N-1).

## Run locally (VS Code terminal)
```bash
python -m venv venv
venv\Scripts\activate          # macOS/Linux: source venv/bin/activate
pip install -r requirements.txt
streamlit run app.py
```
`scikit-learn==1.6.1` is pinned because the pickle was saved with that version.

## Using your full dataset
`data/customer_data.csv` only holds the two model features (rebuilt from your notebook output). To enable Age/Gender in the Explorer,
copy your original `Mall_Customers.csv` into `data/`; it is picked up automatically.

## Structure
```
app.py            entry point, sidebar navigation
model/            kmeans_model.pkl
data/             customer_data.csv (or Mall_Customers.csv)
src/data.py       model + data loading, prediction
src/segments.py   cluster profiling, names, strategies
src/charts.py     Plotly charts (fixed colour per cluster)
src/theme.py      custom CSS + HTML components
views/            overview, segments, predict, explorer, insights
```
