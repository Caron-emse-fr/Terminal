"""
Module principal du jeu narratif COEUS Terminal.

Gère l'interface en ligne de commande rétro, la synthèse audio des années 90,
la navigation dans le système de fichiers virtuel et les commandes utilisateur.
"""
# Imports
import time
import random
import os
import UTIL
import math
import array
import folders
import traceback
import signal
os.environ['PYGAME_HIDE_SUPPORT_PROMPT'] = '1'
import pygame

os.system("")
print("\033]0;COEUS Terminal v3.1\007", end="", flush=True)

signal.signal(signal.SIGINT, signal.SIG_IGN)  # Ignore Ctrl+C

AUDIO_ACTIF = True

# Audio


def creer_son_pc_90s(frequence=125, duree_sec=0.075, volume=0.35):
    """
    Génère un son grave, très étouffé et chaud façon haut-parleur interne
    de vieux PC des années 90-2000.
    Crée un standard pour les sons du terminal.

    Args:
        frequence: Fréquence initiale du son, en hertz.
        duree_sec: Durée du son, en secondes.
        volume: Niveau de volume appliqué au signal généré.

    Returns:
        pygame.mixer.Sound: Son généré à partir du signal audio synthétisé.
    """
    sample_rate = 44100
    n_samples = int(sample_rate * duree_sec)
    buf = array.array("h")

    # Deux étages de filtrage passe-bas pour un son bien sourd ("derrière un boîtier")
    filtre_1 = 0.0
    filtre_2 = 0.0
    phase = 0.0

    for x in range(n_samples):
        t = x / n_samples

        # 1. Enveloppe douce : attaque feutrée (12%) et relâchement rond (zéro clic)
        if t < 0.12:
            enveloppe = (t / 0.12) ** 1.5
        else:
            enveloppe = (1.0 - (t - 0.12) / 0.88) ** 2.2

        # 2. Légère chute de fréquence (pitch drop) : donne l'effet "doum" sourd
        freq_actuelle = frequence * (1.0 - 0.18 * t)
        phase += 2 * math.pi * freq_actuelle / sample_rate

        # 3. Onde hybride (sinus + onde carrée douce façon vieux PC speaker)
        sinus = math.sin(phase)
        carre_doux = math.tanh(2.5 * sinus)  # Onde carrée arrondie sans agressivité

        # 4. Double filtre passe-bas très prononcé (étouffe complètement les aigus)
        filtre_1 = 0.92 * filtre_1 + 0.05 * carre_doux
        filtre_2 = 0.90 * filtre_2 + 0.10 * filtre_1

        # 5. Micro-quantification Lo-Fi (effet DAC années 90)
        signal_lofi = round(filtre_2 * 32) / 32

        valeur = int(32767 * volume * enveloppe * signal_lofi * 2.2)
        # Sécurité anti-saturation
        valeur = max(-32767, min(32767, valeur))
        buf.append(valeur)

    return pygame.mixer.Sound(buffer=buf)


# Couleurs
VERT = UTIL.VERT
ROUGE = UTIL.ROUGE
JAUNE = UTIL.JAUNE
BLANC = UTIL.BLANC
VERT_FONCE = UTIL.VERT_FONCE
ROUGE_FONCE = UTIL.ROUGE_FONCE
JAUNE_FONCE = UTIL.JAUNE_FONCE

# Sons


def init_audio():
    """Initialise le mixer pygame uniquement s'il ne l'est pas déjà.

    Returns:
        None: Met à jour ``AUDIO_ACTIF`` en cas d'échec d'initialisation.
    """
    global AUDIO_ACTIF
    try:
        if not pygame.mixer.get_init():
            pygame.mixer.init(frequency=44100, size=-16, channels=1, buffer=512)
    except pygame.error as e:
        print(f"Erreur lors de l'initialisation du son: {e}")
        UTIL.log_erreur(f"Erreur lors de l'initialisation du son: {e}")
        AUDIO_ACTIF = False


def assembler_jingle(liste_notes):
    """Assemble plusieurs sons synthétisés en un seul jingle pygame.

    Args:
        liste_notes: Séquence de triplets ``(fréquence, durée, volume)``,
            un triplet par note du jingle.

    Returns:
        pygame.mixer.Sound | None: Jingle assemblé, ou ``None`` si l'audio
        n'est pas actif.
    """
    init_audio()
    if not AUDIO_ACTIF:
        return None  # Retourne None si l'audio n'est pas actif
    raw_total = bytearray()
    for freq, duree, vol in liste_notes:
        son = creer_son_pc_90s(frequence=freq, duree_sec=duree, volume=vol)
        raw_total.extend(son.get_raw())
    return pygame.mixer.Sound(buffer=bytes(raw_total))


