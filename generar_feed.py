# Arma data/meta-feed.csv (catálogo de Meta) desde data/products.json.
# Correr después de cada sincronización con el proveedor:  python generar_feed.py
import csv, json

BASE = "https://primeramano.github.io/?p="
products = json.load(open("data/products.json", encoding="utf-8"))

rows = []
for p in products:
    img = p.get("imgHi") or p.get("img")
    if not img or not p.get("price"):
        continue  # Meta rechaza productos sin foto o sin precio
    extra = [i for i in (p.get("images") or []) if i != img][:10]
    rows.append({
        "id": p["id"],
        "title": p["title"][:200],
        "description": (p.get("description") or p["title"])[:9999],
        # Los sin stock quedan en el catálogo marcados, así Meta deja de mostrarlos sin borrarlos.
        "availability": "out of stock" if p.get("stock") is False else "in stock",
        "condition": "new",
        "price": f"{int(p['price'])} ARS",
        "link": BASE + str(p["id"]),
        "image_link": img,
        "additional_image_link": ",".join(extra),
        "brand": "Primera Mano",
        "product_type": p.get("category") or "",
    })

with open("data/meta-feed.csv", "w", encoding="utf-8", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0]))
    w.writeheader()
    w.writerows(rows)

assert len({r["id"] for r in rows}) == len(rows), "IDs repetidos en el feed"
print(len(rows), "productos,", sum(r["availability"] == "in stock" for r in rows), "en stock")
