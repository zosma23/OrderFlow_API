"""
ÉTAPE 2 — Output Port

Objectif :
définir ce dont le domaine a besoin pour sauvegarder une commande,
sans dépendre de MySQL directement.

Idée clé :
le domaine dépend d'une abstraction.

Exemple de forme :

    from abc import ABC, abstractmethod

    class ExamplePort(ABC):
        @abstractmethod
        def save(self, item):
            pass

TODO :
1. Importer ABC et abstractmethod
2. Créer OrderRepositoryPort
3. Définir une méthode save(order)
4. Ne mettre AUCUN code SQL ici
"""

from abc import ABC, abstractmethod

class OrderRepositoryPort(ABC):
    @abstractmethod
    def save(self, item):
        pass
