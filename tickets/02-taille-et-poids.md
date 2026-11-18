titre: La fiche de Pikachu affiche une taille de 4 m et un poids de 60 kg
labels: facile

## Ce qui se passe

Dans la fiche d'un Pokémon, la taille et le poids sont absurdes : Pikachu fait « 4 m » et pèse « 60 kg », comme un ours.

## Pour reproduire

```
python main.py
> chercher pikachu
```

## Ce qu'on attend

Pikachu mesure **0.4 m** et pèse **6.0 kg**. La documentation de PokéAPI précise que la taille est donnée en décimètres et le poids en hectogrammes.

## Pour vérifier

```
pytest tests/test_issue_02.py
```

## Besoin d'aide ?

<details><summary>Indice 1 — où chercher</summary>

Dans `affichage.py`, la fonction qui construit la fiche.
</details>

<details><summary>Indice 2 — quelle notion</summary>

Une conversion d'unités, donc une opération arithmétique. Attention à ce que donne la division `/` en Python.
</details>

<details><summary>Indice 3 — l'idée</summary>

1 mètre = 10 décimètres. 1 kilo = 10 hectogrammes.
</details>
