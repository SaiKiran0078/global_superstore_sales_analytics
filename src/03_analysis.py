"""Step 3 - Exploratory & business analysis.

Produces CSV tables (reports/tables), PNG figures (reports/figures) and
reports/tables/key_metrics.json that feeds the README and insight report.

Sections: KPIs | time trends & seasonality | product | geography | customer (RFM, cohorts, Pareto)
          | discount & profitability | shipping | statistical tests | forecast.
"""
import json
import warnings
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.ticker as mtick
import seaborn as sns
from scipy import stats
from sklearn.linear_model import LinearRegression

from config import PROCESSED_DIR, TABLES_DIR, FIGURES_DIR, PALETTE as C, DISCOUNT_LABELS, PRIORITY_ORDER, SHIP_MODE_ORDER

warnings.filterwarnings("ignore")
plt.rcParams.update({
    "figure.dpi": 130, "savefig.dpi": 160, "font.family": "DejaVu Sans", "axes.spines.top": False,
    "axes.spines.right": False, "axes.titleweight": "bold", "axes.titlesize": 12, "axes.labelsize": 9.5,
    "axes.edgecolor": "#C9D1D9", "axes.grid": True, "grid.color": "#E6EAF0", "grid.linewidth": 0.7,
    "axes.axisbelow": True, "figure.facecolor": "white", "legend.frameon": False,
})
USD = mtick.FuncFormatter(lambda v, _: f"${v/1000:,.0f}K" if abs(v) >= 1000 else f"${v:,.0f}")
PCT = mtick.PercentFormatter(1.0, decimals=0)
M: dict = {}   # key metrics


def save(fig, name):
    fig.tight_layout()
    fig.savefig(FIGURES_DIR / f"{name}.png", bbox_inches="tight")
    plt.close(fig)


def tbl(df, name, index=False):
    df.to_csv(TABLES_DIR / f"{name}.csv", index=index)


def load():
    fact = pd.read_csv(PROCESSED_DIR / "fact_sales.csv", parse_dates=["order_date", "ship_date"])
    cust = pd.read_csv(PROCESSED_DIR / "dim_customer.csv", parse_dates=["first_order_date", "last_order_date"])
    prod = pd.read_csv(PROCESSED_DIR / "dim_product.csv")
    geo = pd.read_csv(PROCESSED_DIR / "dim_geography.csv")
    df = (fact.merge(cust[["customer_id", "customer_name", "segment", "rfm_segment", "first_order_date"]], on="customer_id")
              .merge(prod[["product_key", "product_name", "category", "sub_category", "abc_class"]], on="product_key")
              .merge(geo, on="geography_key"))
    df["year"] = df["order_date"].dt.year
    df["month"] = df["order_date"].dt.month
    df["ym"] = df["order_date"].dt.to_period("M").dt.to_timestamp()
    return df


def agg(df, by):
    g = df.groupby(by).agg(orders=("order_id", "nunique"), customers=("customer_id", "nunique"),
                           quantity=("quantity", "sum"), sales=("sales", "sum"), profit=("profit", "sum"),
                           avg_discount=("discount", "mean"), shipping_cost=("shipping_cost", "sum"),
                           loss_lines=("is_loss_making", "sum"), lines=("row_id", "count")).reset_index()
    g["margin"] = g["profit"] / g["sales"]
    g["loss_rate"] = g["loss_lines"] / g["lines"]
    g["aov"] = g["sales"] / g["orders"]
    return g


