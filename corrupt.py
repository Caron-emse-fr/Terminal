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


def placer_fenetre_active(x, y, largeur, hauteur):
    """Déplace la fenêtre actuellement au premier plan."""
    user32 = ctypes.WinDLL("user32")
    hwnd = user32.GetForegroundWindow()
    if hwnd:
        # 0x0040 = SWP_SHOWWINDOW
        user32.SetWindowPos(hwnd, 0, x, y, largeur, hauteur, 0x0040)


def mode_enfant(index_couleur, x, y, largeur, hauteur, vitesse_onde):
    """Exécuté dans chacun des 10 terminaux avec une vague sinusoïdale."""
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
    """Place les 10 fenêtres aléatoirement sur toute la surface de l'écran."""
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
    """Lance le mode principal ou enfant selon les arguments."""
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