def jouer_son(son):
    """Joue un son pygame lorsque l'audio est actif.

    Args:
        son: Son pygame à jouer, ou ``None`` auquel cas rien n'est joué.

    Returns:
        None: La lecture est déclenchée sans attendre sa fin.
    """
    if AUDIO_ACTIF and son is not None:
        son.play()


# Pré-génération des jingles
SON_SUCCES = assembler_jingle([
    (145, 0.09, 0.25),  # Note 1 : courte et grave
    (215, 0.18, 0.25),  # Note 2 : plus haute et posée ("doum-DOUM !")
])

SON_ECHEC = assembler_jingle([
    (130, 0.12, 0.25),  # Note 1 : grave
    (85, 0.25, 0.15),  # Note 2 : très sourde et basse ("doum-boum...")
])
SON_ENTRANCE = assembler_jingle([
    (110, 0.16, 0.40),  # Note 1 : La grave (mise sous tension)
    (138, 0.16, 0.42),  # Note 2 : Do#
    (165, 0.16, 0.45),  # Note 3 : Mi
    (220, 0.41, 0.48),  # Note 4 : La à l'octave, plus longue ("BOUUUM...")
    (1, 1, 0.0),  # Pause
    (290, 0.21, 0.50),
])
SON_QUIT = assembler_jingle([
    (230, 2.5, 0.15),
    (150, 1.3, 0.15),
    (80, 1.5, 0.15),
])

SON_PRINT = assembler_jingle([
    (55, 0.05, 0.15),
])
SON_EVIL = assembler_jingle([
    (55, 2.0, 0.15),
])

# Systeme Fichier (placé avant l'affichage pour que get_prompt() fonctionne dès le début)

SYSTEME_FICHIERS = folders.SYSTEME_FICHIERS

chemin_actuel = ["C:", "Users", "Damian"]

# Fonctions outil


def slow_print(text, delay=0.04, frequence=55):
    """Affiche un texte caractère par caractère avec un délai et un son.

    Args:
        text: Texte à afficher.
        delay: Pause en secondes entre les caractères.
        frequence: Fréquence de base, en hertz, des sons d'accompagnement.

    Returns:
        None: Le texte est écrit directement dans le terminal.
    """
    if AUDIO_ACTIF:
        init_audio()
        # Légères variations graves pour imiter l'électronique analogique instable
        sons = [
            creer_son_pc_90s(
                frequence=frequence * f, duree_sec=delay * 2, volume=0.05
            )
            for f in (0.94, 0.98, 1.02, 1.05)
        ]

    compteur = 0
    for char in text:
        print(char, end="", flush=True)

        if char not in (" ", "\n", "\t"):
            if compteur % 3 == 0:
                jouer_son(random.choice(sons))
        compteur += 1

        time.sleep(delay)

    time.sleep(delay * 2)


def obtenir_dossier_courant():
    """Récupère le dossier virtuel désigné par ``chemin_actuel``.

    Returns:
        dict: Contenu du dossier courant dans ``SYSTEME_FICHIERS``.
    """
    dossier = SYSTEME_FICHIERS
    for etape in chemin_actuel:
        dossier = dossier[etape]
    return dossier


def get_prompt():
    """Génère l'invite correspondant au chemin virtuel courant.

    Returns:
        str: Chemin courant suivi du marqueur ``"> "``.
    """
    return "\\".join(chemin_actuel) + "> "


# Fonctions terminal

def func_help(args):
    """FONCTION IN GAME : Affiche l'aide des commandes du terminal.

    Args:
        args: Arguments supplémentaires de la commande, ignorés.

    Returns:
        None: L'aide est affichée directement dans le terminal.
    """
    UTIL.log_info("Commande 'help' exécutée.")
    luck = random.randint(1, 100)
    if luck == 42:
        jouer_son(SON_EVIL)
        print(f"{ROUGE_FONCE}Il est encore temps de {ROUGE}quitter{VERT}")
    else:
        jouer_son(SON_SUCCES)
        print("""Aide :
        - help          : Affiche cette aide
        - ls           : Liste les fichiers et dossiers
        - cd <dossier>  : Change de dossier (ou 'cd ..' pour revenir)
        - read <fichier>: Lit le contenu d'un fichier
        - ver           : Affiche la version du système
        - quit          : Quitte le terminal
        """)


