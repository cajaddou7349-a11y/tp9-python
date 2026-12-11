"""Menu CLI pour tester les opérations sur SQLite ou MySQL."""

from depot_base import ErreurDepot
from models import Client, Produit
from mysql_dao import DepotMySQL
from sqlite_dao import DepotSQLite

MENU = """
===== BOUTIQUE =====
1. Ajouter un produit
2. Ajouter un client
3. Lister les produits
4. Lister les clients
5. Rechercher un client par email
6. Modifier le prix d'un produit
0. Quitter
"""


def saisir_texte(message):
    while True:
        valeur = input(message).strip()
        if valeur:
            return valeur
        print("La valeur ne peut pas être vide.")


def saisir_nombre(message, convertir):
    while True:
        try:
            return convertir(input(message).strip().replace(",", "."))
        except ValueError:
            print("Valeur numérique invalide, réessayez.")


def ouvrir_depot():
    while True:
        choix = input("Base à utiliser : 1 = SQLite, 2 = MySQL : ").strip()
        try:
            if choix == "1":
                return DepotSQLite()
            if choix == "2":
                return DepotMySQL()
            print("Choix invalide.")
        except ErreurDepot as erreur:
            print(f"Erreur : {erreur}")
            return None


def afficher_liste(elements, message_vide):
    if not elements:
        print(message_vide)
        return
    for element in elements:
        print(element)


def executer_choix(choix, depot):
    if choix == "1":
        produit = Produit(saisir_texte("Nom du produit : "),
                          saisir_nombre("Prix : ", float))
        print(f"Produit ajouté (id {depot.creer_produit(produit)}).")
    elif choix == "2":
        client = Client(saisir_texte("Nom du client : "),
                        saisir_texte("Email : "))
        print(f"Client ajouté (id {depot.creer_client(client)}).")
    elif choix == "3":
        afficher_liste(depot.tous_les_produits(), "Aucun produit.")
    elif choix == "4":
        afficher_liste(depot.tous_les_clients(), "Aucun client.")
    elif choix == "5":
        trouve = depot.trouver_client_par_email(saisir_texte("Email : "))
        print(trouve if trouve else "Aucun client avec cet email.")
    elif choix == "6":
        identifiant = saisir_nombre("Id du produit : ", int)
        nouveau_prix = saisir_nombre("Nouveau prix : ", float)
        if depot.changer_prix_produit(identifiant, nouveau_prix):
            print("Prix modifié.")
        else:
            print("Aucun produit avec cet id.")
    else:
        print("Choix invalide.")


def main():
    depot = ouvrir_depot()
    if depot is None:
        return
    try:
        while True:
            print(MENU)
            choix = input("Votre choix : ").strip()
            if choix == "0":
                break
            try:
                executer_choix(choix, depot)
            except ErreurDepot as erreur:
                print(f"Erreur : {erreur}")
    finally:
        depot.fermer()
        print("Au revoir.")


if __name__ == "__main__":
    main()