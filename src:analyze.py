from __future__ import annotations
import pandas as pd

REQUIRED_COLS = {"date","channel","campaign","spend","clicks","conversions","revenue"}

def load_csv(path: str) -> pd.DataFrame:
    df = pd.read_csv(path)
    missing = REQUIRED_COLS - set(df.columns)
    if missing:
        raise ValueError(f"Missing columns: {sorted(missing)}")
    for c in ["spend","clicks","conversions","revenue"]:
        df[c] = pd.to_numeric(df[c], errors="raise")
    return df

def add_metrics(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    df["cvr"] = df["conversions"] / df["clicks"].replace({0: pd.NA})
    df["cpa"] = df["spend"] / df["conversions"].replace({0: pd.NA})
    df["roas"] = df["revenue"] / df["spend"].replace({0: pd.NA})
    return df

def channel_summary(df: pd.DataFrame) -> pd.DataFrame:
    m = add_metrics(df)
    g = m.groupby("channel", dropna=False).agg(
        spend=("spend","sum"),
        clicks=("clicks","sum"),
        conversions=("conversions","sum"),
        revenue=("revenue","sum"),
    )
    g["cvr"] = g["conversions"] / g["clicks"].replace({0: pd.NA})
    g["cpa"] = g["spend"] / g["conversions"].replace({0: pd.NA})
    g["roas"] = g["revenue"] / g["spend"].replace({0: pd.NA})
    return g.sort_values("roas", ascending=False)

def top_campaigns(df: pd.DataFrame, n: int = 5) -> pd.DataFrame:
    m = add_metrics(df)
    g = m.groupby(["channel","campaign"], dropna=False).agg(
        spend=("spend","sum"),
        conversions=("conversions","sum"),
        revenue=("revenue","sum"),
        clicks=("clicks","sum"),
    )
    g["roas"] = g["revenue"] / g["spend"].replace({0: pd.NA})
    return g.sort_values("roas", ascending=False).head(n)

def to_markdown_report(df: pd.DataFrame) -> str:
    ch = channel_summary(df).round(4)
    top = top_campaigns(df, n=5).round(4)
    return (
        "# Campaign Performance Report\n\n"
        "## Channel Summary\n\n"
        f"{ch.to_markdown()}\n\n"
        "## Top Campaigns by ROAS\n\n"
        f"{top.to_markdown()}\n"
    )

def main():
    import argparse
    p = argparse.ArgumentParser()
    p.add_argument("--csv", required=True, help="Path to campaign CSV")
    p.add_argument("--out", default="REPORT.md", help="Output markdown report file")
    args = p.parse_args()

    df = load_csv(args.csv)
    report = to_markdown_report(df)
    with open(args.out, "w", encoding="utf-8") as f:
        f.write(report)
    print(f"Wrote {args.out}")

if __name__ == "__main__":
    main()