import streamlit as st
from src import theme
from src.data import INCOME, SPEND
from src.segments import global_insights, STRATEGY


def render(df, prof):
    theme.header("Business Insights", "Every statement below is computed from the actual cluster statistics.")
    g = global_insights(prof, df)
    P = lambda k: prof.loc[g[k]]
    qa = [("High spending score", "top_spend", lambda p: f"{p.Label} ({p.Name}) has the highest average spending score at {p.AvgSpend:.1f}."),
          ("High income", "top_income", lambda p: f"{p.Label} ({p.Name}) has the highest average income at {p.AvgIncome:.1f}k$."),
          ("Needs targeted marketing", "low_spend", lambda p: f"{p.Label} ({p.Name}) has the lowest spending score ({p.AvgSpend:.1f}); {int(p.Customers)} customers could be re-engaged."),
          ("Premium product target", "untapped", lambda p: f"{p.Label} ({p.Name}) combines {p.AvgIncome:.1f}k$ income with a modest {p.AvgSpend:.1f} spend score - room to grow premium sales."),
          ("Engaged value segment", "value_engaged", lambda p: f"{p.Label} ({p.Name}) spends actively ({p.AvgSpend:.1f}) despite below-average income ({p.AvgIncome:.1f}k$)."),
          ("Largest segment", "largest", lambda p: f"{p.Label} ({p.Name}) is {p.Share:.1f}% of the base ({int(p.Customers)} customers).")]
    for i in range(0, 6, 3):
        for col, (t, k, fn) in zip(st.columns(3), qa[i:i + 3]):
            p = P(k)
            col.markdown(f'<div class="card" style="border-top:2px solid {p.Color}"><div class="kpi-label">{t}</div>'
                         f'<p class="desc" style="margin-top:.5rem;font-size:.92rem">{fn(p)}</p></div>', unsafe_allow_html=True)
        st.write("")
    theme.section("Marketing strategy by segment")
    for cid, p in prof.sort_values("AvgSpend", ascending=False).iterrows():
        recs = "".join(f"<li>{x}</li>" for x in STRATEGY[p.Name])
        st.markdown(f'<div class="card" style="border-left:3px solid {p.Color};margin-bottom:.8rem"><div class="seg-head"><div class="seg-name">{p.Label} - {p.Name}</div>'
                    f'{theme.pill(f"Income {p.IncomeLevel} / Spend {p.SpendLevel}", p.Color)}</div>'
                    f'<p class="desc">{p.Description}</p><ul class="recs">{recs}</ul></div>', unsafe_allow_html=True)
