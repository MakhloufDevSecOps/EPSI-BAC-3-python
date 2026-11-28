"""Couche MÉTIER – règles de gestion RG1 à RG10 de la boutique TechStock.

Règles :
- jamais de print() ni d'input() ici : on RETOURNE un résultat ou on LÈVE ErreurMetier ;
- on utilise csv_service, validation et database, jamais l'inverse.
"""
import config
import csv_service
import database
from validation import ErreurValidation, valider_produit


class ErreurMetier(Exception):
    """Levée quand une opération viole une règle de gestion."""


def importer_produits(connexion, chemin=config.CSV_PRODUITS):
    """Importe produits.csv dans la base (RG1, RG8).

    Pour chaque ligne : valider, refuser les références déjà vues (set), insérer.
    Les lignes refusées sont écrites dans config.EXPORT_DIR / "rejets_produits.csv"
    avec les colonnes d'origine + "ligne" (numéro dans le fichier) + "erreur".
    Retourne (nombre_de_produits_importes, liste_des_rejets).
    """
    # TODO (étapes 4 et 5)
    raise NotImplementedError


def enregistrer_vente(connexion, reference, quantite):
    """Enregistre une vente du jour (RG4, RG5, RG6, RG10).

    Vérifications : quantité > 0, produit existant, stock suffisant.
    Insère la vente ET met à jour le stock, puis UN SEUL commit().
    Retourne (montant, nouveau_stock, alerte) où alerte est un booléen (RG6).
    Lève ErreurMetier avec un message clair en cas de refus.
    """
    # TODO (étape 6) – écrivez d'abord le pseudo-code sur papier !
    raise NotImplementedError


def statistiques(connexion):
    """Retourne un dictionnaire d'indicateurs.

    Socle : {"nb_produits", "valeur_stock", "ca_total", "alertes"}
    Bonus : ajouter "ca_par_categorie" et "top_produits".
    """
    # TODO (étape 7)
    raise NotImplementedError


# ---------------------------------------------------------------- BONUS
def importer_ventes(connexion, chemin=config.CSV_VENTES):
    """BONUS – Importe l'historique des ventes (RG8, RG9 : le stock n'est PAS modifié).

    Rejets dans exports/rejets_ventes.csv. Retourne (nombre_importees, rejets).
    """
    raise NotImplementedError


def ajouter_produit(connexion, donnees):
    """BONUS – Ajoute un produit saisi au clavier (réutilise valider_produit, RG1)."""
    raise NotImplementedError


def changer_prix(connexion, reference, nouveau_prix):
    """BONUS – Modifie le prix d'un produit existant (RG2)."""
    raise NotImplementedError


def supprimer_produit(connexion, reference):
    """BONUS – Supprime un produit jamais vendu (RG7)."""
    raise NotImplementedError


def exporter_rapports(connexion):
    """BONUS – Écrit alertes_stock.csv (et les autres rapports) dans config.EXPORT_DIR."""
    raise NotImplementedError
