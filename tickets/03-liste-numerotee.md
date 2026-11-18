titre: La liste n'affiche que 19 Pokémon et commence à « 1. ivysaur »
labels: moyen

## Ce qui se passe

La commande `liste` doit montrer les 20 premiers Pokémon, numérotés à partir de 1. Or il en manque un : la liste commence directement à ivysaur, et s'arrête à 19.

## Pour reproduire

```
python main.py
> liste
```

## Ce qu'on attend

Vingt lignes, de `1. bulbasaur` jusqu'à `20. ...`.

## Pour vérifier

```
pytest tests/test_issue_03.py
```

## Besoin d'aide ?

<details><summary>Indice 1 — où chercher</summary>

Dans `affichage.py`, la fonction `liste`.
</details>

<details><summary>Indice 2 — quelle notion</summary>

`range(début, fin)` : que valent le premier et le dernier nombre produits ? Et à quelle position commence une liste Python ?
</details>

<details><summary>Indice 3 — l'idée</summary>

La position dans la liste commence à 0, mais le numéro affiché à l'écran commence à 1. Ce ne sont pas la même chose.
</details>
