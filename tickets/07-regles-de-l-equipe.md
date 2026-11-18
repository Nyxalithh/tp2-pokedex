titre: L'équipe accepte un septième Pokémon, et deux fois le même
labels: moyen

## Ce qui se passe

Une équipe Pokémon compte **6 membres au maximum**, tous différents. Le programme laisse pourtant ajouter un septième Pokémon, ou deux Pikachu.

## Ce qu'on attend

La fonction `peut_ajouter(equipe, nom)` retourne :
- `False` si l'équipe a déjà 6 membres ;
- `False` si le Pokémon est déjà dans l'équipe ;
- `True` sinon.

## Pour vérifier

```
pytest tests/test_issue_07.py
```

## Besoin d'aide ?

<details><summary>Indice 1 — où chercher</summary>

Dans `equipe.py`, la fonction `peut_ajouter`.
</details>

<details><summary>Indice 2 — quelle notion</summary>

Une comparaison (`<`, `<=`, `>`, `>=` : attention à la borne) et l'opérateur `in` / `not in` sur une liste, combinés avec `and`.
</details>

<details><summary>Indice 3 — l'idée</summary>

Avec 6 membres, l'équipe a-t-elle encore le droit de grandir ? Compte combien de membres il y a au moment du test.
</details>
