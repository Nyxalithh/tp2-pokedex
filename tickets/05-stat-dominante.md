titre: Nouvelle fonctionnalité : la statistique dominante d'un Pokémon
labels: moyen

## Ce qu'on veut

La commande `stat <nom>` est déjà branchée dans le menu, mais la fonction qui fait le calcul n'est pas écrite : elle déclenche une `NotImplementedError`.

Il faut écrire `stat_dominante(pokemon)` dans `analyse.py`. Elle reçoit le dictionnaire JSON d'un Pokémon et retourne un tuple `(nom_de_la_stat, valeur)` pour sa statistique la plus élevée.

## Exemples

| Pokémon | Résultat |
|---|---|
| Pikachu | `("speed", 90)` |
| Dracaufeu | `("special-attack", 109)` |
| Bulbizarre | `("special-attack", 65)` |

Bulbizarre a deux statistiques à 65. **En cas d'égalité, on garde la première dans l'ordre de l'API.**

## Pour vérifier

```
pytest tests/test_issue_05.py
```

## Besoin d'aide ?

<details><summary>Indice 1 — où chercher</summary>

Dans `analyse.py`. Les statistiques sont dans la clé `stats` du JSON : regarde `donnees/pikachu.json`.
</details>

<details><summary>Indice 2 — quelle notion</summary>

Chercher le plus grand élément d'une liste, avec une boucle et une variable qui retient le meilleur résultat vu jusqu'ici.
</details>

<details><summary>Indice 3 — l'idée</summary>

Comparer avec « plus grand ou égal » ou avec « strictement plus grand » ne donne pas le même résultat en cas d'égalité.
</details>
