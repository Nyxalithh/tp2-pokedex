"""Issue 8 : ce que git doit ignorer."""
import subprocess
from pathlib import Path

RACINE = Path(__file__).parent.parent


def git(*arguments):
    return subprocess.run(
        ["git", *arguments], cwd=RACINE, capture_output=True, text=True
    )


def test_equipe_json_n_est_plus_suivi():
    suivis = git("ls-files").stdout.split()
    assert "equipe.json" not in suivis, "equipe.json est encore suivi par git"


def test_equipe_json_est_ignore():
    assert git("check-ignore", "-q", "equipe.json").returncode == 0


def test_pycache_est_ignore():
    assert git("check-ignore", "-q", "__pycache__/x.pyc").returncode == 0


def test_equipe_json_existe_toujours_sur_le_disque():
    assert (RACINE / "equipe.json").exists(), "git rm --cached garde le fichier"
