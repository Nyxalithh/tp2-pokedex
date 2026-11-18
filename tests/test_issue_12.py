"""Issue 12 : découper fiche() en petites fonctions."""
import ast
from pathlib import Path

import affichage

SOURCE = Path(__file__).parent.parent / "affichage.py"
LONGUEUR_MAX = 15


def fonctions():
    arbre = ast.parse(SOURCE.read_text(encoding="utf-8"))
    return [n for n in ast.walk(arbre) if isinstance(n, ast.FunctionDef)]


def test_aucune_fonction_trop_longue():
    for f in fonctions():
        longueur = f.end_lineno - f.lineno + 1
        assert longueur <= LONGUEUR_MAX, f"{f.name}() fait {longueur} lignes"


def test_il_y_a_des_fonctions_auxiliaires():
    assert len(fonctions()) >= 4


def test_les_six_statistiques_sont_toujours_affichees(donnee):
    pokemon = donnee("pikachu")
    lignes = affichage.fiche(pokemon).splitlines()
    for s in pokemon["stats"]:
        nom, valeur = s["stat"]["name"], s["base_stat"]
        ligne = [x for x in lignes if x.startswith("  " + nom)]
        assert len(ligne) == 1, f"{nom} doit apparaître une fois"
        assert ligne[0].split()[1] == str(valeur)
        assert ligne[0].endswith("#" * (valeur // 10))
