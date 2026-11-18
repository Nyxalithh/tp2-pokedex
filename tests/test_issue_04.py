"""Issue 4 : les types d'un Pokémon."""
import affichage


def test_un_seul_type(donnee):
    ligne = ligne_types(affichage.fiche(donnee("pikachu")))
    assert "electric" in ligne


def test_deux_types(donnee):
    ligne = ligne_types(affichage.fiche(donnee("bulbasaur")))
    assert "grass" in ligne
    assert "poison" in ligne


def test_deux_types_autre_pokemon(donnee):
    ligne = ligne_types(affichage.fiche(donnee("charizard")))
    assert "fire" in ligne
    assert "flying" in ligne


def ligne_types(texte):
    for ligne in texte.splitlines():
        if ligne.startswith("Types"):
            return ligne
    return ""
