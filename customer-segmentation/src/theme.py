"""Custom CSS + small HTML component helpers."""
import streamlit as st

CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');
html, body, [class*="css"], .stApp { font-family: 'Inter', system-ui, sans-serif; }
.stApp { background: radial-gradient(900px 500px at 85% -10%, rgba(99,102,241,.18), transparent 60%),
                     radial-gradient(700px 400px at -5% 10%, rgba(34,211,238,.10), transparent 60%), #07080d; }
#MainMenu, footer, header[data-testid="stHeader"] { visibility: hidden; height: 0; }
.block-container { padding-top: 2rem; padding-bottom: 3rem; max-width: 1280px; }
section[data-testid="stSidebar"] { background: rgba(14,16,23,.85); border-right: 1px solid rgba(255,255,255,.06); backdrop-filter: blur(14px); }
.brand { display:flex; align-items:center; gap:.7rem; padding:.4rem .2rem 1.2rem; }
.brand-logo { width:38px; height:38px; border-radius:11px; background:linear-gradient(135deg,#3b82f6,#a855f7 60%,#22d3ee);
              box-shadow:0 0 24px rgba(99,102,241,.55); }
.brand-name { font-weight:700; font-size:1.02rem; letter-spacing:-.01em; line-height:1.1; }
.brand-sub { font-size:.72rem; color:#8b90a0; }
section[data-testid="stSidebar"] div[role="radiogroup"] { gap:.25rem; }
section[data-testid="stSidebar"] div[role="radiogroup"] label { padding:.62rem .85rem; border-radius:10px; border:1px solid transparent; transition:all .2s; width:100%; cursor:pointer; }
section[data-testid="stSidebar"] div[role="radiogroup"] label:hover { background:rgba(255,255,255,.05); }
section[data-testid="stSidebar"] div[role="radiogroup"] label:has(input:checked) { background:linear-gradient(90deg,rgba(99,102,241,.22),rgba(34,211,238,.06)); border-color:rgba(99,102,241,.4); }
section[data-testid="stSidebar"] div[role="radiogroup"] label > div:first-child { display:none; }
.page-title { font-size:2rem; font-weight:800; letter-spacing:-.03em; margin:0;
              background:linear-gradient(90deg,#fff,#a5b4fc 55%,#67e8f9); -webkit-background-clip:text; -webkit-text-fill-color:transparent; }
.page-sub { color:#8b90a0; margin:.25rem 0 1.6rem; font-size:.95rem; }
.card { background:linear-gradient(160deg,rgba(255,255,255,.06),rgba(255,255,255,.02)); border:1px solid rgba(255,255,255,.08);
        border-radius:18px; padding:1.15rem 1.3rem; backdrop-filter:blur(12px); transition:transform .25s, border-color .25s, box-shadow .25s; height:100%; }
.card:hover { transform:translateY(-3px); border-color:rgba(129,140,248,.45); box-shadow:0 12px 40px -12px rgba(99,102,241,.45); }
.kpi-label { color:#8b90a0; font-size:.74rem; text-transform:uppercase; letter-spacing:.09em; font-weight:600; }
.kpi-value { font-size:2rem; font-weight:800; letter-spacing:-.03em; margin:.25rem 0 .1rem; }
.kpi-note { color:#6b7080; font-size:.8rem; }
.pill { display:inline-block; padding:.18rem .65rem; border-radius:999px; font-size:.72rem; font-weight:600; border:1px solid; }
.seg-head { display:flex; justify-content:space-between; align-items:center; margin-bottom:.7rem; }
.seg-name { font-size:1.15rem; font-weight:700; letter-spacing:-.01em; }
.stat-row { display:grid; grid-template-columns:repeat(3,1fr); gap:.6rem; margin:.8rem 0; }
.stat { background:rgba(255,255,255,.04); border-radius:12px; padding:.6rem .7rem; }
.stat b { display:block; font-size:1.15rem; letter-spacing:-.02em; }
.stat span { font-size:.68rem; color:#8b90a0; text-transform:uppercase; letter-spacing:.07em; }
.bar { height:6px; border-radius:6px; background:rgba(255,255,255,.07); overflow:hidden; margin-top:.4rem; }
.bar > div { height:100%; border-radius:6px; }
.desc { color:#aab0c0; font-size:.88rem; line-height:1.55; }
.section-title { font-size:1.05rem; font-weight:700; margin:1.6rem 0 .7rem; letter-spacing:-.01em; }
.result { border-radius:22px; padding:1.8rem; text-align:center; border:1px solid; }
.result .big { font-size:2.6rem; font-weight:800; letter-spacing:-.03em; }
ul.recs { margin:.4rem 0 0 1.1rem; padding:0; color:#c3c8d6; font-size:.9rem; line-height:1.8; }
div[data-testid="stPlotlyChart"] { background:rgba(255,255,255,.025); border:1px solid rgba(255,255,255,.07); border-radius:18px; padding:.4rem; }
.stButton > button, .stFormSubmitButton > button { background:linear-gradient(90deg,#3b82f6,#8b5cf6); color:#fff; border:0; border-radius:12px;
        padding:.65rem 1.4rem; font-weight:600; transition:all .25s; box-shadow:0 8px 24px -8px rgba(99,102,241,.7); }
.stButton > button:hover, .stFormSubmitButton > button:hover { transform:translateY(-2px); box-shadow:0 12px 32px -6px rgba(139,92,246,.8); color:#fff; }
div[data-testid="stDataFrame"] { border-radius:14px; overflow:hidden; border:1px solid rgba(255,255,255,.07); }
@media (max-width:768px){ .page-title{font-size:1.5rem} .kpi-value{font-size:1.6rem} .stat-row{grid-template-columns:1fr 1fr 1fr} }
</style>
"""


def inject():
    st.markdown(CSS, unsafe_allow_html=True)


def header(title, sub):
    st.markdown(f'<h1 class="page-title">{title}</h1><p class="page-sub">{sub}</p>', unsafe_allow_html=True)


def kpi(label, value, note="", color="#e6e8ef"):
    return (f'<div class="card"><div class="kpi-label">{label}</div>'
            f'<div class="kpi-value" style="color:{color}">{value}</div><div class="kpi-note">{note}</div></div>')


def pill(text, color):
    return f'<span class="pill" style="color:{color};border-color:{color}55;background:{color}18">{text}</span>'


def section(text):
    st.markdown(f'<div class="section-title">{text}</div>', unsafe_allow_html=True)


def segment_card(p, total_note=True):
    c = p.Color
    return (f'<div class="card" style="border-top:2px solid {c}"><div class="seg-head">'
            f'<div><div class="kpi-label">{p.Label}</div><div class="seg-name">{p.Name}</div></div>{pill(f"{p.Share:.1f}% of customers", c)}</div>'
            f'<div class="stat-row"><div class="stat"><b>{int(p.Customers)}</b><span>Customers</span></div>'
            f'<div class="stat"><b>{p.AvgIncome:.1f}k$</b><span>Avg income</span></div>'
            f'<div class="stat"><b>{p.AvgSpend:.1f}</b><span>Avg spend</span></div></div>'
            f'<div class="bar"><div style="width:{p.Share:.1f}%;background:{c};box-shadow:0 0 12px {c}"></div></div>'
            f'<p class="desc" style="margin-top:.9rem">{p.Description}</p></div>')
