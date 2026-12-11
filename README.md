# Mini-projet Python : gestion de boutique (SQLite et MySQL)

Application console en Python qui gère des **produits** et des **clients** avec la
programmation orientée objet, en comparant deux bases de données :

- **SQLite** : base embarquée (fichier `boutique.db`)
- **MySQL / MariaDB** : base sur serveur (base `boutique`)

Les deux implémentations exposent exactement la même interface, ce qui permet de
changer de base sans modifier le menu.

## Structure du projet

```
mini-projet-boutique/
├── models.py        # Classes Produit et Client
├── depot_base.py    # Interface commune + exception ErreurDepot
├── sqlite_dao.py    # Implémentation SQLite (DepotSQLite)
├── mysql_dao.py     # Implémentation MySQL (DepotMySQL)
├── main.py          # Menu CLI
├── requirements.txt
└── README.md
```

## Fonctionnalités

| Opération | Méthode |
|---|---|
| Ajouter un produit | `creer_produit()` |
| Ajouter un client | `creer_client()` |
| Lister les produits | `tous_les_produits()` |
| Lister les clients | `tous_les_clients()` |
| Rechercher un client par email | `trouver_client_par_email()` |
| Modifier le prix d'un produit | `changer_prix_produit()` |

## Prérequis

- Python 3.9 ou plus récent
- Pour MySQL : un serveur MySQL ou MariaDB démarré (par exemple via XAMPP)

## Installation

```bash
git clone <url-du-depot>
cd mini-projet-boutique
pip install -r requirements.txt
```

## Configuration de MySQL

Par défaut, `mysql_dao.py` se connecte à `127.0.0.1:3307` avec l'utilisateur `root`
et un mot de passe vide (configuration XAMPP). La base `boutique` et les tables sont
créées automatiquement au premier lancement.

Pour changer ces paramètres, définissez des variables d'environnement
(exemple sous PowerShell) :

```powershell
$env:MYSQL_PORT = "3306"
$env:MYSQL_MOT_DE_PASSE = "mon_mot_de_passe"
```

Variables disponibles : `MYSQL_HOTE`, `MYSQL_PORT`, `MYSQL_UTILISATEUR`, `MYSQL_MOT_DE_PASSE`.

## Utilisation

```bash
python main.py
```

Choisissez d'abord la base (1 = SQLite, 2 = MySQL), puis utilisez le menu.

## Gestion des erreurs

- Serveur MySQL arrêté ou fichier SQLite inaccessible : message d'erreur clair
  (exception `ErreurDepot`), sans plantage du programme.
- Email déjà utilisé : refusé grâce à la contrainte `UNIQUE`.
- Saisies vides ou prix invalide : redemandés.
- Requêtes paramétrées partout, ce qui protège contre l'injection SQL.

## SQLite et MySQL : comparaison

| Critère | SQLite | MySQL |
|---|---|---|
| Installation | Aucune (inclus dans Python) | Serveur à installer et démarrer |
| Stockage | Un seul fichier | Serveur de base de données |
| Connexion | `sqlite3.connect("boutique.db")` | hôte, port, utilisateur, mot de passe |
| Paramètres SQL | `?` | `%s` |
| Clé auto-incrémentée | `AUTOINCREMENT` | `AUTO_INCREMENT` |
| Accès concurrent | Limité | Conçu pour plusieurs clients |
| Usage typique | Petites applications, tests | Applications multi-utilisateurs |

## Auteur

Projet réalisé dans le cadre d'un TP de programmation orientée objet (Python).
