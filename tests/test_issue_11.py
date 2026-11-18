"""Issue 11 : le cache local."""
import os

import api


def test_la_deuxieme_recherche_n_appelle_pas_l_api(reseau):
    api.chercher_pokemon("pikachu")
    api.chercher_pokemon("pikachu")
    assert len(reseau) == 1


def test_le_fichier_de_cache_existe():
    api.chercher_pokemon("pikachu")
    assert os.path.exists(os.path.join(api.DOSSIER_CACHE, "pikachu.json"))


def test_le_cache_donne_la_meme_reponse():
    premiere = api.chercher_pokemon("pikachu")
    deuxieme = api.chercher_pokemon("pikachu")
    assert premiere == deuxieme


def test_deux_pokemon_deux_appels(reseau):
    api.chercher_pokemon("pikachu")
    api.chercher_pokemon("charmander")
    assert len(reseau) == 2
