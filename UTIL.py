# imports
import os
import corrupt
import logging


# =====================

VERT = "\033[92m"
ROUGE = "\033[91m"
JAUNE = "\033[93m"
BLANC = "\033[0m"
VERT_FONCE = "\033[32m"
ROUGE_FONCE = "\033[31m"
JAUNE_FONCE = "\033[33m"

# =====================

APP_VERSION = "0.0.14"

DEV_MODE = True

ARCHIVE_DIR = "log_archive"
LOG_FILE = "debug.log"


def verifier_changement_version():
    """Verifie si le fichier debug.log contient une version différente"""
    if not os.path.exists(LOG_FILE) or os.path.getsize(LOG_FILE) == 0:
        return   # Le fichier n'existe pas, donc pas de changement de version
    version_log = ""
    with open(LOG_FILE, "r", encoding="utf-8") as f:
        for line in f:
            if "[v" in line:
                version_log = line.split("[v")[1].split("]")[0]
                break
    if version_log != APP_VERSION:
        # Archive l'ancien fichier debug.log
        if not os.path.exists(ARCHIVE_DIR):
            os.makedirs(ARCHIVE_DIR)
        archive_name = f"debug_{version_log}.log" if version_log else "debug_unknown_version.log"
        archive_path = os.path.join(ARCHIVE_DIR, archive_name)
        os.rename(LOG_FILE, archive_path)
        # Crée un nouveau fichier debug.log avec la nouvelle version
        with open(LOG_FILE, "w", encoding="utf-8") as f:
            f.write(f"=== Nouveau fichier debug.log créé pour la version {APP_VERSION} ===\n")
        return True
    return False


verifier_changement_version()

logging.basicConfig(
    filename="debug.log",
    level=logging.DEBUG,
    format=f"%(asctime)s - [v{APP_VERSION}] - [%(levelname)s] - %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S",
    encoding="utf-8"
)


def log_debug(message):
    """Log un message de débogage détaillé dans debug.log."""
    if DEV_MODE:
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


def log_demarrage(dev_mode):
    """Trace un séparateur visuel dans debug.log à chaque lancement du jeu."""
    separateur = "=" * 50
    logging.info(separateur)
    if dev_mode:
        logging.info(f"NOUVELLE SESSION - COEUS Terminal v{APP_VERSION} - DEV MODE ACTIVÉ")
    logging.info(f"NOUVELLE SESSION - COEUS Terminal v{APP_VERSION}")
    logging.info(separateur)


checkpoint = {
    "Asteria": {
        "type": "dossier",
        "event": corrupt.lancer,
        "happened": False,
    }
}