def func_quit(args):
    """FONCTION IN GAME : Demande confirmation avant de quitter le terminal.

    Args:
        args: Arguments supplémentaires de la commande, ignorés.

    Returns:
        None: La fonction quitte le processus si l'utilisateur confirme;
        sinon, elle reprend le terminal.
    """
    UTIL.log_info("Commande 'quit' exécutée.")
    jouer_son(SON_PRINT)
    print(f"{JAUNE}Voulez-vous vraiment quitter le terminal ? (y/n) {VERT}", end="")
    reponse = input().strip().lower()
    if reponse == "y":
        print(f"{ROUGE_FONCE}Sortie du terminal...{BLANC}")
        jouer_son(SON_QUIT)
        UTIL.log_debug("Sortie du terminal par l'utilisateur.")
        time.sleep(4)
        pygame.mixer.quit()
        exit(0)
    else:
        print(f"{ROUGE_FONCE}Annulation de la sortie...{VERT}")
        jouer_son(SON_ECHEC)
        UTIL.log_debug("Sortie du terminal annulée par l'utilisateur.")


def func_ver(args):
    """FONCTION IN GAME : Affiche les informations de version du système.

    Args:
        args: Arguments supplémentaires de la commande, ignorés.

    Returns:
        None: Les informations sont affichées directement dans le terminal.
    """
    UTIL.log_info("Commande 'ver' exécutée.")
    jouer_son(SON_SUCCES)
    print("""
    Bios version 4.02
    Kernel type : COEUS v.3.1
    Kernel build : 2003-11-26
    Proprietary software - All rights reserved
    Copyright (c) 1998-2003 Titanus Corporation.
    """)


def func_ls(args):
    """FONCTION IN GAME : Affiche les fichiers et dossiers visibles du dossier courant.

    Args:
        args: Arguments supplémentaires de la commande, ignorés.

    Returns:
        None: Le contenu du dossier est affiché directement dans le terminal.
    """
    UTIL.log_info("Commande 'ls' exécutée.")
    jouer_son(SON_SUCCES)
    dossier = obtenir_dossier_courant()
    print(f"\n Répertoire de {'\\'.join(chemin_actuel)}\n")
    for nom, contenu in dossier.items():
        if isinstance(contenu, dict) and contenu.get("hidden", False):
            continue  # Ignore les dossiers cachés
        if nom == "hidden":
            continue  # Ignore le dossier "Hidden"
        if "content" not in contenu:
            print(f"  <DIR>          {nom}")
        else:
            print(f"                 {nom}")
    print("")


def func_cd(args):
    """FONCTION IN GAME : Change le répertoire virtuel courant.

    Args:
        args: Arguments de la commande; le premier élément est le nom du
            dossier cible ou ``".."`` pour remonter d'un niveau.

    Returns:
        None: Met à jour ``chemin_actuel`` ou affiche un message d'erreur.
    """
    UTIL.log_info(f"Commande 'cd' exécutée avec les arguments : {args}")
    if not args:
        jouer_son(SON_PRINT)
        print(f"{JAUNE}Usage : cd <dossier> ou cd ..{VERT}")
        return

    cible = args[0]
    if cible == "..":
        if len(chemin_actuel) > 1:
            chemin_actuel.pop()
            jouer_son(SON_SUCCES)
            UTIL.log_debug(f"Changement de répertoire vers : {'\\'.join(chemin_actuel)}")
    else:
        dossier = obtenir_dossier_courant()
        if cible in dossier and "content" not in dossier[cible]:
            chemin_actuel.append(cible)
            jouer_son(SON_SUCCES)
            if cible in UTIL.checkpoint.keys() and UTIL.checkpoint[cible]["type"] == "dossier" and not UTIL.checkpoint[cible]["happened"]:
                UTIL.checkpoint[cible]["event"]()
            UTIL.log_debug(f"Changement de répertoire vers : {'\\'.join(chemin_actuel)}")
        else:
            print(f"{ROUGE}Le chemin spécifié '{cible}' est introuvable.{VERT}")
            UTIL.log_warning(f"Commande 'cd' échouée : le chemin '{cible}' est introuvable dans {'\\'.join(chemin_actuel)}")
            jouer_son(SON_ECHEC)


