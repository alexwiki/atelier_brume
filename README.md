<<<<<<< HEAD
# Atelier Brume — e-shop Flask

## Εκκίνηση
```
python -m venv venv
venv\Scripts\activate        # Windows  (Linux/macOS: source venv/bin/activate)
pip install -r requirements.txt
python app.py
```
Άνοιξε http://127.0.0.1:5000

## Τι περιλαμβάνει
Αρχική, κατάλογος, σελίδα προϊόντος, καλάθι (session), checkout, επιβεβαίωση. Οι παραγγελίες αποθηκεύονται στο orders.json.
Προϊόντα/τιμές: λίστα PRODUCTS στο app.py. Εικόνες: static/img.

## Πριν το ανεβάσεις στ' αλήθεια
- Η πληρωμή με κάρτα είναι προσομοίωση. Για πραγματικές πληρωμές ενσωμάτωσε Stripe ή άλλον πάροχο.
- Όρισε SECRET_KEY (environment variable).
- Αντικατάστησε τις φωτογραφίες με δικές σου (οι Unsplash+ θέλουν συνδρομή).
- Εκδοση αποδείξεων/myDATA, νομικές σελίδες, GDPR: με τον λογιστή σου.
- Παραγωγή: gunicorn/waitress αντί για debug server.
=======
# atelier_brume
Une petite application web écrite en trois langages pour présenter des écharpes
>>>>>>> 7dd7fce11bad5c45f534ebe22060c5b9774dd2f6
