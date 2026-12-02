"""L'équipe de Pokémon du joueur, sauvegardée dans equipe.json."""
import json

FICHIER = "equipe.json"
TAILLE_MAX = 6


def charger_equipe():
    """Retourne la liste des noms de l'équipe."""
    with open(FICHIER, encoding="utf-8") as f:
        return json.load(f)


def sauvegarder_equipe(equipe):
    """Écrit la liste des noms dans le fichier."""
    with open(FICHIER, "w", encoding="utf-8") as f:
        json.dump(equipe, f)


def peut_ajouter(equipe, nom):
    """Dit si on a le droit d'ajouter ce Pokémon à l'équipe."""
    return len(equipe) <= TAILLE_MAX


def ajouter(nom):
    """Ajoute un Pokémon à l'équipe. Retourne True si c'est fait, False sinon."""
    
    equipe = charger_equipe()

    if not peut_ajouter(equipe, nom):
        return False
    equipe.append(nom)
    sauvegarder_equipe(equipe)
    return True
