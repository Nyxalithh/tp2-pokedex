"""Issue 2 : taille et poids."""
import affichage


def test_taille_en_metres(donnee):
    texte = affichage.fiche(donnee("pikachu"))
    assert "0.4 m" in texte


def test_poids_en_kilos(donnee):
    texte = affichage.fiche(donnee("pikachu"))
    assert "6.0 kg" in texte
