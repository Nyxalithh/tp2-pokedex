titre: La fonction fiche() fait 30 lignes et répète six fois le même bloc
labels: bonus

## Ce qui se passe

La fonction `fiche` de `affichage.py` fait tout toute seule, et le bloc qui affiche une statistique est copié-collé six fois. Si on veut changer la mise en forme, il faut modifier six endroits sans en oublier un.

## Ce qu'on attend

Découper le code en petites fonctions qui font **une seule chose** chacune :
- aucune fonction de `affichage.py` ne dépasse 15 lignes ;
- la fiche affichée reste strictement la même (les tests des issues 2 et 4 doivent toujours passer).

> **À faire en dernier.** Cette issue touche à la même fonction que les issues 2 et 4 : si tu travailles avec une branche par issue, tu verras des conflits à fusionner.

## Pour vérifier

```
pytest tests/test_issue_12.py
```

## Besoin d'aide ?

<details><summary>Indice 1 — où chercher</summary>

Dans `affichage.py`, la fonction `fiche`.
</details>

<details><summary>Indice 2 — quelle notion</summary>

Les fonctions avec paramètres, et la boucle `for` pour ne pas répéter du code.
</details>

<details><summary>Indice 3 — l'idée</summary>

Les six blocs de statistiques ne diffèrent que par le nom de la statistique : une fonction qui reçoit ce nom suffit.
</details>
