"""Issue 1 : la casse du nom."""
import api


def test_nom_avec_majuscule():
    pokemon = api.chercher_pokemon("Pikachu")
    assert pokemon["name"] == "pikachu"


def test_nom_en_majuscules_avec_espaces():
    pokemon = api.chercher_pokemon("  PIKACHU ")
    assert pokemon["name"] == "pikachu"
