titre: Chercher « Pikachu » avec une majuscule fait planter le programme
labels: facile

## Ce qui se passe

Quand je tape `chercher Pikachu`, le programme s'arrête sur une erreur. Quand je tape `chercher pikachu`, tout marche. Les gens écrivent rarement les noms en minuscules.

## Pour reproduire

```
python main.py
> chercher Pikachu
```

## Ce qu'on attend

La même fiche que pour `pikachu`, quelle que soit la casse (`Pikachu`, `PIKACHU`) et même avec des espaces autour du nom.

## Pour vérifier

```
pytest tests/test_issue_01.py
```

## Besoin d'aide ?

Ouvre les indices **dans l'ordre**, et seulement si tu es bloqué. Note dans ta pull request ceux que tu as ouverts.

<details><summary>Indice 1 — où chercher</summary>

Dans `api.py`, la fonction qui appelle PokéAPI.
</details>

<details><summary>Indice 2 — quelle notion</summary>

PokéAPI ne connaît que les noms en minuscules. Les chaînes de caractères ont des méthodes pour changer la casse.
</details>

<details><summary>Indice 3 — l'idée</summary>

Transforme le nom avant de construire l'adresse de la requête.
</details>
