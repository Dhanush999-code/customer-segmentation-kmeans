import streamlit as st
from src import charts, theme


def render(df, prof):
    theme.header("Customer Segments", "Five behavioural segments, profiled from the actual cluster statistics.")
    rows = list(prof.itertuples())
    for i in range(0, 5, 3):
        cols = st.columns(3)
        for col, p in zip(cols, rows[i:i + 3]):
            col.markdown(theme.segment_card(prof.loc[p.Index]), unsafe_allow_html=True)
        st.write("")
    c1, c2 = st.columns(2)
    c1.plotly_chart(charts.bar(prof, "AvgIncome", "Average annual income by cluster", "Income (k$)"), use_container_width=True)
    c2.plotly_chart(charts.bar(prof, "AvgSpend", "Average spending score by cluster", "Spending score"), use_container_width=True)
    c3, c4 = st.columns(2)
    from src.data import INCOME, SPEND
    c3.plotly_chart(charts.box(df, prof, INCOME, "Income spread per cluster"), use_container_width=True)
    c4.plotly_chart(charts.box(df, prof, SPEND, "Spending-score spread per cluster"), use_container_width=True)
