"""Segment profiling. Names/descriptions/insights are derived from actual cluster statistics."""
import pandas as pd
from .data import INCOME, SPEND, load_model

PALETTE = {0: "#3b82f6", 1: "#a855f7", 2: "#22d3ee", 3: "#f472b6", 4: "#fbbf24"}

ARCHETYPES = {
    ("High", "High"): ("Premium Spenders", "Strong earners who also spend heavily - the most valuable and most engaged customers."),
    ("High", "Low"): ("Affluent Savers", "High earners who spend cautiously - significant purchasing power that is largely untapped."),
    ("Low", "High"): ("Enthusiastic Spenders", "Lower-income customers with a high spending score - frequent, value- and trend-driven buyers."),
    ("Low", "Low"): ("Budget Conscious", "Lower income and low spending - price-sensitive customers with limited engagement."),
    ("Mid", "Mid"): ("Mainstream Core", "Middle-of-the-road income and spending - the stable, largest base of everyday customers."),
}
STRATEGY = {
    "Premium Spenders": ["Launch VIP / early-access loyalty tiers", "Cross-sell premium and exclusive product lines", "Offer personalised concierge-style service"],
    "Affluent Savers": ["Run targeted premium-product campaigns to raise engagement", "Emphasise quality, exclusivity and long-term value", "Test personalised offers to convert income into spend"],
    "Enthusiastic Spenders": ["Reward frequency with points and flash sales", "Promote trending, affordable ranges and bundles", "Use social / referral campaigns - they are highly engaged"],
    "Budget Conscious": ["Use discount coupons and seasonal promotions", "Promote entry-level and value-pack products", "Low-cost reactivation campaigns (email / SMS)"],
    "Mainstream Core": ["Maintain steady engagement with loyalty programmes", "Upsell gradually with bundles and personalised recommendations", "Monitor for drift towards higher or lower spending"],
}


def _level(v, mean, std):
    return "High" if v > mean + 0.5 * std else "Low" if v < mean - 0.5 * std else "Mid"


def build_profiles(df: pd.DataFrame) -> pd.DataFrame:
    """One row per cluster: size, share, averages, centroid, archetype name & description."""
    m, s = df[INCOME].mean(), df[INCOME].std()
    sm, ss = df[SPEND].mean(), df[SPEND].std()
    g = df.groupby("Cluster").agg(Customers=("Cluster", "size"), AvgIncome=(INCOME, "mean"), AvgSpend=(SPEND, "mean"),
                                  MinIncome=(INCOME, "min"), MaxIncome=(INCOME, "max"),
                                  MinSpend=(SPEND, "min"), MaxSpend=(SPEND, "max"))
    g["Share"] = g.Customers / g.Customers.sum() * 100
    cents = load_model().cluster_centers_
    rows = []
    for cid, r in g.iterrows():
        il, sl = _level(r.AvgIncome, m, s), _level(r.AvgSpend, sm, ss)
        name, desc = ARCHETYPES.get((il, sl), ARCHETYPES[("Mid", "Mid")])
        rows.append(dict(Cluster=cid, Label=f"Cluster {cid + 1}", Name=name, IncomeLevel=il, SpendLevel=sl,
                         Description=f"{desc} Average income {r.AvgIncome:.1f}k$, average spending score {r.AvgSpend:.1f}.",
                         CentroidIncome=cents[cid][0], CentroidSpend=cents[cid][1], Color=PALETTE[cid], **r.to_dict()))
    return pd.DataFrame(rows).set_index("Cluster")


def global_insights(p: pd.DataFrame, df: pd.DataFrame) -> dict:
    """Facts used on the Overview and Insights pages - all computed from the data."""
    return dict(
        top_spend=p.AvgSpend.idxmax(), top_income=p.AvgIncome.idxmax(),
        low_spend=p.AvgSpend.idxmin(), largest=p.Customers.idxmax(), smallest=p.Customers.idxmin(),
        # high income but below-average spending -> untapped premium potential
        untapped=(p[p.AvgIncome > df[INCOME].mean()].AvgSpend.idxmin()
                  if (p.AvgIncome > df[INCOME].mean()).any() else p.AvgIncome.idxmax()),
        # lowest income, highest spend -> highly engaged value segment
        value_engaged=(p[p.AvgIncome < df[INCOME].mean()].AvgSpend.idxmax()
                       if (p.AvgIncome < df[INCOME].mean()).any() else p.AvgSpend.idxmax()),
    )
