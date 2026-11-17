### Version 0.0.1
## Imports
import time
## Code 

VERT = "\033[92m"
RESET = "\033[0m"

def func_help():
    print("Aide :")
    print("- help : Affiche cette aide")
    print("- test : Exécute un test")

def terminal_functions(code):
    if code == "help":
        func_help()
    elif code == "test":
        print("Test exécuté avec succès !")
    elif code== "quit":
        print(f"Sortie du terminal...{RESET}")
        exit(1)
    else:
        print("ERREUR : Fonction non valide")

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
    code=input().strip().lower()
    terminal_functions(code)
    print(terminal_entry,end='',flush=True)