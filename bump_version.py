import re
from pathlib import Path

fichier = Path("UTIL.py")
contenu = fichier.read_text(encoding="utf-8")


def incrementer(match):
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
