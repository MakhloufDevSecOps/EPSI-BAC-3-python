"""Tests automatisés – à compléter (étape 9). Lancer : python -m pytest -v"""
import pytest

import metier
from validation import ErreurValidation, convertir_prix


# --- Exemple fourni : un test de validation -------------------------------------
def test_prix_avec_virgule():
    assert convertir_prix("7,50") == 7.5


# --- Exemple fourni : un test qui attend une exception --------------------------
def test_prix_vide_refuse():
    with pytest.raises(ErreurValidation):
        convertir_prix("")


# --- Exemple fourni : un test qui utilise la base en mémoire (fixture) ----------
def test_import_produits(connexion):
    nb, rejets = metier.importer_produits(connexion)
    assert nb == 24
    assert len(rejets) == 8


# --- À VOUS : au moins 5 tests du socle (voir partie 7 du support) --------------
# test_vente_decremente_stock        (MET-01)
# test_vente_superieure_au_stock     (MET-02)
# test_vente_quantite_nulle          (LIM-01)
# test_alerte_quantite_egale_seuil   (LIM-03)
# test_categorie_normalisee          (DON-10)
