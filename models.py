"""Classes métier du mini-projet : Produit et Client."""


class Produit:
    def __init__(self, nom, prix, identifiant=None):
        self.identifiant = identifiant
        self.nom = nom
        self.prix = float(prix)

    def __str__(self):
        return f"[Produit #{self.identifiant}] {self.nom} - {self.prix:.2f} DH"


class Client:
    def __init__(self, nom, email, identifiant=None):
        self.identifiant = identifiant
        self.nom = nom
        self.email = email

    def __str__(self):
        return f"[Client #{self.identifiant}] {self.nom} <{self.email}>"