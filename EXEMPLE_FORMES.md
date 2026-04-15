# Exemples de formes à reproduire

Ce fichier ne donne pas la solution du TP.
Il montre seulement des formes de code minimales.

---

## 1. Exemple de classe simple

```python
class Customer:
    def __init__(self, name, email):
        self.name = name
        self.email = email
```

---

## 2. Exemple de port / interface

```python
from abc import ABC, abstractmethod

class NotificationPort(ABC):
    @abstractmethod
    def send(self, message):
        pass
```

---

## 3. Exemple de service avec dépendance injectée

```python
class NotificationService:
    def __init__(self, notifier):
        self.notifier = notifier

    def welcome(self, username):
        self.notifier.send(f"Bonjour {username}")
```

---

## 4. Exemple de fake pour un test unitaire

```python
class FakeNotifier:
    def __init__(self):
        self.messages = []

    def send(self, message):
        self.messages.append(message)
```

---

## 5. Exemple de route FastAPI

```python
from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def health():
    return {"status": "ok"}
```

---

## 6. Exemple de structure de test pytest

```python
def test_example():
    result = 2 + 2
    assert result == 4
```

---

## 7. Exemple d'assertion utile

```python
assert item.user_id == "U1"
assert len(repo.saved) == 1
```
