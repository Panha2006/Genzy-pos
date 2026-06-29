# 🛒 Mini Shop POS — INTERMEDIATE Version

This is the bigger version of the project, with extra features:
**login (owner / cashier), edit & delete products, discounts, and detailed reports.**

> Your original beginner project is a separate folder (`shop_pos`).
> This one is `shop_pos_pro`, so you keep both. 👍

---

## ✅ STEP 1 — Install libraries (only once)

```
pip install numpy pandas
```

(You already did this for the beginner version, so you can skip it.)

## ✅ STEP 2 — Open the folder in VS Code

File → Open Folder → choose `shop_pos_pro`.

## ✅ STEP 3 — Run it

Open the terminal **inside the `shop_pos_pro` folder** and type:

```
python main.py
```

## ✅ STEP 4 — Log in

It will ask for a username and password. Use one of these:

| Role | Username | Password | Can do |
|------|----------|----------|--------|
| Owner   | `owner`   | `owner123`   | everything (manage products + reports) |
| Cashier | `cashier` | `cashier123` | only view products + make sales |

---

## 🆕 What is NEW (compared to beginner)

| Feature | Where | Why it's good |
|---------|-------|---------------|
| Login (owner vs cashier) | `pos/auth.py` | real shops control who can do what |
| Sign up new account | `pos/auth.py` | owner can create staff accounts |
| Change my password | `pos/auth.py` | simple, safe (instead of email reset) |
| My sales today (cashier) | `pos/reports.py` | cashier sees their own total today |
| Edit product | `pos/inventory.py` | change name or price |
| Delete product | `pos/inventory.py` | remove a product safely (asks to confirm) |
| Restock product | `pos/inventory.py` | add stock without changing id/name/price |
| Discount at checkout | `pos/sales.py` | apply a % discount on a sale |
| Detailed reports | `pos/reports.py` | std deviation, revenue per product, sales per day |

## 🔑 New menu letters
- At the **login screen**, type `signup` to create a new account.
- `p` = change my password (any user)
- `s` = sign up a new staff account (owner only)
- `t` = my sales today (cashier only)

---

## 📁 Files

```
shop_pos_pro/
├── main.py            ← login + menu (run this)
├── pos/
│   ├── __init__.py
│   ├── auth.py        ← login            (NEW)
│   ├── inventory.py   ← products + edit/delete/restock
│   ├── sales.py       ← checkout + discount
│   ├── filehandler.py ← read/write files
│   └── reports.py     ← numpy + pandas reports
├── data/
│   ├── products.csv
│   ├── sales.csv
│   └── users.csv      ← logins live here (NEW)
└── receipts/
```

---

## 🎯 Every requirement is still covered

| Requirement | File |
|-------------|------|
| list | sales.py (cart), inventory.py (search) |
| dictionary | products, users |
| tuple | cart lines, login result (username, role) |
| file (CSV) | filehandler.py, auth.py |
| exception | every file (try / except) |
| numpy | reports.py |
| pandas | reports.py |
| module / package | the `pos/` package |

> 💡 Search the word **REQUIREMENT** in any file to find the exact lines.

---

## ⚠️ Most common error & fix

`module 'numpy' has no attribute 'read_csv'`
→ In `reports.py`, the top must be EXACTLY:
```python
import pandas as pd
import numpy as np
```
`read_csv` belongs to **pandas (pd)**, not numpy.

---

**Tip for your demo:** logging in as **owner** vs **cashier** is a great thing to show
the teacher — it proves your system has real roles, like a true shop. 🌟
