import csv

def load_rows(path):
    rows = []
    with open(path, "r", encoding="utf-8", newline="") as f:
        for r in csv.DictReader(f):
            rows.append({
                "order_id": r["order_id"],
                "date": r["date"],
                "month": int(r["date"].split("-")[1]),
                "city": r["city"],
                "category": r["category"],
                "price": float(r["price"]),
                "quantity": int(r["quantity"]),
                "rating": float(r["rating"]),
            })
    return rows
