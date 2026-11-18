"""Faux réseau : les tests n'appellent jamais le vrai PokéAPI.

Ils lisent les réponses enregistrées dans le dossier donnees/. Tu n'as pas
besoin de modifier ce fichier.
"""
import json
from pathlib import Path
from urllib.parse import parse_qs, urlparse

import pytest
import requests

import api
import equipe

DONNEES = Path(__file__).parent.parent / "donnees"


class FausseReponse:
    def __init__(self, code, contenu):
        self.status_code = code
        self._contenu = contenu
        self.text = contenu if isinstance(contenu, str) else json.dumps(contenu)

    @property
    def ok(self):
        return self.status_code < 400

    def json(self):
        if isinstance(self._contenu, str):
            raise requests.exceptions.JSONDecodeError("pas du JSON", self._contenu, 0)
        return self._contenu

    def raise_for_status(self):
        if self.status_code >= 400:
            raise requests.exceptions.HTTPError(f"{self.status_code} Error")


def lire(nom_fichier):
    return json.loads((DONNEES / nom_fichier).read_text(encoding="utf-8"))


@pytest.fixture(autouse=True)
def reseau(monkeypatch, tmp_path):
    """Remplace requests.get, et isole le cache et le fichier d'équipe."""
    appels = []

    def faux_get(url, params=None, timeout=None, **_):
        appels.append(url)
        adresse = urlparse(url)
        requete = {cle: valeurs[0] for cle, valeurs in parse_qs(adresse.query).items()}
        requete.update(params or {})
        chemin = adresse.path.removeprefix("/api/v2/").strip("/")
        if chemin == "pokemon":
            page = int(requete.get("offset", 0)) // 20 + 1
            if (DONNEES / f"liste_page{page}.json").exists():
                return FausseReponse(200, lire(f"liste_page{page}.json"))
        if chemin.startswith("pokemon/"):
            nom = chemin.split("/", 1)[1]
            if nom == "lent":
                raise requests.exceptions.Timeout("le serveur ne répond pas")
            if nom == "coupure":
                raise requests.exceptions.ConnectionError("pas de réseau")
            # Comme le vrai PokéAPI : les noms ne sont reconnus qu'en minuscules.
            if nom == nom.lower() and (DONNEES / f"{nom}.json").exists():
                return FausseReponse(200, lire(f"{nom}.json"))
        return FausseReponse(404, "Not Found")

    monkeypatch.setattr(requests, "get", faux_get)
    monkeypatch.setattr(api, "DOSSIER_CACHE", str(tmp_path / "cache"))
    monkeypatch.setattr(equipe, "FICHIER", str(tmp_path / "equipe.json"))
    return appels


@pytest.fixture
def donnee():
    """donnee("pikachu") retourne le JSON enregistré de Pikachu."""
    return lire_pokemon


def lire_pokemon(nom):
    return lire(f"{nom}.json")
