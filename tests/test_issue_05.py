"""Issue 5 : la statistique dominante."""
import analyse
import main


def test_pikachu_est_rapide(donnee):
    assert analyse.stat_dominante(donnee("pikachu")) == ("speed", 90)


def test_dracaufeu_est_special(donnee):
    assert analyse.stat_dominante(donnee("charizard")) == ("special-attack", 109)


def test_egalite_premiere_dans_l_ordre_de_l_api(donnee):
    # Bulbizarre : special-attack et special-defense valent 65.
    assert analyse.stat_dominante(donnee("bulbasaur")) == ("special-attack", 65)


def test_commande_stat():
    assert main.executer("stat", "pikachu") == "speed : 90"
