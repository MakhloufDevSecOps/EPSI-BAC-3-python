"""Paramètres de l'application TechStock (fichier fourni, aucune logique ici)."""
from pathlib import Path

BASE_DIR = Path(__file__).parent
DATA_DIR = BASE_DIR / "data"
EXPORT_DIR = BASE_DIR / "exports"
DB_PATH = BASE_DIR / "techstock.db"
SCHEMA_PATH = BASE_DIR / "schema.sql"

CSV_PRODUITS = DATA_DIR / "produits.csv"
CSV_VENTES = DATA_DIR / "ventes.csv"
SEPARATEUR = ";"

SEUIL_ALERTE_DEFAUT = 5
FOURNISSEUR_DEFAUT = "Inconnu"

# TODO (étape 4) : compléter le dictionnaire des catégories autorisées.
# clé = catégorie écrite en minuscules, valeur = forme officielle.
# Regardez data/produits.csv pour trouver toutes les catégories et leurs variantes.
CATEGORIES = {
    "écran": "Écran",
    "ecran": "Écran",
    # ...
}
