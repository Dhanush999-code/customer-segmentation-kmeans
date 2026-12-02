import streamlit as st
from src import charts, theme
from src.data import INCOME, SPEND, predict
from src.segments import STRATEGY


def render(df, prof):
    theme.header("Customer Prediction", "Enter a customer's details and let your trained K-Means model assign the segment.")
    imin, imax = int(df[INCOME].min()), int(df[INCOME].max())
    form, out = st.columns([4, 8])
    with form:
        st.markdown('<div class="card"><div class="kpi-label">Model inputs</div>'
                    '<p class="desc">The model was trained on exactly these two features (unscaled).</p></div>', unsafe_allow_html=True)
        with st.form("predict"):
            income = st.number_input(INCOME, min_value=0.0, max_value=500.0, value=60.0, step=1.0,
                                     help=f"Training data ranged from {imin}k$ to {imax}k$.")
            spend = st.slider(SPEND, 1, 100, 50)
            go = st.form_submit_button("Predict segment", use_container_width=True)
    with out:
        if not go:
            st.markdown('<div class="card" style="text-align:center;padding:3.2rem 1rem"><div class="kpi-label">Awaiting input</div>'
                        '<p class="desc">Set income and spending score, then click <b>Predict segment</b>.</p></div>', unsafe_allow_html=True)
            st.plotly_chart(charts.scatter(df, prof, height=400), use_container_width=True)
            return
        try:
            cid, dist = predict(income, float(spend))
        except Exception as e:  # invalid input / model error
            st.error(f"Prediction failed: {e}")
            return
        p = prof.loc[cid]
        if not imin <= income <= imax:
            st.warning(f"Income {income:g}k$ is outside the training range ({imin}-{imax}k$); the result is an extrapolation.")
        st.markdown(f'<div class="result" style="border-color:{p.Color}88;background:radial-gradient(circle at 50% 0%,{p.Color}33,rgba(255,255,255,.02) 70%);'
                    f'box-shadow:0 0 60px -15px {p.Color}"><div class="kpi-label">Predicted segment</div>'
                    f'<div class="big" style="color:{p.Color}">{p.Label}</div><div class="seg-name">{p.Name}</div>'
                    f'<p class="desc" style="margin-top:.8rem">{p.Description}</p></div>', unsafe_allow_html=True)
        st.write("")
        pi = (df[INCOME] < income).mean() * 100
        ps = (df[SPEND] < spend).mean() * 100
        a, b, c = st.columns(3)
        a.markdown(theme.kpi("Annual income", f"{income:g}k$", f"higher than {pi:.0f}% of customers", "#67e8f9"), unsafe_allow_html=True)
        b.markdown(theme.kpi("Spending score", f"{spend}", f"higher than {ps:.0f}% of customers", "#c4b5fd"), unsafe_allow_html=True)
        c.markdown(theme.kpi("Segment size", f"{int(p.Customers)}", f"{p.Share:.1f}% of customer base", p.Color), unsafe_allow_html=True)
        st.write("")
        l, r = st.columns([6, 5])
        l.plotly_chart(charts.scatter(df, prof, point=(income, spend, p.Color), height=330, title="Where this customer sits"), use_container_width=True)
        r.plotly_chart(charts.distance_bars(prof, dist, cid), use_container_width=True)
        recs = "".join(f"<li>{x}</li>" for x in STRATEGY[p.Name])
        st.markdown(f'<div class="card" style="border-left:3px solid {p.Color}"><div class="kpi-label">Recommended actions</div>'
                    f'<ul class="recs">{recs}</ul></div>', unsafe_allow_html=True)
