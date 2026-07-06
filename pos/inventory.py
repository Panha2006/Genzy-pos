"""
inventory.py  ->  manage products: view, add, EDIT, DELETE, search, restock

====== REQUIREMENT: dictionary, list, exception ======

OWNER: Person A
NEW in intermediate: edit_product(), delete_product()
"""
# inventory is like the products that can manage for everything in one stock


def view_products(products):
    """Print all products in a neat table."""
    if not products:
        print("No products yet.")
        return
    print("\n--- PRODUCT LIST ---")
    print(f"{'ID':<4}{'Name':<18}{'Price':<8}{'Stock':<6}")
    for pid, info in products.items():
        print(f"{pid:<4}{info['name']:<18}${info['price']:<7.2f}{info['stock']:<6}")
    print("--------------------\n")
#< wide space 

def find_product(products, pid):
    return products.get(pid) 

def search_products(products, keyword):
    """Return a LIST of products whose name contains the keyword."""
    keyword = keyword.lower()
    results = []                                 # ====== list ======
    for pid, info in products.items():
        if keyword in info["name"].lower():
            results.append((pid, info))
    return results



def add_product(products):
    """Add a brand NEW product."""
    try:
        pid = int(input("New product id: "))
        if pid in products:
            print("⚠️  That id already exists. Use Edit or Restock instead.")
            return
        name = input("Name: ")
        price = float(input("Price: "))
        stock = int(input("Stock quantity: "))
        products[pid] = {"name": name, "price": price, "stock": stock}
        print(f"✅ Added '{name}'.")
    except ValueError:                           # ====== exception ======
        print("⚠️  Invalid input. Id, price and stock must be numbers.")


def edit_product(products):
    """EDIT an existing product (name and/or price). [NEW]"""
    try:
        pid = int(input("Product id to edit: "))
    except ValueError:
        print("⚠️  Id must be a number.")
        return

    product = products.get(pid)
    if product is None:
        print("⚠️  Product not found.")
        return

    print(f"Editing '{product['name']}'. Press Enter to keep the old value.")
    new_name = input(f"New name [{product['name']}]: ").strip()
    new_price = input(f"New price [{product['price']}]: ").strip()

    if new_name:
        product["name"] = new_name 
    if new_price:
        try:
            product["price"] = float(new_price)
        except ValueError:
            print("⚠️  Price not changed (not a number).")

    print(f"✅ Updated: {product['name']} - ${product['price']:.2f}")


def delete_product(products):
    """DELETE a product. [NEW]"""
    try:
        pid = int(input("Product id to delete: "))
    except ValueError:
        print("⚠️  Id must be a number.")
        return

    if pid not in products:
        print("⚠️  Product not found.")
        return

    name = products[pid]["name"]
    confirm = input(f"Delete '{name}'? Type yes to confirm: ").strip().lower()
    if confirm == "yes":
        del products[pid]                        # remove from dictionary
        print(f"🗑️  Deleted '{name}'.")
    else:
        print("Cancelled.")


def restock_product(products):
    """Add more stock to an existing product (same id/name/price)."""
    try:
        pid = int(input("Product id to restock: "))
    except ValueError:
        print("⚠️  Id must be a number.")
        return

    product = products.get(pid)
    if product is None:
        print("⚠️  Product not found.")
        return

    try:
        amount = int(input(f"How many to add to '{product['name']}'? "))
    except ValueError:
        print("⚠️  Amount must be a number.")
        return

    if amount <= 0:
        print("⚠️  Amount must be at least 1.")
        return

    product["stock"] += amount
    print(f"✅ {product['name']} now has {product['stock']} in stock.")


def reduce_stock(products, pid, quantity):
    product = products.get(pid)
    if product is None or product["stock"] < quantity:
        return False
    product["stock"] -= quantity
    return True

