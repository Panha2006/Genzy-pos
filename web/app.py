

import os
import sys

# --- make the project root the working folder so 'data/...' and 'pos' work ---
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
sys.path.insert(0, ROOT)

from flask import Flask, jsonify, request, render_template, send_file, abort
import pandas as pd
import numpy as np

from pos import filehandler, inventory
import chart                       # our chart.py

app = Flask(__name__)


# ---------- the web page ----------
@app.route("/")
def home():
    return render_template("index.html")


# ---------- API: get all products ----------
@app.route("/api/products")
def api_products():
    products = filehandler.load_products()
    # turn the dictionary into a list for the web page
    items = []
    for pid, info in products.items():
        items.append({
            "id": pid,
            "name": info["name"],
            "price": info["price"],
            "stock": info["stock"],
            "image": info.get("image", ""),
        })
    return jsonify(items)


# ---------- API: make a sale ----------
@app.route("/api/sell", methods=["POST"])
def api_sell():
    data = request.get_json()
    cart = data.get("cart", [])          # list of {id, qty}
    cashier = data.get("cashier", "web")
    discount = float(data.get("discount", 0) or 0)
    paid = data.get("paid", None)

    products = filehandler.load_products()

    # check stock and build the lines
    lines = []
    subtotal = 0.0
    for item in cart:
        pid = int(item["id"])
        qty = int(item["qty"])
        product = products.get(pid)
        if product is None:
            return jsonify({"ok": False, "error": f"Product {pid} not found"})
        if product["stock"] < qty:
            return jsonify({"ok": False,
                            "error": f"Not enough stock for {product['name']}"})
        lines.append((pid, product["name"], product["price"], qty))
        subtotal += product["price"] * qty

    if not lines:
        return jsonify({"ok": False, "error": "Cart is empty"})

    total = subtotal * (1 - discount / 100)
    if paid is None:
        paid = total
    paid = float(paid)
    if paid < total:
        return jsonify({"ok": False, "error": "Not enough money paid"})

    change = paid - total

    # save everything
    for pid, name, price, qty in lines:
        inventory.reduce_stock(products, pid, qty)
        filehandler.append_sale(cashier, pid, name, qty, round(price * qty, 2))
    filehandler.save_products(products)

    # save a receipt FILE (same as the terminal does)
    receipt_path = filehandler.save_receipt(lines, subtotal, discount,
                                            total, paid, change, cashier)

    # build a list of items to show on the web page
    items = [{"name": name, "qty": qty, "line_total": round(price * qty, 2)}
             for (pid, name, price, qty) in lines]

    return jsonify({
        "ok": True,
        "subtotal": round(subtotal, 2),
        "discount": discount,
        "total": round(total, 2),
        "paid": round(paid, 2),
        "change": round(change, 2),
        "cashier": cashier,
        "items": items,
        "receipt_file": receipt_path,
    })


# ---------- API: report ----------
@app.route("/api/report")
def api_report():
    try:
        sales = pd.read_csv("data/sales.csv")
    except FileNotFoundError:
        return jsonify({"ok": True, "count": 0})

    if sales.empty:
        return jsonify({"ok": True, "count": 0})

    totals = sales["total"].to_numpy()
    best = (sales.groupby("product_name")["quantity"]
            .sum().sort_values(ascending=False))
    best_list = [{"name": n, "qty": int(q)} for n, q in best.items()]

    return jsonify({
        "ok": True,
        "count": int(len(totals)),
        "income": round(float(np.sum(totals)), 2),
        "avg": round(float(np.mean(totals)), 2),
        "best": best_list,
    })


@app.route("/api/clear_sales", methods=["POST"])
def api_clear_sales():
    """Erase all sales (keep only the header line). [Clear button]"""
    try:
        with open("data/sales.csv", "w", newline="") as f:
            f.write("date,cashier,product_id,product_name,quantity,total\n")
        return jsonify({"ok": True})
    except Exception as e:                       # ====== exception ======
        return jsonify({"ok": False, "error": str(e)})


@app.route("/api/receipts")
def api_receipts():
    """List all receipt files (newest first), with their text. [View receipts]"""
    folder = "receipts"
    receipts = []
    if os.path.exists(folder):
        files = [f for f in os.listdir(folder) if f.endswith(".txt")]
        files.sort(reverse=True)              # newest first
        for name in files:
            try:
                with open(os.path.join(folder, name), "r") as f:
                    receipts.append({"file": name, "text": f.read()})
            except Exception:
                pass
    return jsonify({"ok": True, "count": len(receipts), "receipts": receipts})


@app.route("/api/clear_receipts", methods=["POST"])
def api_clear_receipts():
    """Delete ALL receipt files in the receipts folder. [Clear receipts]"""
    folder = "receipts"
    deleted = 0
    try:
        if os.path.exists(folder):
            for name in os.listdir(folder):
                if name.endswith(".txt"):
                    os.remove(os.path.join(folder, name))
                    deleted += 1
        return jsonify({"ok": True, "deleted": deleted})
    except Exception as e:                       # ====== exception ======
        return jsonify({"ok": False, "error": str(e)})


# ---------- the chart image ----------
@app.route("/chart.png")
def chart_png():
    path = "web/static/chart.png"
    ok = chart.make_chart(path)
    if not ok:
        abort(404)
    return send_file(os.path.join(ROOT, path), mimetype="image/png")


if __name__ == "__main__":
    print("Open your browser at:  http://127.0.0.1:5000")
    app.run(debug=True, port=5000)
