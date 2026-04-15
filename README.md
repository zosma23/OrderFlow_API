# TP 4H — OrderFlow API

TP guidé pour pratiquer :
- Architecture hexagonale
- Tests unitaires
- TestContainers
- Tests de performance avec K6
- Sécurité avec OWASP ZAP

## Philosophie du dépôt
Ce dépôt ne donne pas la correction complète.
Il fournit :
- une structure saine
- les fichiers nécessaires au démarrage
- des exemples de forme
- des TODO à compléter

Le but est que l'étudiant reproduise la logique par lui-même.

---

## Environnement conseillé
- Python 3.12+
- Laragon + MySQL
- Docker Desktop
- VS Code
- Postman ou Bruno
- K6
- OWASP ZAP

---

## Installation

```bash
pip install -r requirements.txt
```

## Base de données

1. Démarrer MySQL avec Laragon
2. Créer une base `orderflow_tp`
3. Exécuter le script SQL de `sql/init.sql`

## Lancer l'API

```bash
uvicorn app.api.main:app --reload
```

## Lancer les tests

```bash
pytest -q
```

---

## Objectif final attendu

À la fin du TP, l'étudiant doit avoir :
- une entité métier `Order`
- un port de sortie pour le repository
- un service métier qui dépend d'une abstraction
- un repository MySQL
- une route POST `/orders`
- un test unitaire avec fake repository
- un test d'intégration avec TestContainers
- un script K6 simple
- une mini analyse sécurité ZAP

---

## Règle pédagogique

- Lire les commentaires dans les fichiers
- Compléter les `TODO`
- S'aider des exemples de forme
- Appeler le professeur seulement après avoir essayé

---

## Ordre conseillé

1. `app/domain/order.py`
2. `app/domain/ports.py`
3. `app/application/services.py`
4. `tests/unit/test_order_service.py`
5. `app/infrastructure/mysql_repository.py`
6. `app/api/main.py`
7. `tests/integration/test_mysql_repository.py`
8. `performance/k6_test.js`
9. `security/zap_scan.md`
