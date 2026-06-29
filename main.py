"""
Login first, then a menu based on your role:
  - owner   = full access (manage products + reports)
  - cashier = can only view products and make sales
Logins:  owner / owner123      cashier / cashier123
"""

from pos import auth
from pos import inventory
from pos import sales
from pos import reports
from pos import filehandler


def show_menu(role):
    print("=================================")
    print(f"     MINI SHOP POS  ({role})")
    print("=================================")
    print("1. View products")
    print("2. Make a sale")
    print("3. Search product")
    if role == "owner":
        print("4. Add product")
        print("5. Edit product")
        print("6. Delete product")
        print("7. Restock product")
        print("8. Sales report")
    if role == "cashier":
        print("9. My sales today")
    print("   - - - - - - - - - - - - - -")
    print("p. Change my password")
    if role == "owner":
        print("a. Add a new staff account")
    print("o. Logout")
    print("x. Exit program")
    print("---------------------------------")


# which options each role may use
OWNER_OK = {"1", "2", "3", "4", "5", "6", "7", "8", "p", "a", "o", "x"}
CASHIER_OK = {"1", "2", "3", "9", "p", "o", "x"}


def session(products, users, username, role):
    """Run the menu for one logged-in user until logout/exit."""
    allowed = OWNER_OK if role == "owner" else CASHIER_OK

    while True:
        show_menu(role)
        choice = input("Choose: ").strip().lower()

        if choice not in allowed:
            print("⚠️  Not allowed or invalid choice.\n")
            continue

        if choice == "1":
            inventory.view_products(products)
        elif choice == "2":
            sales.make_sale(products, username)
        elif choice == "3":
            keyword = input("Search name: ")
            results = inventory.search_products(products, keyword)
            if results:
                for pid, info in results:
                    print(f"  {pid}: {info['name']} - ${info['price']:.2f} "
                          f"(stock {info['stock']})")
            else:
                print("No product matched.")
        elif choice == "4":
            inventory.add_product(products)
            filehandler.save_products(products)
        elif choice == "5":
            inventory.edit_product(products)
            filehandler.save_products(products)
        elif choice == "6":
            inventory.delete_product(products)
            filehandler.save_products(products)
        elif choice == "7":
            inventory.restock_product(products)
            filehandler.save_products(products)
        elif choice == "8":
            reports.show_report()
        elif choice == "9":
            reports.my_sales_today(username)
        elif choice == "p":
            auth.change_password(users, username)
        elif choice == "a":
            auth.signup(users)
        elif choice == "o":
            print("Logging out...\n")
            return "logout"
        elif choice == "x":
            print("Goodbye! 👋")
            return "exit"


def main():
    users = auth.load_users()
    products = filehandler.load_products()

    while True:                                  # login loop
        print("\n[ Type 'signup' to create an account, or just log in ]")
        first = input("Username (or 'signup'): ").strip()

        if first.lower() == "signup":
            new_user = auth.signup(users)
            if new_user is None:
                continue                          # signup failed, back to login
            username, role = new_user             # log in automatically!
            print(f"✅ You are now logged in as '{username}'.\n")
            action = session(products, users, username, role)
            if action == "exit":
                break
            continue

        # normal login: we already have the username
        password = input("Password: ").strip()
        user = users.get(first)
        if user is not None and user["password"] == password:
            print(f"✅ Welcome, {first}!  (role: {user['role']})\n")
            username, role = first, user["role"]
        else:
            print("❌ Wrong username or password.\n")
            again = input("Try again? (yes/no): ").strip().lower()
            if again != "yes":
                print("Goodbye! 👋")
                break
            continue

        action = session(products, users, username, role)
        if action == "exit":
            break
        # if "logout", the loop shows the login screen again


if __name__ == "__main__":
    main()
