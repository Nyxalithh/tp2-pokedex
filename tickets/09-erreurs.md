titre: Le programme plante quand le Pokémon n'existe pas ou que le réseau coupe
labels: bonus

## Ce qui se passe

Quand je tape `chercher pikachuu` (une faute de frappe), le programme s'arrête sur une longue erreur. Même chose si le réseau est coupé ou si le serveur est trop lent. Un utilisateur ne devrait jamais voir une traceback.

## Pour reproduire

```
python main.py
> chercher pikachuu
```

## Ce qu'on attend

- La fonction `api.chercher_pokemon` retourne `None` quand le Pokémon n'existe pas **ou** quand la requête échoue (réseau coupé, délai dépassé).
- Les commandes `chercher` et `stat` affichent un message clair et reviennent au menu au lieu de planter.

## Pour vérifier

```
pytest tests/test_issue_09.py
```

## Besoin d'aide ?

<details><summary>Indice 1 — où chercher</summary>

À **deux** endroits : `api.py` (qui parle au réseau) et `main.py` (qui reçoit le résultat).
</details>

<details><summary>Indice 2 — quelle notion</summary>

Le code de statut HTTP d'une réponse (`status_code`, séance 6) et la gestion d'erreurs avec `try` / `except`.
</details>

<details><summary>Indice 3 — l'idée</summary>

Si une fonction peut retourner `None`, celui qui l'appelle doit penser à vérifier avant d'utiliser le résultat.
</details>
