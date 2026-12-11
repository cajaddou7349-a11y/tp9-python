"""Implémentation MySQL / MariaDB (base distante, base 'boutique').

Les paramètres de connexion peuvent être changés avec des variables
d'environnement : MYSQL_HOTE, MYSQL_PORT, MYSQL_UTILISATEUR, MYSQL_MOT_DE_PASSE.
"""

import os

import mysql.connector
from mysql.connector import Error as ErreurMySQL

from depot_base import DepotAbstrait, ErreurDepot
from models import Client, Produit

NOM_BASE = "boutique"


def _parametres_connexion():
    return {
        "host": os.getenv("MYSQL_HOTE", "127.0.0.1"),
        "port": int(os.getenv("MYSQL_PORT", "3307")),  # 3306 par défaut sur la plupart des installations
        "user": os.getenv("MYSQL_UTILISATEUR", "root"),
        "password": os.getenv("MYSQL_MOT_DE_PASSE", ""),
    }


class DepotMySQL(DepotAbstrait):
    def __init__(self):
        try:
            self._creer_base_si_absente()
            self.connexion = mysql.connector.connect(
                database=NOM_BASE, **_parametres_connexion()
            )
            self._initialiser_tables()
        except ErreurMySQL as erreur:
            raise ErreurDepot(f"Serveur MySQL inaccessible : {erreur}") from erreur

    @staticmethod
    def _creer_base_si_absente():
        connexion = mysql.connector.connect(**_parametres_connexion())
        curseur = connexion.cursor()
        curseur.execute(
            f"CREATE DATABASE IF NOT EXISTS {NOM_BASE} CHARACTER SET utf8mb4"
        )
        curseur.close()
        connexion.close()

    def _initialiser_tables(self):
        curseur = self.connexion.cursor()
        curseur.execute(
            """
            CREATE TABLE IF NOT EXISTS produit (
                id   INT AUTO_INCREMENT PRIMARY KEY,
                nom  VARCHAR(100) NOT NULL,
                prix DECIMAL(10,2) NOT NULL
            )
            """
        )
        curseur.execute(
            """
            CREATE TABLE IF NOT EXISTS client (
                id    INT AUTO_INCREMENT PRIMARY KEY,
                nom   VARCHAR(100) NOT NULL,
                email VARCHAR(150) NOT NULL UNIQUE
            )
            """
        )
        self.connexion.commit()
        curseur.close()

    def creer_produit(self, produit):
        try:
            curseur = self.connexion.cursor()
            curseur.execute(
                "INSERT INTO produit (nom, prix) VALUES (%s, %s)",
                (produit.nom, produit.prix),
            )
            self.connexion.commit()
            nouvel_id = curseur.lastrowid
            curseur.close()
            return nouvel_id
        except ErreurMySQL as erreur:
            raise ErreurDepot(f"Ajout du produit impossible : {erreur}") from erreur

    def creer_client(self, client):
        try:
            curseur = self.connexion.cursor()
            curseur.execute(
                "INSERT INTO client (nom, email) VALUES (%s, %s)",
                (client.nom, client.email),
            )
            self.connexion.commit()
            nouvel_id = curseur.lastrowid
            curseur.close()
            return nouvel_id
        except mysql.connector.IntegrityError as erreur:
            raise ErreurDepot("Cet email existe déjà.") from erreur
        except ErreurMySQL as erreur:
            raise ErreurDepot(f"Ajout du client impossible : {erreur}") from erreur

    def tous_les_produits(self):
        try:
            curseur = self.connexion.cursor()
            curseur.execute("SELECT id, nom, prix FROM produit ORDER BY id")
            lignes = curseur.fetchall()
            curseur.close()
            return [Produit(nom, float(prix), ident) for ident, nom, prix in lignes]
        except ErreurMySQL as erreur:
            raise ErreurDepot(f"Lecture des produits impossible : {erreur}") from erreur

    def tous_les_clients(self):
        try:
            curseur = self.connexion.cursor()
            curseur.execute("SELECT id, nom, email FROM client ORDER BY id")
            lignes = curseur.fetchall()
            curseur.close()
            return [Client(nom, email, ident) for ident, nom, email in lignes]
        except ErreurMySQL as erreur:
            raise ErreurDepot(f"Lecture des clients impossible : {erreur}") from erreur

    def trouver_client_par_email(self, email):
        try:
            curseur = self.connexion.cursor()
            curseur.execute(
                "SELECT id, nom, email FROM client WHERE email = %s", (email,)
            )
            ligne = curseur.fetchone()
            curseur.close()
            return Client(ligne[1], ligne[2], ligne[0]) if ligne else None
        except ErreurMySQL as erreur:
            raise ErreurDepot(f"Recherche impossible : {erreur}") from erreur

    def changer_prix_produit(self, identifiant, nouveau_prix):
        try:
            curseur = self.connexion.cursor()
            curseur.execute(
                "UPDATE produit SET prix = %s WHERE id = %s",
                (float(nouveau_prix), identifiant),
            )
            self.connexion.commit()
            modifie = curseur.rowcount > 0
            curseur.close()
            return modifie
        except ErreurMySQL as erreur:
            raise ErreurDepot(f"Modification impossible : {erreur}") from erreur

    def fermer(self):
        self.connexion.close()
