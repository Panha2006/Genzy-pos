"""
sales.py  ->  checkout with DISCOUNT (intermediate)

====== REQUIREMENT: list (cart), tuple (each line), exception ======

OWNER: Person B
NEW in intermediate: discount %
"""

from pos import inventory
from pos import filehandler


def make_sale(products, cashier):
    """Run one full sale, now with a discount option."""
    cart = []                                    # list of TUPLES
    inventory.view_products(products)
    print("Type a product id to add it. Type 'done' to checkout.\n")

    while True:
        choice = input("Product id (or 'done'): ").strip()
        if choice.lower() == "done":
            break
        try:
            pid = int(choice)
        except ValueError:                       # ====== exception ======
            print("⚠️  Please type a number or 'done'.")
            continue

        product = inventory.find_product(products, pid)
        if product is None:
            print("⚠️  Product not found.")
            continue
        try:
            qty = int(input(f"How many '{product['name']}'? "))
        except ValueError:
            print("⚠️  Quantity must be a number.")
            continue
        if qty <= 0:
            print("⚠️  Quantity must be at least 1.")
            continue
        if product["stock"] < qty:
            print(f"⚠️  Not enough stock! Only {product['stock']} left.")
            continue

        cart.append((pid, product["name"], product["price"], qty))   # TUPLE
        print(f"  ➕ Added {qty} x {product['name']}")

    if not cart:
        print("Cart is empty. Sale cancelled.\n")
        return

    subtotal = calculate_total(cart)
    print(f"\nSubtotal: ${subtotal:.2f}")

    # ----- NEW: discount -----
    discount = 0.0
    discount_input = input("Discount % (0 for none): ").strip()
    if discount_input:
        try:
            discount = float(discount_input)
            if discount < 0 or discount > 100:
                print("⚠️  Discount must be 0-100. Using 0.")
                discount = 0.0
        except ValueError:
            print("⚠️  Discount not a number. Using 0.")
            discount = 0.0

    total = subtotal * (1 - discount / 100)
    print(f"TOTAL TO PAY: ${total:.2f}  (discount {discount:.0f}%)")

    try:
        paid = float(input("Amount paid: $"))
    except ValueError:
        print("⚠️  Payment cancelled (not a number).\n")
        return
    if paid < total:
        print("⚠️  Not enough money. Sale cancelled.\n")
        return

    change = paid - total
    for pid, name, price, qty in cart:
        inventory.reduce_stock(products, pid, qty)
        filehandler.append_sale(cashier, pid, name, qty, round(price * qty, 2))

    filehandler.save_products(products)
    receipt = filehandler.save_receipt(cart, subtotal, discount, total,
                                       paid, change, cashier)
    print(f"\n✅ Sale complete!  Change: ${change:.2f}")
    print(f"🧾 Receipt saved to: {receipt}\n")


def calculate_total(cart):
    """Add up every line in the cart."""
    total = 0.0
    for pid, name, price, qty in cart:           # unpack the TUPLE
        total += price * qty
    return total
