"""Implémentation SQLite (base embarquée, fichier boutique.db)."""

import sqlite3

from depot_base import DepotAbstrait, ErreurDepot
from models import Client, Produit


class DepotSQLite(DepotAbstrait):
    def __init__(self, chemin_fichier="boutique.db"):
        try:
            self.connexion = sqlite3.connect(chemin_fichier)
            self._initialiser_tables()
        except sqlite3.Error as erreur:
            raise ErreurDepot(f"Base SQLite inaccessible : {erreur}") from erreur

    def _initialiser_tables(self):
        self.connexion.executescript(
            """
            CREATE TABLE IF NOT EXISTS produit (
                id   INTEGER PRIMARY KEY AUTOINCREMENT,
                nom  TEXT NOT NULL,
                prix REAL NOT NULL
            );
            CREATE TABLE IF NOT EXISTS client (
                id    INTEGER PRIMARY KEY AUTOINCREMENT,
                nom   TEXT NOT NULL,
                email TEXT NOT NULL UNIQUE
            );
            """
        )
        self.connexion.commit()

    def creer_produit(self, produit):
        try:
            curseur = self.connexion.execute(
                "INSERT INTO produit (nom, prix) VALUES (?, ?)",
                (produit.nom, produit.prix),
            )
            self.connexion.commit()
            return curseur.lastrowid
        except sqlite3.Error as erreur:
            raise ErreurDepot(f"Ajout du produit impossible : {erreur}") from erreur

    def creer_client(self, client):
        try:
            curseur = self.connexion.execute(
                "INSERT INTO client (nom, email) VALUES (?, ?)",
                (client.nom, client.email),
            )
            self.connexion.commit()
            return curseur.lastrowid
        except sqlite3.IntegrityError as erreur:
            raise ErreurDepot("Cet email existe déjà.") from erreur
        except sqlite3.Error as erreur:
            raise ErreurDepot(f"Ajout du client impossible : {erreur}") from erreur

    def tous_les_produits(self):
        try:
            lignes = self.connexion.execute(
                "SELECT id, nom, prix FROM produit ORDER BY id"
            ).fetchall()
            return [Produit(nom, prix, ident) for ident, nom, prix in lignes]
        except sqlite3.Error as erreur:
            raise ErreurDepot(f"Lecture des produits impossible : {erreur}") from erreur

    def tous_les_clients(self):
        try:
            lignes = self.connexion.execute(
                "SELECT id, nom, email FROM client ORDER BY id"
            ).fetchall()
            return [Client(nom, email, ident) for ident, nom, email in lignes]
        except sqlite3.Error as erreur:
            raise ErreurDepot(f"Lecture des clients impossible : {erreur}") from erreur

    def trouver_client_par_email(self, email):
        try:
            ligne = self.connexion.execute(
                "SELECT id, nom, email FROM client WHERE email = ?", (email,)
            ).fetchone()
            return Client(ligne[1], ligne[2], ligne[0]) if ligne else None
        except sqlite3.Error as erreur:
            raise ErreurDepot(f"Recherche impossible : {erreur}") from erreur

    def changer_prix_produit(self, identifiant, nouveau_prix):
        try:
            curseur = self.connexion.execute(
                "UPDATE produit SET prix = ? WHERE id = ?",
                (float(nouveau_prix), identifiant),
            )
            self.connexion.commit()
            return curseur.rowcount > 0
        except sqlite3.Error as erreur:
            raise ErreurDepot(f"Modification impossible : {erreur}") from erreur

    def fermer(self):
        self.connexion.close()