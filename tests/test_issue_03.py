"""Issue 3 : la liste numérotée."""
import affichage
import api


def test_vingt_lignes():
    lignes = affichage.liste(api.lister_pokemon()).splitlines()
    assert len(lignes) == 20


def test_premiere_et_derniere_ligne():
    lignes = affichage.liste(api.lister_pokemon()).splitlines()
    assert lignes[0] == "1. bulbasaur"
    assert lignes[-1].startswith("20. ")


def test_liste_courte():
    assert affichage.liste(["a", "b"]) == "1. a\n2. b"
