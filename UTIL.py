# imports

import corrupt 
import logging
import msvcrt

# =====================

VERT = "\033[92m"
ROUGE = "\033[91m"
JAUNE = "\033[93m"
BLANC = "\033[0m"
VERT_FONCE = "\033[32m"
ROUGE_FONCE = "\033[31m"
JAUNE_FONCE = "\033[33m"

logging.basicConfig(
    filename="debug.log",
    level=logging.DEBUG,
    format="%(asctime)s - [%(levelname)s] - %(message)s",
    encoding="utf-8"
)

def log_info(message):
    """Log un message d'information dans le fichier debug.log."""
    logging.info(message)

def log_erreur(message):
    """Enregistre l'erreur (traceback) dans le fichier debug.log."""
    logging.exception(message)

checkpoint = {
    "Asteria": {
        "type": "dossier",
        "event": corrupt.lancer,
        "happened": False,
    }
}