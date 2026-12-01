"""
Module utilitaire pour le terminal COEUS. Contient des fonctions de journalisation, de gestion des versions et de configuration du mode développeur.
"""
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

APP_VERSION = "0.1.0"

DEV_MODE = False

ARCHIVE_DIR = "log_archive"
LOG_FILE = "debug.log"
OLD_LOG_FILE = "debug.log.old"


def verifier_changement_version():
    """Vérifie si ``debug.log`` contient une version différente de l'application.

    En mode joueur (``DEV_MODE = False``), déplace le fichier ``debug.log``
    existant vers ``debug.log.old`` à la racine afin de ne conserver que les
    deux dernières sessions. En mode développeur (``DEV_MODE = True``),
    archive ``debug.log`` dans ``log_archive/`` si la version a changé.

    Returns:
        bool | None: ``True`` si le journal a été archivé, ``False`` si sa
        version est identique, ou ``None`` si le fichier n'existe pas ou est
        vide.
    """
    if not os.path.exists(LOG_FILE) or os.path.getsize(LOG_FILE) == 0:
        return True  # Le fichier n'existe pas, donc pas de changement de version

    if not DEV_MODE:
        os.replace(LOG_FILE, OLD_LOG_FILE)
        return True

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
        return True
    return False


nouveau_fichier = verifier_changement_version()


logging.basicConfig(
    filename="debug.log",
    level=logging.DEBUG,
    format=f"%(asctime)s - [v{APP_VERSION}] - [%(levelname)s] - %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S",
    encoding="utf-8"
)


if nouveau_fichier:
    logging.info(f"=== Nouveau fichier {LOG_FILE} créé pour la version {APP_VERSION} ===")


def log_debug(message):
    """Écrit un message de débogage dans le journal en mode développeur.

    Args:
        message: Texte du message à journaliser.

    Returns:
        None: Le message est écrit uniquement si ``DEV_MODE`` est actif.
    """
    if DEV_MODE:
        logging.debug(message)


def log_info(message):
    """Écrit un message d'information dans le journal.

    Args:
        message: Texte du message à journaliser.

    Returns:
        None: Le message est transmis au système de journalisation.
    """
    logging.info(message)


def log_warning(message):
    """Écrit un avertissement dans le journal.

    Args:
        message: Texte décrivant l'avertissement.

    Returns:
        None: L'avertissement est transmis au système de journalisation.
    """
    logging.warning(message)


def log_erreur(message):
    """Écrit une erreur dans le journal, avec l'exception active éventuelle.

    Args:
        message: Texte décrivant l'erreur.

    Returns:
        None: L'erreur et, si disponible, les informations d'exception sont
        transmises au système de journalisation.
    """
    logging.exception(message)


def log_critical(message):
    """Écrit une erreur critique dans le journal avec les détails d'exception.

    Args:
        message: Texte décrivant l'erreur critique.

    Returns:
        None: Le message est transmis au système de journalisation.
    """
    logging.critical(message, exc_info=True)


def log_demarrage(dev_mode):
    """Écrit un séparateur et les informations de démarrage dans le journal.

    Args:
        dev_mode: Indique si la session est lancée en mode développeur.

    Returns:
        None: Les informations de session sont transmises au système de
        journalisation.
    """
    separateur = "=" * 50
    logging.info(separateur)
    if dev_mode:
        logging.info(f"NOUVELLE SESSION - COEUS Terminal v{APP_VERSION} - DEV MODE ACTIVÉ")
    else:
        logging.info(f"NOUVELLE SESSION - COEUS Terminal v{APP_VERSION}")
    logging.info(separateur)


checkpoint = {
    "Asteria": {
        "type": "dossier",
        "event": corrupt.lancer,
        "happened": False,
    }
}
