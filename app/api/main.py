
# ÉTAPE 6 — API FastAPI

# Objectif :
# exposer la création d'une commande via HTTP.

# Indices :
# - créer une app FastAPI
# - instancier le repository MySQL
# - instancier le service métier
# - créer une route POST /orders

# Exemple de forme : 

from fastapi import FastAPI
app = FastAPI() 

#     @app.get("/")
#     def root():
#         return {"message": "ok"}

# TODO :
# 1. Importer FastAPI
# 2. Importer OrderService
# 3. Importer MySQLOrderRepository
# 4. Créer l'application
# 5. Créer le service
# 6. Créer la route POST /orders
# 7. Lire les données du body
# 8. Retourner une réponse JSON simple

# Conseil :
# gardez l'API très fine.
# L'API ne doit pas contenir la logique métier profonde.


from app.application.services import OrderService
from app.infrastructure.mysql_repository import MySQLOrderRepository

app = FastAPI()

repo = MySQLOrderRepository()
service = OrderService(repo)

@app.post("/orders")
async def create_order(order):
    print(order)
    return service.create_order(order)
