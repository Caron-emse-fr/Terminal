# COEUS Terminal

COEUS Terminal est une simulation de terminal rétro inspirée de l’univers fictif de Titanus Corporation. Elle propose une interface en ligne de commande avec couleurs, sons et exploration d’un système de fichiers virtuel. Ce projet est une expérience narrative : il ne s’agit pas d’un véritable système d’exploitation.

## Fonctionnalités

- Naviguer dans l’arborescence virtuelle et afficher son contenu.
- Lire des fichiers, dont certains sont protégés par mot de passe.
- Découvrir des événements et des éléments cachés.
- Consulter la version du système et les commandes disponibles.

Les commandes sont `help`, `ls`, `cd <dossier>`, `read <fichier>`, `ver` et `quit`. Tapez `help` dans le terminal pour obtenir les détails.

> **Attention :** Certains événements du jeu peuvent interagir avec votre ordinateur (créer des fichiers, lire des variables, créer des terminaux cmd) pour des raisons d'immersion. En aucun cas ce jeu ne va lancer de commandes non-autorisées, modifier ou supprimer des fichiers, se limitant à afficher du texte dans des terminaux externes.

## Installation et lancement

**⚠️ Cette version du jeu ne fonctionne que sur Windows ⚠️**

Python et les dépendances du projet sont nécessaires. Depuis la racine du dépôt :

```bash
python -m pip install -r requirements.txt
python main.py
```

Le système de fichiers exploré est défini dans le code et n’est pas enregistré
comme des fichiers sur le disque. Les journaux d’exécution, eux, sont écrits
dans `debug.log`.

## Structure du projet

```text
.
├── main.py                 # Point d’entrée, interface et commandes
├── folders.py              # Arborescence du système de fichiers virtuel
├── file_system.py          # Contenu des fichiers virtuels
├── UTIL.py                 # Configuration, couleurs et journalisation
├── corrupt.py              # Événement associé à Asteria
├── bump_version.py         # Incrémentation de la version de l’application
├── tests/
│   └── test_terminal.py    # Tests de navigation et de lecture
├── log_archive/            # Archives des anciens journaux
├── lib/                    # Ressources complémentaires
├── requirements.txt        # Dépendances Python
└── LICENSE
```

Pour exécuter les tests :

```bash
python -m pytest
```

## Documentation et tutoriel

- Consultez le [tutoriel pas-à-pas](docs/tutorials/tutoriel_coeus_terminal.md) pour prendre en main le terminal.
- Ce projet est distribué sous licence [MIT](LICENSE).
