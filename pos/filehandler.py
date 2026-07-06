"""
filehandler.py  ->  read/write files (CSV + receipts)

====== REQUIREMENT: file, exception, dictionary ======

OWNER: Person C
"""

import csv
import os
from datetime import datetime

PRODUCTS_FILE = "data/products.csv"
SALES_FILE = "data/sales.csv"
RECEIPTS_FOLDER = "receipts"


def load_products():
    """Read products.csv into a DICTIONARY."""
    products = {}                               # ====== dictionary ======
    try:
        with open(PRODUCTS_FILE, "r") as f:     # ====== file ======
            reader = csv.DictReader(f)
    #    is for dictreader  #row = {"id": "1", "name": "Coca Cola", "price": "0.5", "stock": "15", "image": "coca.png"}
            for row in reader:
                pid = int(row["id"]) 
                products[pid] = {
                    "name": row["name"],
                    "price": float(row["price"]),
                    "stock": int(row["stock"]),
                    "image": row.get("image", ""),   # may be empty
                }
    except FileNotFoundError:                    # ====== exception ======
        print("⚠️  products.csv not found.")
    return products


#save product to csv
def save_products(products):
    """Write the products dictionary back to products.csv."""
    with open(PRODUCTS_FILE, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["id", "name", "price", "stock", "image"])
        for pid, info in products.items():
            writer.writerow([pid, info["name"], info["price"], info["stock"],
                             info.get("image", "")])


#save to sale.csv record sale like the tranction
def append_sale(cashier, product_id, product_name, quantity, total):
    """Add ONE sale line to sales.csv (now records the cashier)."""
    now = datetime.now().strftime("%Y-%m-%d %H:%M")
    with open(SALES_FILE, "a", newline="") as f:   # "a" = append
        writer = csv.writer(f)
        writer.writerow([now, cashier, product_id, product_name, quantity, total])
#append sale("cashier", 1, "Coca Cola", 2, 1.0)

def save_receipt(cart, subtotal, discount, total, paid, change, cashier):
    """Save a text receipt (now shows discount + who sold it)."""
    if not os.path.exists(RECEIPTS_FOLDER):
        os.makedirs(RECEIPTS_FOLDER)

    now = datetime.now().strftime("%Y-%m-%d_%H-%M-%S_%f")   # %f = microseconds (unique)
    filename = f"{RECEIPTS_FOLDER}/receipt_{now}.txt"

    with open(filename, "w") as f:
        f.write("======= SHOP RECEIPT =======\n") #f.write write into the file not screen terminal
        f.write(f"Date    : {datetime.now().strftime('%Y-%m-%d %H:%M')}\n")
        f.write(f"Cashier : {cashier}\n")
        f.write("----------------------------\n")
        for pid, name, price, qty in cart:           # each line is a TUPLE
            f.write(f"{name} x{qty}  =  ${price*qty:.2f}\n") 
        f.write("----------------------------\n")
        f.write(f"Subtotal : ${subtotal:.2f}\n")
        f.write(f"Discount : {discount:.0f}%\n")
        f.write(f"TOTAL    : ${total:.2f}\n")
        f.write(f"PAID     : ${paid:.2f}\n")
        f.write(f"CHANGE   : ${change:.2f}\n")
        f.write("============================\n")
    return filename