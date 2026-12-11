"""Interface commune aux deux implémentations (SQLite et MySQL)."""

from abc import ABC, abstractmethod


class ErreurDepot(Exception):
    """Erreur liée à l'accès à la base de données."""


class DepotAbstrait(ABC):
    @abstractmethod
    def creer_produit(self, produit):
        """Insère un produit et retourne son identifiant."""

    @abstractmethod
    def creer_client(self, client):
        """Insère un client et retourne son identifiant."""

    @abstractmethod
    def tous_les_produits(self):
        """Retourne la liste de tous les produits."""

    @abstractmethod
    def tous_les_clients(self):
        """Retourne la liste de tous les clients."""

    @abstractmethod
    def trouver_client_par_email(self, email):
        """Retourne le client correspondant ou None."""

    @abstractmethod
    def changer_prix_produit(self, identifiant, nouveau_prix):
        """Modifie le prix ; retourne True si un produit a été modifié."""

    @abstractmethod
    def fermer(self):
        """Ferme la connexion."""