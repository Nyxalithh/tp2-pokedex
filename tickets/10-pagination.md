titre: La commande « tout » n'affiche que 20 Pokémon
labels: bonus

## Ce qui se passe

La commande `tout` doit lister **tous** les Pokémon. Elle n'en montre que 20, alors que l'API en connaît plus de 1300.

## Pour reproduire

```
python main.py
> tout
```

## Ce qu'on attend

`api.lister_tout()` retourne les noms de tous les Pokémon, sans doublon, en parcourant les pages les unes après les autres. Pour les tests, l'API simulée a 40 Pokémon répartis sur 2 pages.

## Pour vérifier

```
pytest tests/test_issue_10.py
```

## Besoin d'aide ?

<details><summary>Indice 1 — où chercher</summary>

Dans `api.py`, la fonction `lister_tout` : elle ne fait pas ce que son nom promet.
</details>

<details><summary>Indice 2 — quelle notion</summary>

Une boucle `while`, et la lecture d'une clé du JSON. Regarde la réponse complète de la page : `donnees/liste_page1.json`.
</details>

<details><summary>Indice 3 — l'idée</summary>

Chaque page contient l'adresse de la page suivante (clé `next`). À la dernière page, cette clé vaut `null` en JSON.
</details>
