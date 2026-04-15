"""
ÉTAPE 5 — Repository MySQL

Objectif :
implémenter le port avec une vraie base MySQL.

Indices :
- importer le port
- importer get_connection
- la classe doit respecter la forme attendue du port
- faire un INSERT dans la table orders

Exemple de raisonnement :
- le domaine dit : "je veux sauvegarder"
- l'infrastructure traduit cela en SQL

TODO :
1. Importer OrderRepositoryPort
2. Importer get_connection
3. Créer MySQLOrderRepository(OrderRepositoryPort)
4. Implémenter save(order)
5. Ouvrir une connexion
6. Exécuter l'INSERT
7. Faire commit
8. Fermer la connexion

Vérification :
- aucun changement à faire dans le domaine
- aucun changement à faire dans le service métier
"""

from app.domain.ports import OrderRepositoryPort
from app.infrastructure.database import get_connection

class MySQLOrderRepository(OrderRepositoryPort):
    def save(self, order):
        connection = get_connection()
        cursor = connection.cursor()
        cursor.execute("INSERT INTO orders (user_id, product_id, quantity) VALUES (%s, %s, %s)", (order.user_id, order.product_id, order.quantity))
        connection.commit()
        connection.close()
