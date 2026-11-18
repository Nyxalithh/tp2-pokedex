"""Issue 6 : sauvegarder l'équipe."""
import equipe


def test_equipe_vide_au_depart():
    assert equipe.charger_equipe() == []


def test_les_ajouts_s_accumulent():
    equipe.ajouter("pikachu")
    equipe.ajouter("charmander")
    assert equipe.charger_equipe() == ["pikachu", "charmander"]


def test_ajout_dans_une_equipe_existante():
    equipe.sauvegarder_equipe(["bulbasaur"])
    equipe.ajouter("pikachu")
    assert equipe.charger_equipe() == ["bulbasaur", "pikachu"]
