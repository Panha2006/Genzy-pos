# 🌟 BONUS — Chart, Flask API & Web Page

This is the bonus part (the 10 extra points). It shows your shop in the **browser**,
using the **same data** as your terminal program.

---

## 📊 PART 1 — The chart (easiest, +3)

The chart turns your sales into a bar graph picture.

**Run it on its own:**
```
python chart.py
```
This reads `data/sales.csv` and saves a picture called `chart.png`.

> ⚠️ You need at least one sale first (run the main program and sell something),
> otherwise there is no data to chart.

---

## 🐍🖥️ PART 2 + 3 — Flask API + Web page (+7)

### STEP 1 — install Flask (only once)
```
pip install flask
```

### STEP 2 — run the web server
From inside the `shop_pos_pro` folder, type:
```
python web/app.py
```
You will see:
```
Open your browser at:  http://127.0.0.1:5000
```

### STEP 3 — open the browser
Open Chrome and go to:  **http://127.0.0.1:5000**

You will see the shop:
- Click a product → it goes in the **cart**
- Change the quantity, add a discount if you want
- Type the amount paid → click **Checkout**
- The stock goes down, the sale is saved, and the **report + chart** update!

### STEP 4 — stop the server
Go back to the terminal and press **Ctrl + C**.

---

## 🔌 What the Flask API does (the "doors")

| Address | What it does |
|---------|--------------|
| `/`              | shows the web page |
| `/api/products`  | gives the product list (JSON) |
| `/api/sell`      | makes a sale (reduces stock, saves it) |
| `/api/report`    | gives the sales statistics |
| `/chart.png`     | makes and shows the chart image |

---

## 🧠 How it all connects (remember this for the demo!)

```
Web page (browser)  -->  Flask API (Python)  -->  your data (CSV)
        (click)              (the engine)            (products/sales)
```

The web page sends a request → Flask runs your Python → reads/writes the CSV
→ sends the answer back → the web page shows it. Same data as the terminal,
just a nicer face. 😊

---

## ⚠️ Common problems

| Problem | Fix |
|---------|-----|
| `No module named flask` | run `pip install flask` |
| `No module named pos` | run from the `shop_pos_pro` folder: `python web/app.py` |
| chart says "no sales" | make at least one sale first |
| page won't open | make sure the terminal still shows "Running on http://127.0.0.1:5000" |

---

**For your demo:** open the web page, click products, checkout, and show the
chart updating. This is the part that looks like a real shop app. 🌟
