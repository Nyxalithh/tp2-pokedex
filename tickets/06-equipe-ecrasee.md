titre: Mon équipe est écrasée à chaque ajout
labels: moyen

## Ce qui se passe

J'ajoute Pikachu à mon équipe, puis Salamèche. Quand j'affiche l'équipe, il ne reste que Salamèche : chaque ajout efface le précédent.

## Pour reproduire

```
python main.py
> ajouter pikachu
> ajouter charmander
> equipe
```

## Ce qu'on attend

Les Pokémon s'accumulent dans l'ordre d'ajout, et l'équipe est encore là au prochain lancement du programme (elle est sauvegardée dans `equipe.json`).

## Pour vérifier

```
pytest tests/test_issue_06.py
```

## Besoin d'aide ?

<details><summary>Indice 1 — où chercher</summary>

Dans `equipe.py`, la fonction `ajouter`.
</details>

<details><summary>Indice 2 — quelle notion</summary>

Modifier un fichier JSON se fait en trois temps : **charger** le contenu, le **modifier**, le **sauvegarder**.
</details>

<details><summary>Indice 3 — l'idée</summary>

Quand tu auras corrigé, relance les tests avec un fichier `equipe.json` qui n'existe pas encore. Que se passe-t-il ?
</details>
