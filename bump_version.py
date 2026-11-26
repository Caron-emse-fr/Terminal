"""
Module pour incrémenter automatiquement la version de l'application dans le fichier UTIL.py à chaque commit (implementé dans .pre-commit-config.yaml).
"""
# Imports
import re
from pathlib import Path

# Programme
fichier = Path("UTIL.py")
contenu = fichier.read_text(encoding="utf-8")


def incrementer(match):
    """Incrémente la composante de correctif d'une version ``majeure.mineure.patch``.

    Args:
        match: Correspondance produite par l'expression régulière; ses groupes
            contiennent le préfixe de l'affectation et les trois composantes
            numériques de la version.

    Returns:
        str: Texte de remplacement contenant le préfixe et la version avec
        son numéro de correctif incrémenté.
    """
    prefixe, majeur, mineur, patch = match.groups()
    nouvelle_version = f"{majeur}.{mineur}.{int(patch) + 1}"
    print(f"Version mise à jour automatiquement : {majeur}.{mineur}.{patch} -> {nouvelle_version}")
    return f'{prefixe}{nouvelle_version}"'


nouveau_contenu, nb_modifs = re.subn(
    r'(APP_VERSION\s*=\s*")(\d+)\.(\d+)\.(\d+)"',
    incrementer,
    contenu,
    count=1
)


if nb_modifs > 0:
    fichier.write_text(nouveau_contenu, encoding="utf-8")
