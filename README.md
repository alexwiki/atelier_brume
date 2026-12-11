Atelier Brume — boutique en ligne Flask
Démarrage

python -m venv venv
venv\Scripts\activate # Windows  (Linux/macOS : source venv/bin/activate)
pip install -r requirements.txt
python app.py

Ouvrez http://127.0.0.1:5000
Contenu

Page d'accueil, catalogue, fiche produit, panier (session), paiement, confirmation. Les commandes sont enregistrées dans le fichier orders.json. Produits/prix : liste PRODUCTS dans app.py. Images : static/img.
Avant de le mettre réellement en ligne

 Le paiement par carte bancaire est une simulation. Pour les paiements réels, intégrez Stripe ou un autre prestataire.
    Définissez SECRET_KEY (variable d’environnement).
    Remplacez les photos par les vôtres (les images Unsplash+ nécessitent un abonnement).
    Émission de reçus/myDATA, mentions légales, RGPD : consultez votre comptable.
    Production : gunicorn/waitress à la place du serveur de débogage. =======

atelier_brume

Une petite application web écrite en trois langages pour présenter des écharpes

