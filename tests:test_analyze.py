import pandas as pd
from src.analyze import add_metrics, channel_summary, top_campaigns

def test_add_metrics():
    df = pd.DataFrame({
        "date":["2026-01-01"],
        "channel":["email"],
        "campaign":["x"],
        "spend":[100],
        "clicks":[200],
        "conversions":[20],
        "revenue":[400],
    })
    m = add_metrics(df)
    assert abs(m.loc[0,"cvr"] - 0.10) < 1e-9
    assert abs(m.loc[0,"cpa"] - 5.0) < 1e-9
    assert abs(m.loc[0,"roas"] - 4.0) < 1e-9

def test_channel_summary_orders_roas():
    df = pd.DataFrame({
        "date":["d","d"],
        "channel":["a","b"],
        "campaign":["x","y"],
        "spend":[100,100],
        "clicks":[100,100],
        "conversions":[10,10],
        "revenue":[500,200],
    })
    s = channel_summary(df)
    assert s.index[0] == "a"

def test_top_campaigns_limit():
    df = pd.DataFrame({
        "date":["d"]*6,
        "channel":["c"]*6,
        "campaign":[f"cmp{i}" for i in range(6)],
        "spend":[100]*6,
        "clicks":[100]*6,
        "conversions":[10]*6,
        "revenue":[i*100 for i in range(6)],
    })
    top = top_campaigns(df, n=3)
    assert len(top) == 3