"""
chart.py  ->  makes a CHART (bar graph) of best-selling products.   [BONUS +3]

====== REQUIREMENT: chart (matplotlib) + pandas ======
You can run this file by itself:   python chart.py
It reads data/sales.csv and saves a picture called chart.png
"""

import matplotlib
matplotlib.use("Agg")          # draw to a file, not a window (needed for Flask)
import matplotlib.pyplot as plt
import pandas as pd

SALES_FILE = "data/sales.csv"


def make_chart(save_path="chart.png"):
    """Read sales and save a bar chart of best-selling products."""
    try:
        sales = pd.read_csv(SALES_FILE)          # ====== pandas ======
    except FileNotFoundError:
        print("⚠️  No sales file found.")
        return False

    if sales.empty:
        print("⚠️  No sales yet, cannot make a chart.")
        return False

    # add up quantity sold per product
    best = (sales.groupby("product_name")["quantity"]
            .sum().sort_values(ascending=False))

    # draw the bar chart
    plt.figure(figsize=(8, 5))
    plt.bar(best.index, best.values, color="#185FA5")
    plt.title("Best-Selling Products")
    plt.xlabel("Product")
    plt.ylabel("Quantity sold")
    plt.xticks(rotation=30, ha="right")
    plt.tight_layout()
    plt.savefig(save_path)
    plt.close()

    print(f"✅ Chart saved as {save_path}")
    return True


if __name__ == "__main__":
    make_chart()
