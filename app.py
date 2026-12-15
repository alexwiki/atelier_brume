import json, os, uuid
from datetime import datetime
from urllib.parse import urlparse
from flask import Flask, render_template, session, redirect, url_for, request, abort, flash

from translations import TRANSLATIONS

app = Flask(__name__)
#app.secret_key = os.environ.get("SECRET_KEY", "change-me-in-production")
app.secret_key = os.environ.get("APPLICATION_KEY")
SHIPPING = 3.00
FREE_SHIPPING_FROM = 60.00
ORDERS_FILE = os.environ.get("ORDERS_FILE", os.path.join(os.path.dirname(__file__), "orders.json"))

LANGS = {"fr": "Français", "en": "English", "el": "Ελληνικά"}
DEFAULT_LANG = "fr"

# Texts (name, colour, description) are in translations.py under keys like "p.<slug>.name"
PRODUCTS = [
    {"slug": "carreaux", "price": 29.0, "image": "carreaux.jpg"},
    {"slug": "arc-en-ciel", "price": 32.0, "image": "arc.jpg"},
    {"slug": "gris-chine", "price": 27.0, "image": "gris.jpg"},
    {"slug": "creme", "price": 34.0, "image": "maille.jpg"},
    {"slug": "rayee", "price": 31.0, "image": "raye.jpg"},
]
BY_SLUG = {p["slug"]: p for p in PRODUCTS}


def get_lang():
    lang = session.get("lang")
    if lang not in LANGS:
        lang = request.accept_languages.best_match(list(LANGS)) or DEFAULT_LANG
    return lang


def t(key, **kwargs):
    lang = get_lang()
    text = TRANSLATIONS.get(lang, {}).get(key) or TRANSLATIONS[DEFAULT_LANG].get(key, key)
    return text.format(**kwargs) if kwargs else text


def format_eur(v):
    s = f"{v:,.2f}"
    if get_lang() == "en":
        return "€" + s
    return s.replace(",", " ").replace(".", ",") + " €"


@app.context_processor
def inject_globals():
    return {"t": t, "lang": get_lang(), "LANGS": LANGS,
            "cart_count": sum(session.get("cart", {}).values())}


app.add_template_filter(format_eur, "eur")


def cart_items():
    items, subtotal = [], 0.0
    for slug, qty in session.get("cart", {}).items():
        p = BY_SLUG.get(slug)
        if p:
            line = p["price"] * qty
            items.append({"product": p, "qty": qty, "line": line})
            subtotal += line
    shipping = 0.0 if not items or subtotal >= FREE_SHIPPING_FROM else SHIPPING
    return items, subtotal, shipping, subtotal + shipping


@app.route("/lang/<code>")
def set_lang(code):
    if code in LANGS:
        session["lang"] = code
    ref = request.referrer
    if ref and urlparse(ref).netloc == request.host:
        return redirect(ref)
    return redirect(url_for("index"))


@app.route("/")
def index():
    return render_template("index.html", products=PRODUCTS[:3])


@app.route("/collection")
def catalog():
    return render_template("catalog.html", products=PRODUCTS)


@app.route("/produit/<slug>")
def product(slug):
    p = BY_SLUG.get(slug) or abort(404)
    return render_template("product.html", p=p)


@app.post("/panier/ajouter/<slug>")
def add_to_cart(slug):
    if slug not in BY_SLUG:
        abort(404)
    try:
        qty = max(1, min(int(request.form.get("qty", 1)), 20))
    except ValueError:
        qty = 1
    cart = session.get("cart", {})
    cart[slug] = min(cart.get(slug, 0) + qty, 20)
    session["cart"] = cart
    flash("flash.added")
    return redirect(url_for("cart"))


@app.post("/panier/modifier/<slug>")
def update_cart(slug):
    cart = session.get("cart", {})
    try:
        qty = int(request.form.get("qty", 0))
    except ValueError:
        qty = 0
    if qty <= 0:
        cart.pop(slug, None)
    elif slug in BY_SLUG:
        cart[slug] = min(qty, 20)
    session["cart"] = cart
    return redirect(url_for("cart"))


@app.route("/panier")
def cart():
    items, subtotal, shipping, total = cart_items()
    return render_template("cart.html", items=items, subtotal=subtotal, shipping=shipping,
                           total=total, free_from=FREE_SHIPPING_FROM)


@app.route("/commande", methods=["GET", "POST"])
def checkout():
    items, subtotal, shipping, total = cart_items()
    if not items:
        return redirect(url_for("cart"))
    if request.method == "POST":
        f = {k: request.form.get(k, "").strip() for k in ("name", "email", "address", "city", "payment")}
        if not all(f.values()) or "@" not in f["email"] or f["payment"] not in ("card", "cod"):
            flash("flash.invalid")
            return render_template("checkout.html", items=items, subtotal=subtotal,
                                   shipping=shipping, total=total, f=f)
        order = {"id": uuid.uuid4().hex[:8].upper(), "date": datetime.now().isoformat(timespec="seconds"),
                 "customer": f, "total": total, "lang": get_lang(),
                 "items": [{"slug": i["product"]["slug"], "qty": i["qty"]} for i in items]}
        orders = []
        if os.path.exists(ORDERS_FILE):
            with open(ORDERS_FILE, encoding="utf-8") as fh:
                orders = json.load(fh)
        orders.append(order)
        with open(ORDERS_FILE, "w", encoding="utf-8") as fh:
            json.dump(orders, fh, ensure_ascii=False, indent=2)
        session["cart"] = {}
        session["last_order"] = order["id"]
        return redirect(url_for("confirmation"))
    return render_template("checkout.html", items=items, subtotal=subtotal,
                           shipping=shipping, total=total, f={})


@app.route("/confirmation")
def confirmation():
    oid = session.get("last_order") or abort(404)
    return render_template("confirmation.html", oid=oid)


@app.route("/livraison")
def shipping_info():
    return render_template("shipping.html", shipping=SHIPPING, free_from=FREE_SHIPPING_FROM)


if __name__ == "__main__":
    app.run(debug=True)
