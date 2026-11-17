### Version 0.0.3

## Imports
import time
import random
import file_system

## Couleurs 
VERT = "\033[92m"
ROUGE = "\033[91m"
JAUNE = "\033[93m"
BLANC = "\033[0m"

## Systeme Fichier (placé avant l'affichage pour que get_prompt() fonctionne dès le début)
SYSTEME_FICHIERS = {
    "C:": {
        "Users": {
            "Damian": {
                "coeus.jpg": file_system.coeus_jpg,
                "notes.txt": file_system.notes_txt,
                "readme.md": file_system.readme_md,
                "Secret": {
                    "secrets.txt": file_system.secrets_txt,
                }
            }
        }
    }
}

chemin_actuel = ["C:", "Users", "Damian"]

## Fonctions outil
def slow_print(text, delay=0.05):
    """Affiche le texte caractère par caractère avec un délai spécifié entre chaque caractère."""
    for char in text:
        print(char, end='', flush=True)
        time.sleep(delay) 

def obtenir_dossier_courant():
    """Navigue dans SYSTEME_FICHIERS selon chemin_actuel."""
    dossier = SYSTEME_FICHIERS
    for etape in chemin_actuel:
        dossier = dossier[etape]
    return dossier

def get_prompt():
    """Génère dynamiquement 'C:\\Users\\Damian> '."""
    return "\\".join(chemin_actuel) + "> "

## Fonctions terminal
def func_help(args):
    """Affiche l'aide du terminal."""
    print("""Aide :
    - help          : Affiche cette aide
    - dir           : Liste les fichiers et dossiers
    - cd <dossier>  : Change de dossier (ou 'cd ..' pour revenir)
    - read <fichier>: Lit le contenu d'un fichier
    - ver           : Affiche la version du système
    - test          : Exécute un test
    - quit          : Quitte le terminal
    """)

def func_test(args):
    """Exécute un test."""
    print("Test exécuté avec succès !")

def func_quit(args):
    """Quitte le terminal."""
    print(f"{JAUNE}Voulez-vous vraiment quitter le terminal ? (y/n) {VERT}", end="")
    reponse = input().strip().lower()
    if reponse == "y":
        print(f"Sortie du terminal...{BLANC}")
        exit(0)
    else:
        print(f"Annulation de la sortie...{VERT}")

def func_ver(args):
    """Affiche la version du système."""
    print(f"""
    Bios version 4.02
    Kernel type : COEUS v.3.1
    Kernel build : 2003-11-26
    Proprietary software - All rights reserved
    Copyright (c) 1998-2003 Titanus Corporation. 
    """)

def func_dir(args):
    """Liste le contenu du dossier actuel."""
    dossier = obtenir_dossier_courant()
    print(f"\n Répertoire de {'\\'.join(chemin_actuel)}\n")
    for nom, contenu in dossier.items():
        if isinstance(contenu, dict):
            print(f"  <DIR>          {nom}")
        else:
            print(f"                 {nom}")
    print("")

def func_cd(args):
    """Change de répertoire."""
    if not args:
        print(f"{JAUNE}Usage : cd <dossier> ou cd ..{VERT}")
        return

    cible = args[0]
    if cible == "..":
        if len(chemin_actuel) > 1:
            chemin_actuel.pop()
    else:
        dossier = obtenir_dossier_courant()
        if cible in dossier and isinstance(dossier[cible], dict):
            chemin_actuel.append(cible)
        else:
            print(f"{ROUGE}Le chemin spécifié '{cible}' est introuvable.{VERT}")

def func_read(args):
    """Lit un fichier texte."""
    if not args:
        print(f"{JAUNE}Usage : read <fichier>{VERT}")
        return

    nom_fichier = args[0]
    dossier = obtenir_dossier_courant()

    if nom_fichier in dossier and isinstance(dossier[nom_fichier], tuple):
        donnees = dossier[nom_fichier]  # Le tuple : ("texte", True, "mdp") ou ("texte", False)
        contenu = donnees[0]
        est_protege = donnees[1]

        if not est_protege:
            print(f"\n--- {nom_fichier} ---")
            print(contenu)
            print("-" * (len(nom_fichier) + 8) + "\n")
        else:
            bon_mdp = donnees[2]
            mot_de_passe = input(f"{JAUNE}Ce fichier est protégé. Veuillez entrer le mot de passe : {VERT}").strip()
            
            if mot_de_passe == bon_mdp:
                print(f"\n--- {nom_fichier} ---")
                print(contenu)
                print("-" * (len(nom_fichier) + 8) + "\n")
                donnees = (contenu, False)  # Déprotéger le fichier après lecture
                dossier[nom_fichier] = donnees 
            else:
                print(f"{ROUGE}Mot de passe incorrect. Accès refusé.{VERT}")
    else:
        print(f"{ROUGE}Impossible de lire le fichier '{nom_fichier}'.{VERT}")

COMMANDS = {
    "help": func_help,
    "test": func_test,
    "quit": func_quit,
    "ver": func_ver,
    "dir": func_dir,
    "cd": func_cd,
    "read": func_read
}

## Affichage dans le terminal

def terminal_formating(art):
    time.sleep(0.5)
    print(f"{VERT}BIOS v4.02 - Initialisation de la mémoire...", flush=True)
    time.sleep(0.8)
    print("Chargement du noyau COEUS", end="", flush=True)
    time.sleep(random.uniform(0.3, 0.7))
    print(".", end="", flush=True)
    time.sleep(random.uniform(0.3, 1.0))
    print(".", end="", flush=True)
    time.sleep(random.uniform(0.3, 1.0))
    print(".", end="", flush=True)
    time.sleep(random.uniform(0.3, 0.7))
    print(" [OK]", flush=True)
    for ligne in art.splitlines():
        print(ligne, flush=True)
        time.sleep(0.25)
    print("\n")
    slow_print(f"COEUS (version 3.1)", delay=0.03)
    slow_print(f"(c) 1998-2003 Titanus Corporation. All rights reserved.",delay=0.03)
    print("\n")
    slow_print(f"{JAUNE}Tapez 'help' pour obtenir la liste des commandes disponibles.{VERT}", delay=0.03)
    print("\n")
    slow_print(rf"{ROUGE} /!\ ATTENTION : Ceci est une version expérimentale de test du noyau COEUS. Certaines fonctionnalités peuvent ne pas fonctionner. Certains fonctionnalités sont volontairement désactivées pour des raisons de sécurités. Aucune modification du systeme n'est sauvegardé, veuillez a noter tout mot de passe ou information sur votre système externe a celui ci. /!\ {VERT}", delay=0.02)
    print("\n")
    slow_print(f"{ROUGE} Si vous n'êtes pas un employé de Titanus Corporation, veuillez quitter immédiatement ce terminal et supprimez ce systeme de votre machine impérativement, sous peine de vous exposer à des conséquences légales graves. {VERT}", delay=0.02)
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

terminal_formating(ascii_art)

## Boucle principale du terminal
while True:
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
        print(f"{ROUGE}ERREUR : '{code}' n'est pas reconnu comme une commande interne.{VERT}")
        
    slow_print(get_prompt())