# ----------------------------------------------------------------------------- 1. KPIs
def kpis(df):
    o = df.groupby("order_id")["sales"].sum()
    M["kpi"] = {
        "total_sales": df.sales.sum(), "total_profit": df.profit.sum(), "profit_margin": df.profit.sum() / df.sales.sum(),
        "orders": df.order_id.nunique(), "customers": df.customer_id.nunique(), "units": int(df.quantity.sum()),
        "countries": df.country.nunique(), "products": df.product_key.nunique(),
        "aov": o.mean(), "median_order_value": o.median(), "avg_discount": df.discount.mean(),
        "shipping_cost": df.shipping_cost.sum(), "shipping_pct_sales": df.shipping_cost.sum() / df.sales.sum(),
        "loss_lines_pct": df.is_loss_making.mean(), "loss_amount": df.loc[df.profit < 0, "profit"].sum(),
        "avg_ship_days": df.ship_days.mean(), "repeat_customer_rate": (df.groupby("customer_id").order_id.nunique() > 1).mean(),
    }
    fig, ax = plt.subplots(figsize=(8, 3.6))
    ax.hist(o, bins=np.geomspace(max(o.min(), 1), o.max(), 30), color=C["teal"], edgecolor="white")
    ax.set_xscale("log"); ax.axvline(o.mean(), color=C["coral"], ls="--", label=f"Mean ${o.mean():,.0f}")
    ax.axvline(o.median(), color=C["navy"], ls="--", label=f"Median ${o.median():,.0f}")
    ax.set(title="Order value distribution (log scale)", xlabel="Order value ($)", ylabel="Orders"); ax.legend()
    save(fig, "01_order_value_distribution")


