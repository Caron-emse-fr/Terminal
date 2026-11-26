import copy
import pytest
import main


@pytest.fixture(autouse=True)
def isoler_etat_jeu(monkeypatch):
    """
    Réinitialise le chemin, le système de fichiers et coupe le son
    avant chaque test pour que les tests ne s'influencent pas entre eux.
    """
    monkeypatch.setattr(main, "AUDIO_ACTIF", False)
    monkeypatch.setattr(main, "chemin_actuel", ["C:", "Users", "Damian"])
    monkeypatch.setattr(
        main,
        "SYSTEME_FICHIERS",
        copy.deepcopy({
            "C:": {
                "Users": {
                    "Damian": {
                        "Documents": {
                            "note.txt": {
                                "content": "Contenu de test",
                                "protected": False,
                            }
                        },
                        "secret.txt": {
                            "content": "Code secret : 1234",
                            "protected": True,
                            "password": "admin",
                        },
                    }
                }
            }
        }),
    )


def test_get_prompt():
    """Vérifie que le prompt affiche correctement le chemin Windows."""
    assert main.get_prompt() == "C:\\Users\\Damian> "


def test_obtenir_dossier_courant():
    """Vérifie que la navigation retourne le bon dictionnaire de dossier."""
    dossier = main.obtenir_dossier_courant()
    assert "Documents" in dossier
    assert "secret.txt" in dossier


def test_func_cd_valide_et_retour():
    """Vérifie le déplacement dans un sous-dossier puis le retour avec 'cd ..'."""
    main.func_cd(["Documents"])
    assert main.chemin_actuel == ["C:", "Users", "Damian", "Documents"]
    assert main.get_prompt() == "C:\\Users\\Damian\\Documents> "

    main.func_cd([".."])
    assert main.chemin_actuel == ["C:", "Users", "Damian"]


def test_func_cd_dossier_inexistant(capsys):
    """Vérifie que 'cd' vers un dossier inexistant ne change pas le chemin."""
    main.func_cd(["DossierImaginaire"])
    assert main.chemin_actuel == ["C:", "Users", "Damian"]

    sortie = capsys.readouterr().out
    assert "introuvable" in sortie


def test_func_read_fichier_simple(capsys):
    """Vérifie la lecture d'un fichier non protégé."""
    main.func_cd(["Documents"])
    main.func_read(["note.txt"])

    sortie = capsys.readouterr().out
    assert "Contenu de test" in sortie


def test_func_read_fichier_protege_bon_mdp(monkeypatch, capsys):
    """Vérifie l'accès et la déprotection d'un fichier avec le bon mot de passe."""
    # Simule la saisie de 'admin' au clavier lors de l'appel à input()
    monkeypatch.setattr("builtins.input", lambda _: "admin")

    main.func_read(["secret.txt"])
    sortie = capsys.readouterr().out
    assert "Code secret : 1234" in sortie

    # Vérifie que le fichier est bien déprotégé après la première lecture
    dossier = main.obtenir_dossier_courant()
    assert dossier["secret.txt"]["protected"] is False


def test_func_read_fichier_protege_mauvais_mdp(monkeypatch, capsys):
    """Vérifie le blocage si le mot de passe est faux."""
    monkeypatch.setattr("builtins.input", lambda _: "mauvais_mdp")

    main.func_read(["secret.txt"])
    sortie = capsys.readouterr().out
    assert "Mot de passe incorrect" in sortie
    assert "Code secret : 1234" not in sortie
