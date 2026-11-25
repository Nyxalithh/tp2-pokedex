"""Mise en forme du texte affiché à l'écran."""


def fiche(pokemon):
    """Retourne le texte de la fiche d'un Pokémon."""
    texte = "=== " + pokemon["name"].capitalize() + " (#" + str(pokemon["id"]) + ") ===\n"
    types = []
    for i in range(len(pokemon["types"])):
        types.append(pokemon["types"][i]["type"]["name"])
    texte += "Types  : " + ", ".join(types) + "\n"
    texte += "Taille : " + str(pokemon["height"]) + " m\n"
    texte += "Poids  : " + str(pokemon["weight"]) + " kg\n"
    texte += "Statistiques :\n"
    stats = {}
    for s in pokemon["stats"]:
        stats[s["stat"]["name"]] = s["base_stat"]
    barre = "#" * (stats["hp"] // 10)
    texte += "  " + "hp".ljust(18) + str(stats["hp"]).rjust(3) + " " + barre + "\n"
    barre = "#" * (stats["attack"] // 10)
    texte += "  " + "attack".ljust(18) + str(stats["attack"]).rjust(3) + " " + barre + "\n"
    barre = "#" * (stats["defense"] // 10)
    texte += "  " + "defense".ljust(18) + str(stats["defense"]).rjust(3) + " " + barre + "\n"
    barre = "#" * (stats["special-attack"] // 10)
    texte += "  " + "special-attack".ljust(18) + str(stats["special-attack"]).rjust(3) + " " + barre + "\n"
    barre = "#" * (stats["special-defense"] // 10)
    texte += "  " + "special-defense".ljust(18) + str(stats["special-defense"]).rjust(3) + " " + barre + "\n"
    barre = "#" * (stats["speed"] // 10)
    texte += "  " + "speed".ljust(18) + str(stats["speed"]).rjust(3) + " " + barre + "\n"
    return texte


def liste(noms):
    """Retourne une liste numérotée : une ligne par nom."""
    lignes = []
    for i in range(0, len(noms)):
        lignes.append(f"{i+1}. {noms[i]}")
    return "\n".join(lignes)
