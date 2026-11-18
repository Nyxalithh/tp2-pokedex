"""Issue 9 : les erreurs (Pokémon inconnu, réseau coupé)."""
import api
import main
import pytest


def test_pokemon_inconnu_retourne_none():
    assert api.chercher_pokemon("inconnu") is None


def test_reseau_coupe_retourne_none():
    assert api.chercher_pokemon("coupure") is None


def test_serveur_trop_lent_retourne_none():
    assert api.chercher_pokemon("lent") is None


@pytest.mark.parametrize("nom", ["inconnu", "lent", "coupure"])
def test_la_commande_chercher_ne_plante_pas(nom):
    message = main.executer("chercher", nom)
    assert isinstance(message, str)
    assert message != ""


def test_la_commande_stat_ne_plante_pas_non_plus():
    message = main.executer("stat", "inconnu")
    assert isinstance(message, str)
    assert message != ""
