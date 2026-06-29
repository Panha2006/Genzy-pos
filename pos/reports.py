"""
reports.py  ->  statistics + MORE reports (intermediate)

====== REQUIREMENT: pandas, numpy, exception ======

OWNER: Person D (numpy)  +  Person E (pandas)

IMPORTANT:  pandas is 'pd',  numpy is 'np'.  Do NOT swap them!
"""

import pandas as pd      # pd = pandas  (read_csv lives here)
import numpy as np       # np = numpy   (math lives here)

SALES_FILE = "data/sales.csv"


def show_report():
    """Read sales.csv and show statistics + extra reports."""
    try:
        sales = pd.read_csv(SALES_FILE)          # ====== pandas ======
    except FileNotFoundError:                    # ====== exception ======
        print("⚠️  No sales file found yet.")
        return

    if sales.empty:
        print("No sales recorded yet. Make a sale first!\n")
        return

    print("\n============ SALES REPORT ============")

    # ----- numpy statistics -----
    totals = sales["total"].to_numpy()
    print("Number of sales :", len(totals))
    print(f"Total income    : ${np.sum(totals):.2f}")     # ====== numpy ======
    print(f"Average sale    : ${np.mean(totals):.2f}")
    print(f"Std deviation   : ${np.std(totals):.2f}")
    print(f"Biggest sale    : ${np.max(totals):.2f}")
    print(f"Smallest sale   : ${np.min(totals):.2f}")

    # ----- pandas: best sellers by quantity -----
    print("\n--- BEST SELLERS (by quantity) ---")
    best = (sales.groupby("product_name")["quantity"]
            .sum().sort_values(ascending=False))
    print(best.to_string())

    # ----- pandas: revenue per product -----
    print("\n--- REVENUE PER PRODUCT ---")
    revenue = (sales.groupby("product_name")["total"]
               .sum().sort_values(ascending=False))
    print(revenue.round(2).to_string())

    # ----- pandas: sales per day -----
    print("\n--- SALES PER DAY ---")
    sales["day"] = sales["date"].str[:10]         # take YYYY-MM-DD part
    per_day = sales.groupby("day")["total"].sum()
    print(per_day.round(2).to_string())

    print("======================================\n")


def my_sales_today(cashier):
    """Show only THIS cashier's sales for TODAY. [NEW]"""
    from datetime import datetime
    today = datetime.now().strftime("%Y-%m-%d")

    try:
        sales = pd.read_csv(SALES_FILE)          # ====== pandas ======
    except FileNotFoundError:                    # ====== exception ======
        print("⚠️  No sales file found yet.")
        return

    if sales.empty:
        print("No sales recorded yet.\n")
        return

    # keep only rows for THIS cashier AND today
    sales["day"] = sales["date"].str[:10]
    mine = sales[(sales["cashier"] == cashier) & (sales["day"] == today)]

    print(f"\n--- MY SALES TODAY (cashier: {cashier}) ---")
    if mine.empty:
        print("You have no sales today yet.")
    else:
        totals = mine["total"].to_numpy()
        print(f"Number of sales : {len(totals)}")
        print(f"My total today  : ${np.sum(totals):.2f}")   # ====== numpy ======
    print("------------------------------------------\n")
