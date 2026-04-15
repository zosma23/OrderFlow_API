import mysql.connector


def get_connection():
    """
    Fichier de configuration autorisé.

    Adaptez ici les paramètres selon votre environnement Laragon.
    Exemple local fréquent :
    - host = localhost
    - user = root
    - password = "" ou "root" selon config
    - database = orderflow_tp
    """
    
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="",
        database="orderflow_tp"
    )
