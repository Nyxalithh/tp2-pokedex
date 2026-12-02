"""Calculs sur les statistiques d'un Pokémon."""


def stat_dominante(pokemon):
    nom = ""
    valeur_max = pokemon["stats"][0]["base_stat"]
    identation = 0

    for i in range(len(pokemon["stats"])):
        #print(f"valeur = {pokemon["stats"][i]["base_stat"]}")
        valeur = pokemon["stats"][i]["base_stat"]
        if valeur > valeur_max:
            valeur_max = valeur
            identation = i
    

    return pokemon["stats"][identation]["stat"]["name"], pokemon["stats"][identation]["base_stat"]


