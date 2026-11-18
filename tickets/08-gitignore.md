titre: Mon équipe personnelle et le dossier __pycache__ polluent git
labels: facile

## Ce qui se passe

Le fichier `equipe.json` contient **ma** partie en cours : il n'a rien à faire dans le dépôt, et il apparaît comme modifié à chaque fois que j'ajoute un Pokémon. Le dossier `__pycache__`, créé par Python, encombre lui aussi `git status`.

## Ce qu'on attend

- git ignore `equipe.json` et `__pycache__` (et plus tard le dossier `cache/`).
- `equipe.json` n'est plus suivi par git, mais **le fichier reste sur ton disque**.
- Le tout est enregistré dans un commit, avec un message dans la convention du cours.

## Pour vérifier

```
pytest tests/test_issue_08.py
git status
```

## Besoin d'aide ?

<details><summary>Indice 1 — où chercher</summary>

Lance `git status` et `git ls-files` : que vois-tu ?
</details>

<details><summary>Indice 2 — quelle notion</summary>

La leçon « ignorer des fichiers » de la séance 7 : un fichier spécial à la racine du dépôt.
</details>

<details><summary>Indice 3 — l'idée</summary>

Un fichier déjà suivi par git n'est pas ignoré tant qu'on ne l'a pas retiré de l'index. Cherche l'option `--cached` de `git rm`.
</details>
