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

def log_debug(message):
    """Log un message de débogage détaillé dans debug.log."""
    logging.debug(message)

def log_info(message):
    """Log un message d'information dans le fichier debug.log."""
    logging.info(message)

def log_warning(message):
    """Log un avertissement (action invalide, accès refusé) dans debug.log."""
    logging.warning(message)

def log_erreur(message):
    """Enregistre une erreur (avec traceback si dans un bloc except) dans debug.log."""
    logging.exception(message)

def log_critical(message):
    """Log une erreur critique supposée entraîner un arrêt."""
    logging.critical(message, exc_info=True)

checkpoint = {
    "Asteria": {
        "type": "dossier",
        "event": corrupt.lancer,
        "happened": False,
    }
}