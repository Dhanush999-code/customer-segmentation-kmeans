import streamlit as st
from src import charts, theme
from src.data import INCOME, SPEND
from src.segments import global_insights


def render(df, prof):
    theme.header("Overview", "A live summary of your customer base, segmented by the trained K-Means model.")
    g = global_insights(prof, df)
    big = prof.loc[g["largest"]]
    cols = st.columns(5)
    cards = [("Total customers", f"{len(df):,}", "records analysed", "#e6e8ef"),
             ("Segments", "5", "K-Means clusters", "#a5b4fc"),
             ("Largest segment", big.Label, f"{big.Name} - {int(big.Customers)} customers", big.Color),
             ("Avg annual income", f"{df[INCOME].mean():.1f}k$", f"median {df[INCOME].median():.1f}k$", "#67e8f9"),
             ("Avg spending score", f"{df[SPEND].mean():.1f}", f"median {df[SPEND].median():.1f}", "#c4b5fd")]
    for c, (a, b, n, col) in zip(cols, cards):
        c.markdown(theme.kpi(a, b, n, col), unsafe_allow_html=True)
    st.write("")
    left, right = st.columns([5, 7])
    left.plotly_chart(charts.distribution_donut(prof), use_container_width=True)
    right.plotly_chart(charts.scatter(df, prof, height=400, title="Annual income vs spending score"), use_container_width=True)
    c1, c2 = st.columns(2)
    c1.plotly_chart(charts.bar(prof, "Customers", "Customers per segment", "Customers", ".0f"), use_container_width=True)
    c2.plotly_chart(charts.income_vs_spend(prof), use_container_width=True)

    theme.section("Key business insights")
    sp, inc, ut = prof.loc[g["top_spend"]], prof.loc[g["top_income"]], prof.loc[g["untapped"]]
    items = [(sp, "Highest spenders", f"{sp.Label} ({sp.Name}) leads with an average spending score of {sp.AvgSpend:.1f} across {int(sp.Customers)} customers."),
             (inc, "Highest income", f"{inc.Label} ({inc.Name}) earns the most, averaging {inc.AvgIncome:.1f}k$ per year."),
             (ut, "Untapped potential", f"{ut.Label} ({ut.Name}) has above-average income ({ut.AvgIncome:.1f}k$) but only a {ut.AvgSpend:.1f} spending score.")]
    for col, (p, t, txt) in zip(st.columns(3), items):
        col.markdown(f'<div class="card" style="border-left:3px solid {p.Color}"><div class="kpi-label">{t}</div>'
                     f'<p class="desc" style="margin-top:.5rem">{txt}</p></div>', unsafe_allow_html=True)
