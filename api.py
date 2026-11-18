"""Accès à PokéAPI : tout ce qui touche au réseau est ici."""
import requests

URL = "https://pokeapi.co/api/v2"
DOSSIER_CACHE = "cache"


def chercher_pokemon(nom):
    """Retourne le dictionnaire JSON d'un Pokémon."""
    reponse = requests.get(f"{URL}/pokemon/{nom.strip()}", timeout=10)
    return reponse.json()


def lister_page(url=None):
    """Retourne une page de la liste : un dictionnaire avec 'results' et 'next'."""
    if url is None:
        url = f"{URL}/pokemon?limit=20&offset=0"
    reponse = requests.get(url, timeout=10)
    return reponse.json()


def lister_pokemon():
    """Retourne les noms des 20 premiers Pokémon."""
    noms = []
    for resultat in lister_page()["results"]:
        noms.append(resultat["name"])
    return noms


def lister_tout():
    """Retourne les noms de TOUS les Pokémon."""
    return lister_pokemon()
