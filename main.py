### Version 0.0.0
## Imports

import time

## Code 

VERT = "\033[92m"
ROUGE = "\033[91m"
JAUNE = "\033[93m"
RESET = "\033[0m"

## Fonctions

def func_help(args):
    print(f"""Aide :
    - help : Affiche cette aide"
    - test : Exécute un test
    - quit : Quitte le terminal""")

def func_test(args):
    print("Test exécuté avec succès !")

def func_quit(args):
    print(f"Sortie du terminal...{RESET}")
    exit(1)

COMMANDS = {
    "help": func_help,
    "test": func_test,
    "quit": func_quit
}

terminal_entry = 'C:\\Users\\Damian>'

def terminal_formating():
    print("")
    print("")
    for char in terminal_entry:
        print(char,end='',flush=True)
        time.sleep(0.05)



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

print(ascii_art)

terminal_formating()
while True:
    saisie = input().strip()
    if saisie == "":
        terminal_formating()
        continue
    commandes = saisie.split()
    code = commandes[0]
    arguments = commandes[1:]
    if code in COMMANDS:
        COMMANDS[code](arguments)
    else:
        print(f"{ROUGE}ERREUR : '{code}' n'est pas reconnu comme une commande interne.{VERT}")
    print(terminal_entry,end='',flush=True)