def func_read(args):
    """FONCTION IN GAME : Affiche le contenu d'un fichier du dossier virtuel courant.

    Args:
        args: Arguments de la commande; le premier élément est le nom du
            fichier à lire.

    Returns:
        None: Le contenu, une demande de mot de passe ou un message d'erreur
        est affiché directement dans le terminal.
    """
    UTIL.log_info(f"Commande 'read' exécutée avec les arguments : {args}")
    if not args:
        print(f"{JAUNE}Usage : read <fichier>{VERT}")
        return

    nom_fichier = args[0]
    dossier = obtenir_dossier_courant()

    if nom_fichier in dossier:
        if isinstance(dossier[nom_fichier], dict) and "content" in dossier[nom_fichier]:
            donnees = dossier[nom_fichier]
            contenu = donnees["content"]
            est_protege = donnees["protected"]
            if est_protege and "password" not in donnees:
                est_protege = False
            if not est_protege:
                jouer_son(SON_SUCCES)
                print(f"\n--- {nom_fichier} ---")
                print(contenu)
                print("-" * (len(nom_fichier) + 8) + "\n")
            else:
                bon_mdp = donnees["password"]
                jouer_son(SON_PRINT)
                mot_de_passe = input(f"{JAUNE}Ce fichier est protégé. Veuillez entrer le mot de passe : {VERT}").strip()

                if mot_de_passe == bon_mdp:
                    jouer_son(SON_SUCCES)
                    print(f"\n--- {nom_fichier} ---")
                    print(contenu)
                    print("-" * (len(nom_fichier) + 8) + "\n")
                    donnees["protected"] = False  # Déprotéger le fichier après lecture
                    dossier[nom_fichier] = donnees
                else:
                    UTIL.log_warning(f"Mot de passe incorrect pour le fichier '{nom_fichier}', mot de passe entré : {mot_de_passe}.")
                    print(f"{ROUGE}Mot de passe incorrect. Accès refusé.{VERT}")
                    jouer_son(SON_ECHEC)
        else:
            print(f"{ROUGE} '{nom_fichier}' n'est pas un fichier lisible.{VERT}")
            UTIL.log_warning(f"Commande 'read' échouée : le fichier '{nom_fichier}' n'est pas un fichier lisible.")
            jouer_son(SON_ECHEC)
    else:
        print(f"{ROUGE}Impossible de lire le fichier '{nom_fichier}'.{VERT}")
        UTIL.log_warning(f"Commande 'read' échouée : le fichier '{nom_fichier}' est introuvable dans {'\\'.join(chemin_actuel)}.")
        jouer_son(SON_ECHEC)


COMMANDS = {
    "help": func_help,
    "quit": func_quit,
    "ver": func_ver,
    "ls": func_ls,
    "cd": func_cd,
    "read": func_read
}

# Affichage dans le terminal


def terminal_formating(art):
    """Présente l'écran de démarrage du terminal.

    Args:
        art: Illustration ASCII affichée pendant l'initialisation.

    Returns:
        None: La séquence de démarrage est affichée et jouée directement.
    """
    jouer_son(SON_ENTRANCE)
    time.sleep(1)
    print(f"{VERT}BIOS v4.02 - Initialisation de la mémoire...", flush=True)
    time.sleep(0.8)
    print("Chargement du noyau COEUS", end="", flush=True)
    time.sleep(random.uniform(0.3, 0.7))
    print(".", end="", flush=True)
    jouer_son(SON_PRINT)
    time.sleep(random.uniform(0.3, 1.0))
    print(".", end="", flush=True)
    jouer_son(SON_PRINT)
    time.sleep(random.uniform(0.3, 1.0))
    print(".", end="", flush=True)
    jouer_son(SON_PRINT)
    time.sleep(random.uniform(0.3, 0.7))
    jouer_son(SON_PRINT)
    print(" [OK]", flush=True)
    time.sleep(0.5)
    for ligne in art.splitlines():
        print(ligne, flush=True)
        jouer_son(SON_PRINT)
        time.sleep(0.25)
    print("\n")
    slow_print("COEUS (version 3.1)", delay=0.03)
    print("\n")
    slow_print("(c) 1998-2003 Titanus Corporation. All rights reserved.", delay=0.03)
    print("\n")
    slow_print(f"{JAUNE}Tapez 'help' pour obtenir la liste des commandes disponibles.{VERT}", delay=0.03)
    print("\n")
    slow_print(rf"{ROUGE} /!\ ATTENTION : Ceci est une version expérimentale de test du noyau COEUS. Certaines fonctionnalités peuvent ne pas fonctionner. Certains fonctionnalités sont volontairement désactivées pour des raisons de sécurités. Aucune modification du systeme n'est sauvegardé, veillez a noter tout mot de passe ou information sur votre système externe a celui ci. /!\ {VERT}", delay=0.02)
    print("\n")
    slow_print(f"{ROUGE} Si vous n'êtes pas un employé de Titanus Corporation, veuillez quitter immédiatement ce terminal et supprimez ce systeme de votre machine impérativement, sous peine de vous exposer à des conséquences légales graves. {VERT}", delay=0.02)
    print("\n")
    slow_print(f"{JAUNE_FONCE} Je vous rappelle que le raccourcis CTRL+C est désactivé dans ce terminal, pour copier ou coller du texte, selectionnez-le et faites clic droit. {VERT}", delay=0.01)
    print("\n")
    slow_print(get_prompt(), delay=0.06)


