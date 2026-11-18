titre: Les Pokémon à deux types n'en affichent qu'un seul
labels: moyen

## Ce qui se passe

Bulbizarre est de type plante **et** poison, mais sa fiche ne montre que « grass ». Même chose pour Dracaufeu (feu et vol) : on ne voit que « fire ».

## Pour reproduire

```
python main.py
> chercher bulbasaur
```

## Ce qu'on attend

La ligne des types liste tous les types du Pokémon, séparés par une virgule : `Types  : grass, poison`.

## Pour vérifier

```
pytest tests/test_issue_04.py
```

Tu peux aussi ouvrir `donnees/bulbasaur.json` pour voir à quoi ressemble la réponse de l'API.

## Besoin d'aide ?

<details><summary>Indice 1 — où chercher</summary>

Dans `affichage.py`, là où la ligne « Types » est construite.
</details>

<details><summary>Indice 2 — quelle notion</summary>

Dans le JSON, `types` est une **liste** de dictionnaires. Il y en a un par type. Comment parcourt-on une liste ?
</details>

<details><summary>Indice 3 — l'idée</summary>

Le nom du type est rangé un niveau plus bas, dans chaque élément : regarde le fichier JSON pour trouver la clé.
</details>
