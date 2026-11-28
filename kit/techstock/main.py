"""Couche PRÉSENTATION – menu en ligne de commande.

Règles : pas de SQL ici, pas de règle de gestion. On appelle metier (et les lectures de
database), on affiche, et on attrape les erreurs pour que l'application ne plante jamais.
"""
import database
import metier
from metier import ErreurMetier


def afficher_produits(produits):
    """Affiche une liste de produits sous forme de tableau aligné (f-strings)."""
    # TODO (étape 8) – ex. f"{p['reference']:<8}{p['nom']:<30}{p['prix']:>9.2f}"
    raise NotImplementedError


def menu():
    print("""
===== TechStock =====
1. Importer le CSV des produits (réinitialise la base)
2. Lister les produits
3. Rechercher un produit
4. Enregistrer une vente
5. Alertes de stock
6. Statistiques
0. Quitter""")
    return input("Votre choix : ").strip()


def main():
    connexion = database.get_connexion()
    database.initialiser_base(connexion)
    while True:
        choix = menu()
        try:
            if choix == "1":
                pass  # TODO : vider les tables, importer, afficher le bilan (importés / rejetés)
            elif choix == "2":
                pass  # TODO
            elif choix == "3":
                pass  # TODO
            elif choix == "4":
                pass  # TODO : saisir référence et quantité, appeler metier.enregistrer_vente
            elif choix == "5":
                pass  # TODO
            elif choix == "6":
                pass  # TODO
            elif choix == "0":
                break
            else:
                print("Choix invalide.")
        except ValueError:
            print("Erreur : veuillez saisir un nombre entier.")
        except (ErreurMetier, FileNotFoundError) as e:
            print(f"Erreur : {e}")
    connexion.close()
    print("Au revoir !")


if __name__ == "__main__":
    main()
