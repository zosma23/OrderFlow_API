"""
ÉTAPE 7 — Test d'intégration avec TestContainers

Objectif :
tester le repository avec une vraie base MySQL dans Docker.

Important :
ici on ne veut PAS de fake.
On veut vérifier le comportement technique réel.

Pistes :
- utiliser MySqlContainer de testcontainers.mysql
- démarrer un conteneur temporaire
- créer la table orders dans la DB du conteneur
- injecter la bonne configuration de connexion
- appeler save(order)
- vérifier qu'une ligne existe réellement en base

TODO :
1. Créer un fixture pytest pour le conteneur
2. Démarrer MySQL 8
3. Créer la table orders
4. Sauvegarder une commande
5. Lire la table pour vérifier l'insertion

Astuce :
le plus difficile ici est souvent la configuration de connexion.
Prenez le temps d'inspecter les infos fournies par le conteneur.

Question :
qu'est-ce que ce test valide que le test unitaire ne valide pas ?
"""