ascii_art = rf"""{VERT}
          . - ~ * # @ # * ~ - .
      . ~ # @ * '           ' * @ # ~ .         . - ~ * # @ # * ~ - .
    # @ * '                       ' * @ # ~ - ~ # @ * '           ' * @ #

              ____    ___    _____   _   _   ____
             / ___|  / _ \  | ____| | | | | / ___|
            | |     | |.| | |  _|   | | | | \___ \
            | |___  | |_| | | |___  | |_| |  ___) |
             \____|  \___/  |_____|  \___/  |____/

          . - ~ * # @ # * ~ - .
      . ~ # @ * '           ' * @ # ~ .         . - ~ * # @ # * ~ - .
    # @ * '                       ' * @ # ~ - ~ # @ * '           ' * @ #
"""

DEV_MODE = UTIL.DEV_MODE


def main():
    """Démarre la session interactive du terminal COEUS.

    Initialise le journal de session puis traite les commandes jusqu'à la
    fermeture du processus.

    Returns:
        None: La fonction maintient la boucle interactive et n'a pas de valeur
        de retour.
    """
    saisie = ""
    UTIL.log_demarrage(DEV_MODE)

    if not DEV_MODE:
        terminal_formating(ascii_art)
    else:
        jouer_son(SON_ENTRANCE)
        print(f"{ROUGE_FONCE}===DEV MODE ACTIVÉ : Les erreurs seront affichées dans le terminal. ==={VERT}")
        print(f"{JAUNE_FONCE}APP VERSION : {JAUNE}{UTIL.APP_VERSION}{VERT}")
        slow_print(get_prompt())

    # Boucle principale du terminal
    while True:
        try:
            saisie = input().strip()
            if saisie == "":
                slow_print(get_prompt())
                continue

            commandes = saisie.split()
            code = commandes[0].lower()
            arguments = commandes[1:]

            if code in COMMANDS:
                COMMANDS[code](arguments)
            else:
                jouer_son(SON_ECHEC)
                print(f"{ROUGE}ERREUR : '{code}' n'est pas reconnu comme une commande interne.{VERT}")
                UTIL.log_warning(f"Commande inconnue : '{code}'")
            slow_print(get_prompt())
        except KeyboardInterrupt:
            UTIL.log_warning("Interruption clavier détectée (Ctrl+C).")
            jouer_son(SON_ECHEC)
            print(f"\n{JAUNE_FONCE} Interruption clavier detectée ! {ROUGE_FONCE}Tapez 'quit' pour quitter le terminal.{VERT}")
            print("\n")
            slow_print(get_prompt())
        except EOFError:
            UTIL.log_erreur("Une exception inattendue s'est produite : EOFError")
            jouer_son(SON_ECHEC)
            slow_print("\n" + get_prompt())
        except Exception as e:
            UTIL.log_critical(f"Une exception inattendue s'est produite : {e} sur la saisie '{saisie}'")
            if DEV_MODE:
                print(f"{ROUGE}===DEV MODE ERREUR python ===")
                traceback.print_exc()
                print(f"===FIN DEV MODE ERREUR python ==={VERT}")
                print("\n")
                slow_print(get_prompt())
            else:
                jouer_son(SON_ECHEC)
                print(f"{ROUGE} [KERNEL PANIC: 0x004F] Une erreur interne innatendue s'est produite. Veuillez nous excuser pour la gêne occasionnée.{VERT}")
                print("\n")
                slow_print(get_prompt())


if __name__ == "__main__":
    main()
