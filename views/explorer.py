import streamlit as st
import pandas as pd
from src import charts, theme
from src.data import INCOME, SPEND


def render(df, prof):
    theme.header("Customer Explorer", "Search, filter and compare individual customer records and segments.")
    names = {c: f"{p.Label} - {p.Name}" for c, p in prof.iterrows()}
    d = df.assign(Segment=df.Cluster.map(names), Label=df.Cluster.map(prof.Label))
    tab1, tab2, tab3 = st.tabs(["Records", "Customer detail", "Compare segments"])

    with tab1:
        f1, f2, f3 = st.columns([2, 3, 3])
        q = f1.text_input("Search", placeholder="Customer ID or segment name")
        sel = f2.multiselect("Segments", list(names), default=list(names), format_func=names.get)
        ir = f3.slider("Annual income (k$)", int(df[INCOME].min()), int(df[INCOME].max()), (int(df[INCOME].min()), int(df[INCOME].max())))
        sr = st.slider("Spending score", 1, 100, (1, 100))
        v = d[d.Cluster.isin(sel) & d[INCOME].between(*ir) & d[SPEND].between(*sr)]
        if q.strip():
            v = v[v.CustomerID.astype(str).str.contains(q.strip(), case=False) | v.Segment.str.contains(q.strip(), case=False)]
        st.caption(f"{len(v)} of {len(d)} customers")
        show = [c for c in ["CustomerID", "Gender", "Age", INCOME, SPEND, "Segment"] if c in v.columns]
        st.dataframe(v[show], hide_index=True, use_container_width=True, height=420,
                     column_config={SPEND: st.column_config.ProgressColumn(SPEND, min_value=0, max_value=100, format="%d"),
                                    INCOME: st.column_config.NumberColumn(INCOME, format="%d k$")})
        st.download_button("Download filtered CSV", v[show].to_csv(index=False), "customers_filtered.csv", "text/csv")

    with tab2:
        cid = st.selectbox("Customer ID", d.CustomerID.tolist())
        r = d[d.CustomerID == cid].iloc[0]
        p = prof.loc[r.Cluster]
        a, b = st.columns([4, 7])
        extra = "".join(f'<div class="stat"><b>{r[c]}</b><span>{c}</span></div>' for c in ["Gender", "Age"] if c in d.columns)
        a.markdown(f'<div class="card" style="border-top:2px solid {p.Color}"><div class="kpi-label">Customer #{cid}</div>'
                   f'<div class="seg-name" style="color:{p.Color}">{p.Label} - {p.Name}</div>'
                   f'<div class="stat-row"><div class="stat"><b>{r[INCOME]:g}k$</b><span>Income</span></div>'
                   f'<div class="stat"><b>{r[SPEND]:g}</b><span>Spending</span></div>{extra}</div>'
                   f'<p class="desc">vs segment average: income {r[INCOME] - p.AvgIncome:+.1f}k$, spending {r[SPEND] - p.AvgSpend:+.1f}.</p></div>',
                   unsafe_allow_html=True)
        pt = (r[INCOME], r[SPEND], p.Color)
        b.plotly_chart(charts.scatter(df, prof, point=pt, height=360, title=f"Customer #{cid} in context"), use_container_width=True)

    with tab3:
        c1, c2 = st.columns(2)
        s1 = c1.selectbox("Segment A", list(names), index=0, format_func=names.get)
        s2 = c2.selectbox("Segment B", list(names), index=1, format_func=names.get)
        cmp = pd.DataFrame({names[s]: [int(prof.loc[s].Customers), f"{prof.loc[s].Share:.1f}%", round(prof.loc[s].AvgIncome, 1),
                                       round(prof.loc[s].AvgSpend, 1), f"{prof.loc[s].MinIncome:g} - {prof.loc[s].MaxIncome:g}",
                                       f"{prof.loc[s].MinSpend:g} - {prof.loc[s].MaxSpend:g}"] for s in dict.fromkeys([s1, s2])},
                           index=["Customers", "Share", "Avg income (k$)", "Avg spending", "Income range (k$)", "Spending range"])
        st.dataframe(cmp, use_container_width=True)
        sub = prof.loc[list(dict.fromkeys([s1, s2]))]
        st.plotly_chart(charts.income_vs_spend(sub), use_container_width=True)
