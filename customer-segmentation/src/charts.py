"""Plotly charts - one fixed colour per cluster everywhere."""
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from .data import INCOME, SPEND
from .segments import PALETTE

FONT = dict(family="Inter, sans-serif", color="#c3c8d6")
GRID = "rgba(255,255,255,.06)"


def _style(fig, h=420, legend=True):
    fig.update_layout(height=h, paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)", font=FONT,
                      margin=dict(l=20, r=20, t=50, b=20), showlegend=legend,
                      legend=dict(bgcolor="rgba(0,0,0,0)", orientation="h", y=-0.2, x=0),
                      title=dict(font=dict(size=15, color="#e6e8ef"), x=0.02),
                      hoverlabel=dict(bgcolor="#12141c", bordercolor="#6366f1", font=dict(family="Inter")))
    fig.update_xaxes(gridcolor=GRID, zeroline=False)
    fig.update_yaxes(gridcolor=GRID, zeroline=False)
    return fig


def scatter(df, prof, point=None, height=480, title="Customer clusters: income vs spending"):
    fig = go.Figure()
    for cid, p in prof.iterrows():
        d = df[df.Cluster == cid]
        fig.add_trace(go.Scatter(x=d[INCOME], y=d[SPEND], mode="markers", name=f"{p.Label} - {p.Name}",
                                 marker=dict(size=10, color=p.Color, opacity=.85, line=dict(width=1, color="rgba(255,255,255,.35)")),
                                 customdata=np.c_[d.CustomerID], hovertemplate=f"<b>{p.Label}</b> ({p.Name})<br>Customer #%{{customdata[0]}}"
                                 "<br>Income: %{x}k$<br>Spending: %{y}<extra></extra>"))
    fig.add_trace(go.Scatter(x=prof.CentroidIncome, y=prof.CentroidSpend, mode="markers", name="Centroids",
                             marker=dict(symbol="diamond", size=15, color="#fff", line=dict(width=2, color=list(prof.Color))),
                             hovertemplate="Centroid<br>Income: %{x:.1f}k$<br>Spending: %{y:.1f}<extra></extra>"))
    if point:
        fig.add_trace(go.Scatter(x=[point[0]], y=[point[1]], mode="markers", name="New customer",
                                 marker=dict(symbol="star", size=24, color="#fff", line=dict(width=2, color=point[2])),
                                 hovertemplate="New customer<br>Income: %{x}k$<br>Spending: %{y}<extra></extra>"))
    fig.update_layout(xaxis_title=INCOME, yaxis_title=SPEND, title=title)
    return _style(fig, height)


def distribution_donut(prof):
    fig = go.Figure(go.Pie(labels=prof.Label + " - " + prof.Name, values=prof.Customers, hole=.62, sort=False,
                           marker=dict(colors=list(prof.Color), line=dict(color="#07080d", width=3)),
                           textinfo="percent", hovertemplate="%{label}<br>%{value} customers (%{percent})<extra></extra>"))
    fig.update_layout(title="Customer distribution by segment")
    return _style(fig, 400)


def bar(prof, col, title, ylabel, fmt=".1f"):
    fig = go.Figure(go.Bar(x=prof.Label, y=prof[col], marker=dict(color=list(prof.Color), line=dict(width=0)),
                           text=prof[col].map(lambda v: f"{v:{fmt}}"), textposition="outside", customdata=prof.Name,
                           hovertemplate="%{x} (%{customdata})<br>" + ylabel + ": %{y:.1f}<extra></extra>"))
    fig.update_layout(title=title, yaxis_title=ylabel, bargap=.35)
    fig.update_yaxes(range=[0, prof[col].max() * 1.18])
    return _style(fig, 360, legend=False)


def income_vs_spend(prof):
    fig = go.Figure()
    fig.add_bar(x=prof.Label, y=prof.AvgIncome, name="Avg income (k$)", marker_color="#6366f1")
    fig.add_bar(x=prof.Label, y=prof.AvgSpend, name="Avg spending score", marker_color="#22d3ee")
    fig.update_layout(barmode="group", title="Income vs spending score by segment", bargap=.3)
    return _style(fig, 360)


def distance_bars(prof, dist, pred):
    order = np.argsort(dist)
    fig = go.Figure(go.Bar(y=[prof.loc[i].Label for i in order][::-1], x=[dist[i] for i in order][::-1], orientation="h",
                           marker=dict(color=[PALETTE[i] if i == pred else "rgba(255,255,255,.18)" for i in order][::-1]),
                           text=[f"{dist[i]:.1f}" for i in order][::-1], textposition="outside",
                           hovertemplate="%{y}<br>Distance: %{x:.2f}<extra></extra>"))
    fig.update_layout(title="Distance to each centroid (lower = closer)")
    fig.update_xaxes(range=[0, max(dist) * 1.15])
    return _style(fig, 300, legend=False)


def box(df, prof, col, title):
    fig = go.Figure()
    for cid, p in prof.iterrows():
        fig.add_trace(go.Box(y=df[df.Cluster == cid][col], name=p.Label, marker_color=p.Color, boxmean=True))
    fig.update_layout(title=title)
    return _style(fig, 360, legend=False)
