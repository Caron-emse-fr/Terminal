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

Le mode développeur est activé dans la configuration actuelle. Il affiche la version de l’application au démarrage et le détail des erreurs dans le terminal. La version de l’application (`0.0.22`) est distincte de la version fictive du noyau affichée dans le jeu (`3.1`).

## Tests

Pour lancer les tests de navigation et de lecture :

```powershell
python -m pytest
```

## Structure du projet

```text
.
├── main.py                 # Interface, commandes et boucle principale
├── folders.py              # Arborescence du système de fichiers virtuel
├── file_system.py          # Contenu et propriétés des fichiers virtuels
├── UTIL.py                 # Configuration, couleurs, journaux et événements
├── corrupt.py              # Événement déclenché dans le dossier Asteria
├── bump_version.py         # Outil d’incrémentation de version
├── tests/
│   └── test_terminal.py    # Tests de navigation et de lecture
├── log_archive/            # Archives de journaux
├── docs/
│   ├── tutorials/          # Tutoriel utilisateur
│   └── reference/          # Documentation de référence générée
├── requirements.txt        # Dépendances Python épinglées
└── LICENSE                 # Licence MIT
```

## Documentation et tutoriel

- [Tutoriel pas-à-pas](docs/tutorials/tutoriel_coeus_terminal.md)
- [Licence MIT](LICENSE)
