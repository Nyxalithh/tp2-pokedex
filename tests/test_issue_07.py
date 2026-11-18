"""Issue 7 : les règles de l'équipe."""
import equipe


def test_equipe_pleine_refusee():
    six = ["a", "b", "c", "d", "e", "f"]
    assert equipe.peut_ajouter(six, "g") is False


def test_cinq_membres_encore_une_place():
    cinq = ["a", "b", "c", "d", "e"]
    assert equipe.peut_ajouter(cinq, "f") is True


def test_doublon_refuse():
    assert equipe.peut_ajouter(["pikachu"], "pikachu") is False


def test_equipe_vide_accepte():
    assert equipe.peut_ajouter([], "pikachu") is True
