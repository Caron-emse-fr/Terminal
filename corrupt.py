"""
Module pour l'événement "Corrupt" dans le terminal COEUS. Lorsqu'il est déclenché, il ouvre 10 fenêtres de terminal avec des animations colorées et des messages "RUN" qui se déplacent de manière sinusoïdale à l'écran.
"""
# Imports
import ctypes
import math
import os
import random
import subprocess
import sys
import time
import UTIL

# 10 couleurs ANSI distinctes
COULEURS = [
    "\033[94m",  # Bleu
    "\033[93m",  # Jaune
    "\033[91m",  # Rouge
    "\033[95m",  # Magenta
    "\033[92m",  # Vert
    "\033[96m",  # Cyan
    "\033[33m",  # Orange / Jaune foncé
    "\033[35m",  # Violet
    "\033[32m",  # Vert foncé
    "\033[97m",  # Blanc brillant
]
RESET = "\033[0m"


# Programme
def placer_fenetre_active(x, y, largeur, hauteur):
    """Déplace et redimensionne la fenêtre actuellement au premier plan.

    Args:
        x: Position horizontale du coin supérieur gauche, en pixels.
        y: Position verticale du coin supérieur gauche, en pixels.
        largeur: Largeur souhaitée de la fenêtre, en pixels.
        hauteur: Hauteur souhaitée de la fenêtre, en pixels.

    Returns:
        None: Cette fonction modifie directement la position de la fenêtre.
    """
    user32 = ctypes.WinDLL("user32")
    hwnd = user32.GetForegroundWindow()
    if hwnd:
        # 0x0040 = SWP_SHOWWINDOW
        user32.SetWindowPos(hwnd, 0, x, y, largeur, hauteur, 0x0040)


def mode_enfant(index_couleur, x, y, largeur, hauteur, vitesse_onde):
    """Affiche en continu une animation sinusoïdale dans un terminal enfant.

    Args:
        index_couleur: Index de la couleur à utiliser dans ``COULEURS``.
        x: Position horizontale de la fenêtre, en pixels.
        y: Position verticale de la fenêtre, en pixels.
        largeur: Largeur de la fenêtre, en pixels.
        hauteur: Hauteur de la fenêtre, en pixels.
        vitesse_onde: Incrément appliqué à l'angle de l'animation à chaque
            image.

    Returns:
        None: L'animation s'exécute jusqu'à une interruption clavier.
    """
    os.system("")  # Active les couleurs ANSI
    ctypes.windll.kernel32.SetConsoleTitleW("RUNRUNRUNRUNRUNRUNRUNRUNRUNRUNRUNRUNRUNRUNRUNRUNRUNRUNRUNRUNRUNRUNRUNRUNRUN")
    time.sleep(0.25)
    placer_fenetre_active(x, y, largeur, hauteur)

    code_couleur = COULEURS[index_couleur % len(COULEURS)]
    angle = random.uniform(0, 6.28)  # Point de départ aléatoire dans la courbe
    amplitude = 20  # Largeur maximale du décalage (en nombre d'espaces)

    try:
        while True:
            # Calcul de la position horizontale (entre 0 et 2 * amplitude)
            decalage = int((math.sin(angle) + 1) * amplitude)
            espaces = " " * decalage

            print(f"{espaces}{code_couleur}RUN{RESET}")

            angle += vitesse_onde
            time.sleep(0.04)
    except KeyboardInterrupt:
        pass


def mode_principal():
    """Lance dix terminaux enfants répartis aléatoirement sur l'écran.

    Returns:
        None: Les processus enfants sont lancés et le checkpoint est marqué
        comme déclenché.
    """
    user32 = ctypes.WinDLL("user32")
    ecran_w = user32.GetSystemMetrics(0)
    ecran_h = user32.GetSystemMetrics(1)

    # Taille des fenêtres (un peu plus compactes pour bien voir la dispersion)
    win_w = int(ecran_w * 0.30)
    win_h = int(ecran_h * 0.45)

    # Marges de sécurité pour que les fenêtres ne sortent jamais de l'écran
    max_x = max(0, ecran_w - win_w)
    max_y = max(0, ecran_h - win_h - 40)  # -40px pour la barre des tâches

    script_path = os.path.abspath(__file__)

    for i in range(10):
        x = random.randint(0, max_x)
        y = random.randint(0, max_y)
        # Chaque fenêtre a une fréquence d'onde légèrement différente
        vitesse_onde = round(random.uniform(0.15, 0.35), 2)

        subprocess.Popen(
            [
                sys.executable,
                script_path,
                str(i),
                str(x),
                str(y),
                str(win_w),
                str(win_h),
                str(vitesse_onde),
            ],
            creationflags=subprocess.CREATE_NEW_CONSOLE,
        )
        time.sleep(0.35)
    UTIL.checkpoint["Asteria"]["happened"] = True


def lancer():
    """Lance le mode enfant si les paramètres correspondants sont fournis.

    Sans les six paramètres attendus par le mode enfant, lance le mode
    principal.

    Returns:
        None: Le mode sélectionné est exécuté sans valeur de retour.
    """
    if len(sys.argv) == 7:
        _, arg_idx, arg_x, arg_y, arg_w, arg_h, arg_vitesse = sys.argv
        mode_enfant(
            int(arg_idx),
            int(arg_x),
            int(arg_y),
            int(arg_w),
            int(arg_h),
            float(arg_vitesse),
        )
    else:
        mode_principal()


if __name__ == "__main__":
    lancer()
