"""Crée les 12 issues du TP dans TON fork, à partir du dossier tickets/.

Usage :
    python creer_issues.py             crée les issues
    python creer_issues.py --dry-run   montre ce qui serait créé, sans rien faire

Prérequis : la CLI GitHub (`gh`) installée et connectée (`gh auth login`).
Pas de `gh` ? Ouvre chaque fichier de tickets/ et copie-le à la main dans
l'onglet « Issues » de ton fork (le titre en premier, le reste dans la description).
"""
import json
import re
import subprocess
import sys
from pathlib import Path

DOSSIER = Path(__file__).parent / "tickets"
COULEURS = {"facile": "2DA44E", "moyen": "E8A317", "bonus": "8250DF"}


def executer(*commande):
    """Lance une commande et retourne sa sortie (arrête le script si elle échoue)."""
    resultat = subprocess.run(
        commande, capture_output=True, text=True, encoding="utf-8"
    )
    if resultat.returncode != 0:
        sys.exit(f"Erreur avec « {' '.join(commande[:3])} » :\n{resultat.stderr}")
    return resultat.stdout


def lire_ticket(fichier):
    """Retourne (titre, labels, corps) d'un fichier de ticket."""
    lignes = fichier.read_text(encoding="utf-8").splitlines()
    titre = lignes[0].removeprefix("titre:").strip()
    labels = lignes[1].removeprefix("labels:").strip()
    corps = "\n".join(lignes[2:]).strip()
    return titre, labels, corps


def depot_courant():
    """Retourne 'proprietaire/depot' d'après le remote origin."""
    adresse = executer("git", "remote", "get-url", "origin").strip()
    trouve = re.search(r"github\.com[:/]([^/]+)/([^/]+?)(?:\.git)?$", adresse)
    if not trouve:
        sys.exit(f"Impossible de lire l'adresse du dépôt : {adresse}")
    return f"{trouve.group(1)}/{trouve.group(2)}"


def verifier_le_fork(depot):
    infos = json.loads(executer("gh", "repo", "view", depot, "--json", "isFork"))
    if not infos["isFork"]:
        sys.exit("Ce dépôt n'est pas un fork : fais d'abord un fork sur GitHub, puis clone TON fork.")
    deja = json.loads(
        executer("gh", "issue", "list", "--repo", depot, "--state", "all", "--json", "number")
    )
    if deja:
        sys.exit("Ce fork a déjà des issues : rien n'a été créé, pour éviter les doublons.")


def main():
    # La console Windows n'affiche pas toujours les accents sans cette ligne.
    sys.stdout.reconfigure(encoding="utf-8")
    a_blanc = "--dry-run" in sys.argv
    tickets = sorted(DOSSIER.glob("*.md"))
    if a_blanc:
        for fichier in tickets:
            titre, labels, _ = lire_ticket(fichier)
            print(f"[{labels}] {titre}")
        print(f"\n{len(tickets)} issues seraient créées (mode --dry-run : rien n'a été fait).")
        return

    depot = depot_courant()
    verifier_le_fork(depot)
    # Les forks n'ont pas les issues activées par défaut.
    executer("gh", "repo", "edit", depot, "--enable-issues")
    for nom, couleur in COULEURS.items():
        executer("gh", "label", "create", nom, "--color", couleur, "--force", "--repo", depot)
    # Les issues se créent dans l'ordre : la première reçoit le numéro #1, etc.
    for fichier in tickets:
        titre, labels, corps = lire_ticket(fichier)
        adresse = executer(
            "gh", "issue", "create", "--repo", depot,
            "--title", titre, "--body", corps, "--label", labels,
        ).strip()
        print(adresse)
    print(f"\n{len(tickets)} issues créées dans {depot}.")


if __name__ == "__main__":
    main()