# ----------------------------------------------------------------------------- 2. Time
def time_analysis(df):
    yr = agg(df, "year"); yr["sales_yoy"] = yr.sales.pct_change(); yr["profit_yoy"] = yr.profit.pct_change()
    tbl(yr, "yearly_performance")
    M["yearly"] = yr[["year", "sales", "profit", "margin", "sales_yoy", "orders"]].round(4).to_dict("records")
    M["cagr_sales"] = (yr.sales.iloc[-1] / yr.sales.iloc[0]) ** (1 / (len(yr) - 1)) - 1

    mo = agg(df, "ym").set_index("ym").asfreq("MS", fill_value=0)
    mo["sales_ma3"] = mo.sales.rolling(3).mean()
    mo["mom"] = mo.sales.pct_change()
    # z-score anomaly flag
    mo["z"] = (mo.sales - mo.sales.mean()) / mo.sales.std()
    tbl(mo.reset_index(), "monthly_performance")
    M["best_month"] = {"month": str(mo.sales.idxmax().date()), "sales": mo.sales.max()}
    M["worst_month"] = {"month": str(mo.sales.idxmin().date()), "sales": mo.sales.min()}
    M["anomaly_months"] = [str(i.date()) for i in mo.index[mo.z.abs() > 2]]

    fig, ax = plt.subplots(figsize=(10, 4.2))
    ax.bar(mo.index, mo.sales, width=22, color=C["blue"], alpha=.35, label="Monthly sales")
    ax.plot(mo.index, mo.sales_ma3, color=C["navy"], lw=2.2, label="3-month moving avg")
    ax.plot(mo.index, mo.profit, color=C["amber"], lw=1.8, marker="o", ms=3, label="Monthly profit")
    ax.yaxis.set_major_formatter(USD); ax.set_title("Monthly sales & profit trend, 2011-2014"); ax.legend(ncol=3, loc="upper left")
    save(fig, "02_monthly_trend")

    fig, axs = plt.subplots(1, 3, figsize=(11, 3.6))
    for ax, col, colr, t in zip(axs, ["sales", "profit"], [C["navy"], C["teal"]], ["Sales", "Profit"]):
        ax.bar(yr.year.astype(str), yr[col], color=colr); ax.yaxis.set_major_formatter(USD); ax.set_title(f"{t} by year")
        for i, v in enumerate(yr[col]): ax.text(i, v, f"${v/1000:,.0f}K", ha="center", va="bottom", fontsize=8)
    axs[2].plot(yr.year.astype(str), yr.margin, marker="o", color=C["coral"]); axs[2].yaxis.set_major_formatter(PCT)
    axs[2].set_title("Profit margin by year")
    save(fig, "03_yearly_performance")

    heat = df.pivot_table(index="year", columns="month", values="sales", aggfunc="sum")
    fig, ax = plt.subplots(figsize=(10, 3.2))
    sns.heatmap(heat, cmap="YlGnBu", annot=True, fmt=".0f", cbar_kws={"label": "Sales ($)"}, ax=ax, linewidths=.5)
    ax.set_title("Sales heatmap - year x month"); ax.set_xlabel("Month"); ax.set_ylabel("")
    save(fig, "04_sales_heatmap_year_month")

    seas = df.groupby("month").sales.sum() / df.groupby("month").sales.sum().mean()
    wd = df.assign(wd=df.order_date.dt.day_name()).groupby("wd").sales.sum().reindex(
        ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"])
    tbl(seas.rename("seasonality_index").reset_index(), "seasonality_index_by_month")
    M["peak_months"] = [int(m) for m in seas.sort_values(ascending=False).index[:3]]
    M["q4_share"] = float(df[df.month >= 10].sales.sum() / df.sales.sum())
    fig, axs = plt.subplots(1, 2, figsize=(11, 3.6))
    axs[0].bar(seas.index, seas.values, color=[C["coral"] if v > 1.15 else C["blue"] for v in seas.values])
    axs[0].axhline(1, color=C["slate"], ls="--"); axs[0].set(title="Seasonality index by month (1.0 = average)", xticks=range(1, 13))
    axs[1].bar([d[:3] for d in wd.index], wd.values, color=C["teal"]); axs[1].yaxis.set_major_formatter(USD)
    axs[1].set_title("Sales by order weekday")
    save(fig, "05_seasonality")


# ----------------------------------------------------------------------------- 3. Product
def product_analysis(df):
    cat = agg(df, "category"); tbl(cat, "category_performance")
    sub = agg(df, ["category", "sub_category"]).sort_values("profit"); tbl(sub.sort_values("profit", ascending=False), "subcategory_performance")
    M["category"] = cat[["category", "sales", "profit", "margin"]].round(4).to_dict("records")
    M["top_subcat_profit"] = sub.sort_values("profit", ascending=False).head(3)[["sub_category", "profit"]].round(0).to_dict("records")
    M["loss_subcats"] = sub[sub.profit < 0][["sub_category", "profit", "margin"]].round(3).to_dict("records")

    fig, ax = plt.subplots(figsize=(8, 5.6))
    ax.barh(sub.sub_category, sub.profit, color=[C["coral"] if p < 0 else C["teal"] for p in sub.profit])
    ax.xaxis.set_major_formatter(USD); ax.set_title("Profit by sub-category"); ax.axvline(0, color=C["navy"], lw=.8)
    save(fig, "06_subcategory_profit")

    fig, ax = plt.subplots(figsize=(8, 5.4))
    sc = ax.scatter(sub.sales, sub.margin, s=sub.orders * 6, c=[C["coral"] if m < 0 else C["blue"] for m in sub.margin], alpha=.75, edgecolor="white")
    for _, r in sub.iterrows(): ax.annotate(r.sub_category, (r.sales, r.margin), fontsize=7.5, xytext=(4, 4), textcoords="offset points")
    ax.axhline(0, color=C["navy"], lw=.8); ax.xaxis.set_major_formatter(USD); ax.yaxis.set_major_formatter(PCT)
    ax.set(title="Sub-category: sales vs margin (bubble = orders)", xlabel="Sales", ylabel="Profit margin")
    save(fig, "07_subcategory_sales_vs_margin")

    pr = agg(df, ["product_key", "product_name", "category"]).sort_values("sales", ascending=False)
    tbl(pr.head(25), "top25_products_by_sales"); tbl(pr.sort_values("profit").head(25), "bottom25_products_by_profit")
    fig, axs = plt.subplots(1, 2, figsize=(13, 4.8))
    t = pr.head(10).iloc[::-1]; axs[0].barh(t.product_name.str[:34], t.sales, color=C["navy"]); axs[0].xaxis.set_major_formatter(USD); axs[0].set_title("Top 10 products by sales")
    b = pr.sort_values("profit").head(10).iloc[::-1]; axs[1].barh(b.product_name.str[:34], b.profit, color=C["coral"]); axs[1].xaxis.set_major_formatter(USD); axs[1].set_title("10 biggest loss-making products")
    save(fig, "08_top_bottom_products")

    # ABC / Pareto
    p = pr.copy(); p["cum"] = p.sales.cumsum() / p.sales.sum(); p["rank"] = np.arange(1, len(p) + 1)
    abc = df.groupby("abc_class").agg(products=("product_key", "nunique"), sales=("sales", "sum"), profit=("profit", "sum")).reset_index()
    abc["sales_share"] = abc.sales / abc.sales.sum(); abc["margin"] = abc.profit / abc.sales; tbl(abc, "abc_classification")
    M["abc"] = abc.round(4).to_dict("records")
    M["top20pct_products_sales_share"] = float(p.sales.head(int(len(p) * .2)).sum() / p.sales.sum())
    fig, ax = plt.subplots(figsize=(8.5, 4))
    ax.bar(p["rank"], p.sales, color=C["blue"], width=1); ax.yaxis.set_major_formatter(USD)
    ax2 = ax.twinx(); ax2.plot(p["rank"], p.cum, color=C["coral"], lw=2); ax2.yaxis.set_major_formatter(PCT); ax2.grid(False)
    ax2.axhline(.8, color=C["slate"], ls="--", lw=.8); ax2.axhline(.95, color=C["slate"], ls=":", lw=.8)
    ax.set(title="Product Pareto (ABC) - cumulative share of sales", xlabel="Products ranked by sales")
    save(fig, "09_product_pareto_abc")


# ----------------------------------------------------------------------------- 4. Geography
def geo_analysis(df):
    mk = agg(df, "market"); tbl(mk, "market_performance")
    rg = agg(df, ["market", "region"]); tbl(rg, "region_performance")
    co = agg(df, ["market", "country"]).sort_values("sales", ascending=False); tbl(co, "country_performance")
    M["market"] = mk[["market", "sales", "profit", "margin"]].round(4).to_dict("records")
    M["top_countries_sales"] = co.head(5)[["country", "sales", "profit"]].round(0).to_dict("records")
    M["loss_countries"] = co[co.profit < 0].sort_values("profit").head(5)[["country", "profit"]].round(0).to_dict("records")
    M["n_loss_countries"] = int((co.profit < 0).sum())

    fig, axs = plt.subplots(1, 2, figsize=(11, 4))
    m = mk.sort_values("sales")
    axs[0].barh(m.market, m.sales, color=C["navy"]); axs[0].xaxis.set_major_formatter(USD); axs[0].set_title("Sales by market")
    axs[1].barh(m.market, m.margin, color=[C["coral"] if v < m.margin.mean() else C["teal"] for v in m.margin]); axs[1].xaxis.set_major_formatter(PCT); axs[1].set_title("Profit margin by market")
    save(fig, "10_market_performance")

    fig, axs = plt.subplots(1, 2, figsize=(12, 5))
    t = co.sort_values("profit", ascending=False).head(10).iloc[::-1]; axs[0].barh(t.country, t.profit, color=C["teal"]); axs[0].set_title("Top 10 countries by profit")
    b = co.sort_values("profit").head(10).iloc[::-1]; axs[1].barh(b.country, b.profit, color=C["coral"]); axs[1].set_title("Bottom 10 countries by profit")
    for a in axs: a.xaxis.set_major_formatter(USD)
    save(fig, "11_country_profit_top_bottom")


# ----------------------------------------------------------------------------- 5. Customers
def customer_analysis(df):
    seg = agg(df, "segment"); tbl(seg, "segment_performance")
    M["segment"] = seg[["segment", "sales", "profit", "margin", "customers", "aov"]].round(4).to_dict("records")
    fig, axs = plt.subplots(1, 3, figsize=(12, 3.5))
    for ax, col, t, f in zip(axs, ["sales", "margin", "aov"], ["Sales", "Profit margin", "Avg order value"], [USD, PCT, USD]):
        ax.bar(seg.segment, seg[col], color=[C["navy"], C["teal"], C["amber"]]); ax.yaxis.set_major_formatter(f); ax.set_title(t)
    save(fig, "12_segment_performance")

    cust = pd.read_csv(PROCESSED_DIR / "dim_customer.csv", parse_dates=["first_order_date", "last_order_date"])
    rfm = (cust.groupby("rfm_segment").agg(customers=("customer_id", "count"), sales=("total_sales", "sum"), profit=("total_profit", "sum"),
                                           avg_recency=("recency_days", "mean")).reset_index().sort_values("sales", ascending=False))
    rfm["customer_share"] = rfm.customers / rfm.customers.sum(); rfm["sales_share"] = rfm.sales / rfm.sales.sum(); tbl(rfm, "rfm_segments")
    M["rfm"] = rfm[["rfm_segment", "customers", "sales", "sales_share"]].round(4).to_dict("records")
    fig, axs = plt.subplots(1, 2, figsize=(12, 4.2))
    r = rfm.sort_values("customers")
    axs[0].barh(r.rfm_segment, r.customers, color=C["blue"]); axs[0].set_title("Customers per RFM segment")
    axs[1].barh(r.rfm_segment, r.sales, color=C["teal"]); axs[1].xaxis.set_major_formatter(USD); axs[1].set_title("Sales per RFM segment")
    save(fig, "13_rfm_segments")

    # customer Pareto
    cs = cust.sort_values("total_sales", ascending=False).reset_index(drop=True)
    cs["cum"] = cs.total_sales.cumsum() / cs.total_sales.sum(); cs["pct_cust"] = (cs.index + 1) / len(cs)
    M["top20pct_customers_sales_share"] = float(cs.loc[cs.pct_cust <= .2, "total_sales"].sum() / cs.total_sales.sum())
    M["top10_customers"] = cs.head(10)[["customer_name", "segment", "total_sales", "total_profit"]].round(0).to_dict("records")
    tbl(cs.head(25)[["customer_id", "customer_name", "segment", "total_orders", "total_sales", "total_profit", "rfm_segment"]], "top25_customers")
    fig, ax = plt.subplots(figsize=(7, 4)); ax.plot(cs.pct_cust, cs.cum, color=C["navy"], lw=2); ax.plot([0, 1], [0, 1], color=C["slate"], ls="--")
    ax.axvline(.2, color=C["coral"], ls=":"); ax.xaxis.set_major_formatter(PCT); ax.yaxis.set_major_formatter(PCT)
    ax.set(title="Customer concentration (Lorenz / Pareto)", xlabel="Share of customers", ylabel="Share of sales")
    save(fig, "14_customer_pareto")

    # cohorts: first-order year vs order year
    d = df.copy(); d["cohort"] = d.first_order_date.dt.year
    coh = d.groupby(["cohort", "year"]).customer_id.nunique().unstack(fill_value=0)
    ret = coh.div(np.diag(coh.values), axis=0).where(lambda x: x.index.values[:, None] <= x.columns.values[None, :])
    tbl(coh.reset_index(), "cohort_active_customers"); tbl(ret.round(4).reset_index(), "cohort_retention")
    M["repeat_rate_by_cohort_year_after"] = {int(k): float(ret.loc[k, k + 1]) for k in ret.index if (k + 1) in ret.columns}
    fig, ax = plt.subplots(figsize=(6.5, 3.6)); sns.heatmap(ret, annot=True, fmt=".1%", cmap="Blues", ax=ax, cbar=False, linewidths=.5)
    ax.set(title="Cohort retention (share of cohort active in year)", xlabel="Order year", ylabel="First-order cohort")
    save(fig, "15_cohort_retention")

    new_ret = df.assign(is_new=df.order_date.dt.year == df.first_order_date.dt.year).groupby(["year", "is_new"]).customer_id.nunique().unstack()
    new_ret.columns = ["Returning", "New"]; tbl(new_ret.reset_index(), "new_vs_returning_customers")


# ----------------------------------------------------------------------------- 6. Discount & profitability
def discount_analysis(df):
    db = agg(df, "discount_band"); db["o"] = db.discount_band.map({m: i for i, m in enumerate(DISCOUNT_LABELS)}); db = db.sort_values("o").drop(columns="o")
    tbl(db, "discount_band_performance")
    M["discount_bands"] = db[["discount_band", "lines", "sales", "profit", "margin", "loss_rate"]].round(4).to_dict("records")
    rho, p = stats.spearmanr(df.discount, df.profit / df.sales)
    M["spearman_discount_margin"] = {"rho": rho, "p": p}
    fig, axs = plt.subplots(1, 3, figsize=(13, 3.8))
    axs[0].bar(db.discount_band, db.margin, color=[C["teal"] if m > 0 else C["coral"] for m in db.margin]); axs[0].yaxis.set_major_formatter(PCT); axs[0].set_title("Profit margin by discount band")
    axs[1].bar(db.discount_band, db.loss_rate, color=C["amber"]); axs[1].yaxis.set_major_formatter(PCT); axs[1].set_title("Loss-making lines by discount band")
    axs[2].bar(db.discount_band, db.sales, color=C["navy"]); axs[2].yaxis.set_major_formatter(USD); axs[2].set_title("Sales by discount band")
    for a in axs: a.tick_params(axis="x", rotation=20)
    save(fig, "16_discount_bands")

    fig, ax = plt.subplots(figsize=(7.5, 4.6))
    ax.scatter(df.discount, df.profit, s=14, alpha=.45, color=C["blue"]); ax.axhline(0, color=C["navy"], lw=.8)
    ax.xaxis.set_major_formatter(PCT); ax.yaxis.set_major_formatter(USD)
    ax.set(title=f"Discount vs profit per line (Spearman rho on margin = {rho:.2f})", xlabel="Discount", ylabel="Profit")
    save(fig, "17_discount_vs_profit")

    # discount x category heatmap of margin
    hm = df.pivot_table(index="category", columns="discount_band", values="profit", aggfunc="sum").reindex(columns=DISCOUNT_LABELS)
    sl = df.pivot_table(index="category", columns="discount_band", values="sales", aggfunc="sum").reindex(columns=DISCOUNT_LABELS)
    mh = hm / sl; tbl(mh.round(4).reset_index(), "margin_category_x_discount")
    fig, ax = plt.subplots(figsize=(7.5, 3)); sns.heatmap(mh, annot=True, fmt=".0%", cmap="RdYlGn", center=0, ax=ax, cbar=False)
    ax.set(title="Profit margin: category x discount band", xlabel="", ylabel=""); save(fig, "18_margin_category_discount")

    # loss-making deep dive
    loss = df[df.profit < 0]
    M["loss"] = {"lines": int(len(loss)), "pct_lines": len(loss) / len(df), "amount": loss.profit.sum(),
                 "share_with_discount_over_30pct": float((loss.discount > .3).mean()),
                 "profit_lost_vs_total_profit": float(-loss.profit.sum() / df.profit.sum())}
    ls = loss.groupby("sub_category").profit.sum().sort_values().head(8); tbl(ls.reset_index(), "loss_by_subcategory")
    fig, ax = plt.subplots(figsize=(7, 3.8)); ax.barh(ls.index[::-1], ls.values[::-1], color=C["coral"]); ax.xaxis.set_major_formatter(USD)
    ax.set_title("Where profit is lost: loss-making lines by sub-category"); save(fig, "19_loss_by_subcategory")

    # what-if: cap discounts at 30%
    cap = df.copy(); over = cap.discount > .30
    uplift = float((-cap.loc[over & (cap.profit < 0), "profit"]).sum())
    yd = df.groupby("year").agg(avg_discount=("discount", "mean"), share_lines_over_30=("discount", lambda x: (x > .3).mean()),
                                loss_rate=("is_loss_making", "mean")).reset_index(); tbl(yd, "discount_by_year")
    M["discount_by_year"] = yd.round(4).to_dict("records")
    M["whatif_cap30"] = {"sales_share_over30": float(cap.loc[over, "sales"].sum() / cap.sales.sum()),"lines_over_30pct": int(over.sum()), "loss_on_those_lines": uplift,
                         "profit_on_over30": float(cap.loc[over, "profit"].sum())}


# ----------------------------------------------------------------------------- 7. Shipping
def shipping_analysis(df):
    sm = agg(df, "ship_mode"); sm["avg_days"] = sm.ship_mode.map(df.groupby("ship_mode").ship_days.mean())
    sm["ship_pct_sales"] = sm.shipping_cost / sm.sales
    sm["o"] = sm.ship_mode.map({m: i for i, m in enumerate(SHIP_MODE_ORDER)}); sm = sm.sort_values("o").drop(columns="o"); tbl(sm, "ship_mode_performance")
    pr = agg(df, "order_priority"); pr["avg_days"] = pr.order_priority.map(df.groupby("order_priority").ship_days.mean())
    pr["ship_pct_sales"] = pr.shipping_cost / pr.sales
    pr["o"] = pr.order_priority.map({m: i for i, m in enumerate(PRIORITY_ORDER)}); pr = pr.sort_values("o").drop(columns="o"); tbl(pr, "order_priority_performance")
    M["ship_mode"] = sm[["ship_mode", "orders", "avg_days", "ship_pct_sales", "margin"]].round(4).to_dict("records")
    M["priority"] = pr[["order_priority", "orders", "avg_days", "ship_pct_sales"]].round(4).to_dict("records")
    fig, axs = plt.subplots(1, 3, figsize=(13, 3.6))
    axs[0].bar(sm.ship_mode, sm.avg_days, color=C["navy"]); axs[0].set_title("Avg ship days by mode")
    axs[1].bar(sm.ship_mode, sm.ship_pct_sales, color=C["amber"]); axs[1].yaxis.set_major_formatter(PCT); axs[1].set_title("Shipping cost as % of sales")
    axs[2].bar(sm.ship_mode, sm.orders, color=C["teal"]); axs[2].set_title("Order lines by ship mode")
    for a in axs: a.tick_params(axis="x", rotation=15)
    save(fig, "20_shipping_modes")
    fig, ax = plt.subplots(figsize=(6.5, 3.6)); ax.bar(pr.order_priority, pr.avg_days, color=C["blue"]); ax.set(title="Avg ship days by order priority")
    save(fig, "21_priority_ship_days")
    M["shipping_vs_sales_corr"] = float(df[["shipping_cost", "sales"]].corr(method="spearman").iloc[0, 1])


# ----------------------------------------------------------------------------- 8. Stats & correlation
def stats_tests(df):
    segs = [g.profit.values / g.sales.values for _, g in df.groupby("segment")]
    h, p = stats.kruskal(*segs); M["kruskal_margin_by_segment"] = {"H": h, "p": p}
    sm = [g.profit.values / g.sales.values for _, g in df.groupby("ship_mode")]
    h2, p2 = stats.kruskal(*sm); M["kruskal_margin_by_shipmode"] = {"H": h2, "p": p2}
    no = df[df.discount == 0].profit; yes = df[df.discount > 0].profit
    u, p3 = stats.mannwhitneyu(no, yes); M["mannwhitney_profit_discount_vs_none"] = {"median_no_discount": float(no.median()), "median_discount": float(yes.median()), "p": p3}
    cols = ["sales", "quantity", "discount", "profit", "shipping_cost", "ship_days"]
    corr = df[cols].corr(method="spearman"); tbl(corr.round(3).reset_index(), "correlation_matrix")
    fig, ax = plt.subplots(figsize=(6.2, 5)); sns.heatmap(corr, annot=True, fmt=".2f", cmap="RdBu_r", center=0, ax=ax, cbar=False)
    ax.set_title("Spearman correlation matrix"); save(fig, "22_correlation_matrix")


# ----------------------------------------------------------------------------- 9. Forecast
def forecast(df):
    """Quarterly forecast. Monthly series are too noisy on a 1,000-line sample (backtest MAPE > 50%),
    so we forecast at quarter level: linear trend x seasonal index, benchmarked against seasonal-naive."""
    s = df.groupby(df.order_date.dt.to_period("Q").dt.to_timestamp()).sales.sum()
    v, t, qn = s.values, np.arange(len(s)), s.index.quarter.values

    def fit_predict(tr_idx, te_t, te_q):
        lr = LinearRegression().fit(t[tr_idx].reshape(-1, 1), v[tr_idx]); trend = lr.predict(t[tr_idx].reshape(-1, 1))
        idx = pd.Series(v[tr_idx] / trend).groupby(qn[tr_idx]).mean(); idx = idx / idx.mean()
        fitted = trend * np.array([idx[q] for q in qn[tr_idx]])
        return lr.predict(np.array(te_t).reshape(-1, 1)) * np.array([idx[q] for q in te_q]), (v[tr_idx] - fitted).std(ddof=2)

    mape = lambda a, p: float(np.mean(np.abs((a - p) / a)))
    tr, te = np.arange(12), np.arange(12, 16)
    pred, _ = fit_predict(tr, t[te], qn[te])
    bt = {"mape_trend_seasonal": mape(v[te], pred), "mape_seasonal_naive": mape(v[te], v[8:12]),
          "mape_flat_mean": mape(v[te], np.full(4, v[:12].mean()))}
    M["forecast_backtest_2014"] = bt
    full = np.arange(16); ft = np.arange(16, 20); fq = pd.date_range("2015-01-01", periods=4, freq="QS")
    fpred, sd = fit_predict(full, ft, fq.quarter.values)
    fc = pd.DataFrame({"quarter": fq.to_period("Q").astype(str), "forecast": fpred, "lower_80": fpred - 1.2816 * sd, "upper_80": fpred + 1.2816 * sd})
    tbl(fc.round(2), "sales_forecast_2015_quarterly")
    M["forecast_2015_total"] = float(fpred.sum()); M["actual_2014_total"] = float(v[12:].sum())
    fig, ax = plt.subplots(figsize=(9, 4.2))
    ax.plot(s.index, v, color=C["navy"], lw=2, marker="o", ms=4, label="Actual quarterly sales")
    ax.plot(s.index[te], pred, color=C["amber"], lw=1.8, ls="--", marker="s", ms=4, label=f"2014 backtest (MAPE {bt['mape_trend_seasonal']:.0%})")
    ax.plot(fq, fpred, color=C["coral"], lw=2.2, marker="o", ms=4, label="2015 forecast")
    ax.fill_between(fq, fc.lower_80, fc.upper_80, color=C["coral"], alpha=.18, label="80% interval")
    ax.yaxis.set_major_formatter(USD); ax.set_title("Quarterly sales forecast - linear trend x seasonal index"); ax.legend(ncol=2, loc="upper left")
    save(fig, "23_sales_forecast")


def main():
    df = load()
    for fn in (kpis, time_analysis, product_analysis, geo_analysis, customer_analysis, discount_analysis, shipping_analysis, stats_tests, forecast):
        fn(df); print("done:", fn.__name__)
    def conv(o):
        if isinstance(o, (np.integer,)): return int(o)
        if isinstance(o, (np.floating,)): return float(o)
        raise TypeError(type(o))
    (TABLES_DIR / "key_metrics.json").write_text(json.dumps(M, indent=2, default=conv))
    print(json.dumps(M, indent=1, default=conv)[:200000])


if __name__ == "__main__":
    main()
