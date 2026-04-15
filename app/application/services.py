"""
ÉTAPE 3 — Service métier / Use case

Objectif :
écrire la logique applicative qui orchestre la création d'une commande.

Indices :
- le service reçoit un repository en paramètre
- il crée une Order
- il demande au repository de la sauvegarder
- il retourne la commande créée

Exemple de forme :

    class ExampleService:
        def __init__(self, repo):
            self.repo = repo

TODO :
1. Importer Order
2. Créer OrderService
3. Recevoir le repository au constructeur
4. Créer une méthode create_order(...)
5. Utiliser self.repo.save(...)

Question à se poser :
pourquoi le service ne doit-il pas ouvrir de connexion MySQL lui-même ?
"""

from app.domain.order import Order

class OrderService:
    def __init__(self, repo):
        self.repo = repo

    def create_order(self, user_id, product_id, quantity):
        order = Order(user_id, product_id, quantity)
        self.repo.save(order)
        return order
