"""Issue 10 : la pagination."""
import api


def test_toutes_les_pages():
    noms = api.lister_tout()
    assert len(noms) == 40


def test_aucun_doublon():
    noms = api.lister_tout()
    assert len(set(noms)) == len(noms)


def test_de_la_premiere_a_la_derniere_page():
    noms = api.lister_tout()
    assert noms[0] == "bulbasaur"
    assert noms[20] == api.lister_page("https://pokeapi.co/api/v2/pokemon?offset=20&limit=20")["results"][0]["name"]
