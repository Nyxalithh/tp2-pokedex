"""Pokédex en ligne de commande."""
import affichage
import analyse
import api
import equipe

AIDE = """Commandes :
  chercher <nom>   la fiche d'un Pokémon
  liste            les 20 premiers Pokémon
  tout             tous les Pokémon
  stat <nom>       la statistique dominante d'un Pokémon
  ajouter <nom>    ajoute un Pokémon à mon équipe
  equipe           affiche mon équipe
  quitter"""


def executer(commande, argument=""):
    """Exécute une commande et retourne le texte à afficher."""
    if commande == "chercher":
        pokemon = api.chercher_pokemon(argument)
        return affichage.fiche(pokemon)
    if commande == "liste":
        return affichage.liste(api.lister_pokemon())
    if commande == "tout":
        return affichage.liste(api.lister_tout())
    if commande == "stat":
        pokemon = api.chercher_pokemon(argument)
        nom_stat, valeur = analyse.stat_dominante(pokemon)
        return f"{nom_stat} : {valeur}"
    if commande == "ajouter":
        if equipe.ajouter(argument.strip().lower()):
            return "Ajouté à l'équipe."
        return "Impossible d'ajouter ce Pokémon."
    if commande == "equipe":
        return affichage.liste(equipe.charger_equipe())
    return "Commande inconnue.\n" + AIDE


def main():
    print(AIDE)
    while True:
        saisie = input("> ").strip()
        if saisie == "quitter":
            break
        morceaux = saisie.split(maxsplit=1)
        if not morceaux:
            continue
        argument = morceaux[1] if len(morceaux) > 1 else ""
        print(executer(morceaux[0], argument))


if __name__ == "__main__":
    main()
