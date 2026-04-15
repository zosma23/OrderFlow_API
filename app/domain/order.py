"""
ÉTAPE 1 — Domaine

Objectif :
créer l'entité métier Order.

À faire :
- définir la classe
- choisir les attributs utiles
- rester 100% métier

Indices :
- pas de SQL
- pas de FastAPI
- pas de dépendance technique
- une commande représente surtout des données

Exemple de forme attendu :

    class Product:
        def __init__(self, id, name):
            self.id = id
            self.name = name

TODO :
1. Créer la classe Order
2. Ajouter au minimum user_id, product_id, quantity
3. Bonus : réfléchir à un id ou à une date de création
"""

class Order:
    def __init__(self, user_id, product_id, quantity):
        self.user_id = user_id
        self.product_id = product_id
        self.quantity = quantity
