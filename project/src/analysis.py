import sys
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

BASE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(BASE / "src"))
from load_data import load_rows

def count_rows(rows): return len(rows)
def revenue(rows): return sum(r["price"] * r["quantity"] for r in rows)
def by_category(rows):
    d = {}
    for r in rows:
        k = r["category"]
        d[k] = d.get(k, 0.0) + r["price"] * r["quantity"]
    return d
def by_month(rows):
    d = {m: 0.0 for m in range(1, 13)}
    for r in rows:
        d[r["month"]] += r["price"] * r["quantity"]
    return d
def by_city(rows, city):
    return sum(r["price"] * r["quantity"] for r in rows if r["city"] == city)
def avg_check(rows):
    return revenue(rows) / sum(r["quantity"] for r in rows)

def main():
    rows = load_rows(BASE / "data" / "source.csv")
    n = count_rows(rows)
    tot = revenue(rows)
    cats = by_category(rows)
    best_cat = max(cats, key=cats.get)
    months = by_month(rows)
    best_m = max(months, key=months.get)
    msk = by_city(rows, "Москва")
    rst = by_city(rows, "Ростов-на-Дону")
    avg = avg_check(rows)

    revs = np.array([r["price"] * r["quantity"] for r in rows])
    above = revs[revs > revs.mean()]
    table = np.array([[r["price"], r["quantity"]] for r in rows])
    print("NumPy:", revs.shape, round(float(revs.mean()), 2), round(float(revs.max()), 2), len(above))
    print("Table:", table.shape)
    print(table[:3, :2])

    fig, ax = plt.subplots(figsize=(8, 4))
    ax.plot(list(range(1, 13)), [months[m] for m in range(1, 13)], marker="o")
    ax.set_title("Выручка по месяцам"); ax.set_xlabel("Месяц"); ax.set_ylabel("Выручка, руб."); ax.grid(True)
    fig.tight_layout(); fig.savefig(BASE / "charts" / "01_line.png", dpi=150); plt.close(fig)

    ks = sorted(cats, key=cats.get, reverse=True)
    fig, ax = plt.subplots(figsize=(8, 4))
    ax.bar(ks, [cats[k] for k in ks])
    ax.set_ylim(bottom=0); ax.set_title("Выручка по категориям"); ax.set_xlabel("Категория"); ax.set_ylabel("Выручка, руб.")
    fig.tight_layout(); fig.savefig(BASE / "charts" / "02_bar.png", dpi=150); plt.close(fig)

    prices = np.array([r["price"] for r in rows])
    fig, ax = plt.subplots(figsize=(8, 4))
    ax.hist(prices, bins=12)
    ax.set_title("Распределение цен"); ax.set_xlabel("Цена, руб."); ax.set_ylabel("Число заказов")
    fig.tight_layout(); fig.savefig(BASE / "charts" / "03_hist.png", dpi=150); plt.close(fig)

    qty = np.array([r["quantity"] for r in rows])
    fig, ax = plt.subplots(figsize=(8, 4))
    ax.scatter(prices, qty, s=40, alpha=0.7)
    ax.set_title("Цена и количество"); ax.set_xlabel("Цена, руб."); ax.set_ylabel("Количество, шт.")
    fig.tight_layout(); fig.savefig(BASE / "charts" / "04_scatter.png", dpi=150); plt.close(fig)

    out = BASE / "results" / "answers.txt"
    out.parent.mkdir(exist_ok=True)
    lines = [
        "Строк в файле: " + str(n),
        "Общая выручка: " + str(round(tot, 2)) + " руб.",
        "Самая доходная категория: " + best_cat,
        "Максимальный месяц: " + str(best_m) + " (" + str(round(months[best_m], 2)) + " руб.)",
        "Москва: " + str(round(msk, 2)) + " руб.; Ростов-на-Дону: " + str(round(rst, 2)) + " руб.",
        "Средний чек: " + str(round(avg, 2)) + " руб.",
        "NumPy выше среднего: " + str(len(above)) + " значений",
    ]
    text = "\n".join(lines) + "\n"
    out.write_text(text, encoding="utf-8")
    print(text)

if __name__ == "__main__":
    main()
