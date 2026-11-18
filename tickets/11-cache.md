titre: Chaque recherche rappelle l'API, même pour un Pokémon déjà vu
labels: bonus

## Ce qui se passe

Quand je cherche deux fois Pikachu, le programme interroge deux fois le serveur. C'est lent, et c'est impoli : on ne doit pas surcharger un service gratuit.

## Ce qu'on attend

Un cache local :
- la première recherche d'un Pokémon appelle l'API, puis enregistre la réponse dans un fichier `cache/<nom>.json` ;
- les recherches suivantes lisent ce fichier et **n'appellent plus l'API** ;
- la réponse est identique dans les deux cas.

Le nom du dossier est déjà prévu dans `api.py` (`DOSSIER_CACHE`) : utilise cette variable.

N'oublie pas de dire à git d'ignorer ce dossier (voir l'issue sur `.gitignore`).

## Pour vérifier

```
pytest tests/test_issue_11.py
```

## Besoin d'aide ?

<details><summary>Indice 1 — où chercher</summary>

Dans `api.py`, au début de `chercher_pokemon`.
</details>

<details><summary>Indice 2 — quelle notion</summary>

`os.path.exists`, `os.makedirs`, et `json.load` / `json.dump` pour lire et écrire un fichier JSON.
</details>

<details><summary>Indice 3 — l'idée</summary>

L'ordre compte : on regarde d'abord le cache, et seulement s'il n'y a rien, on appelle l'API puis on écrit le fichier.
</details>
