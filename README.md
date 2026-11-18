# TP2 — Hôpital de code : le Pokédex

Tu viens d'hériter d'un petit programme Python qui interroge **PokéAPI**, un service web gratuit qui décrit les Pokémon en JSON. Il a été écrit un peu vite : il contient des bugs et il lui manque des fonctionnalités. **Douze tickets** (les « issues ») les décrivent. Ton travail est de les trouver dans le code, de les corriger, et de raconter ce que tu fais dans l'historique git.

Ce TP réunit tout le cours : Python, dictionnaires et JSON, requêtes à une API, et git.

## 1. Mise en place

1. **Fork** ce dépôt sur ton compte GitHub (bouton *Fork*), puis **clone ton fork** (pas le dépôt du professeur) :
   ```
   git clone https://github.com/TON-PSEUDO/tp2-pokedex.git
   cd tp2-pokedex
   ```
2. Installe les dépendances :
   ```
   pip install -r requirements.txt
   ```
3. Lance le programme et essaie quelques commandes (`chercher pikachu`, `liste`, `equipe`…) :
   ```
   python main.py
   ```
4. Lance les tests. **Beaucoup échouent, c'est normal** : chaque test qui échoue correspond à un problème à résoudre.
   ```
   pytest
   ```
5. Crée les issues dans ton fork. Cela demande la CLI GitHub (`gh auth login` une fois). Sans `gh`, copie à la main le contenu de chaque fichier de `tickets/` dans l'onglet *Issues* de ton fork.
   ```
   python creer_issues.py
   ```

## 2. Comment travailler

Chaque issue se traite de la même façon :

1. **Reproduis** le problème avec la commande donnée dans l'issue.
2. **Localise** : lis le message d'erreur, lis le code, ajoute des `print` si tu en as besoin.
3. **Fais une hypothèse**, corrige, puis relance le test indiqué dans l'issue.
4. **Commite** avec un message au format du cours : `fix: ...` pour un bug, `feat: ...` pour une fonctionnalité.

Tu peux les traiter dans l'ordre que tu veux. Les issues 1 à 8 sont indépendantes : si tu bloques sur l'une, passe à la suivante. Les **issues 9 à 12 sont des bonus** : ce sont les plus difficiles, et elles n'ont presque pas de pistes dans les tests.

Les tests **n'appellent jamais le vrai réseau** : ils utilisent les réponses enregistrées dans `donnees/`. Ne modifie pas `tests/conftest.py`.

### Besoin d'aide ?

Chaque issue contient trois indices repliés, de plus en plus précis. Ouvre-les **dans l'ordre**, et seulement si tu es vraiment bloqué. Indique dans ta pull request les indices que tu as ouverts : cela ne te pénalise que s'il y en a beaucoup, et on aime la franchise.

## 3. Les bonus

- **Issues 9 à 12** : gestion des erreurs, pagination, cache, refactorisation.
- **Bonus « une branche par issue »** : chaque issue est résolue dans **sa propre branche** (`fix/1-casse-du-nom`, `feat/5-stat-dominante`…), fusionnée par une **pull request dans ton propre fork** (change le *base repository* sur ton fork, pour ne pas ouvrir de pull request chez le professeur) qui contient `Closes #n` pour fermer l'issue. Plusieurs issues touchent aux mêmes fonctions : tu rencontreras des **conflits de fusion**. C'est normal et voulu, tu sais les résoudre.
- **Bonus « mes tests »** : dans `tests/test_mes_tests.py`, écris pour chaque bug corrigé un test qui vérifie un cas que les tests fournis ne couvrent pas. Montre dans l'historique qu'il échouait avant la correction (un commit `test:` puis un commit `fix:`).

## 4. Ce que tu rends

Le lien vers **ton fork**. Le professeur lira :
- le résultat de `pytest` ;
- ton historique git (`git log`) : taille et clarté des commits, messages au bon format ;
- tes issues et pull requests si tu as fait le bonus branches.

Tu pourras être interrogé à l'oral sur une de tes corrections, choisie au hasard.

## 5. Pas de mots de passe, pas de données personnelles

Ton fork est public. N'y mets jamais de mot de passe, de nom réel ou de photo.

## Le projet en un coup d'œil

| Fichier | Rôle |
|---|---|
| `main.py` | le menu et les commandes |
| `api.py` | les requêtes vers PokéAPI |
| `affichage.py` | la mise en forme du texte affiché |
| `analyse.py` | les calculs sur les statistiques |
| `equipe.py` | l'équipe du joueur, sauvegardée dans `equipe.json` |
| `donnees/` | des réponses de l'API enregistrées, utilisées par les tests |
| `tickets/` | le texte des issues |
