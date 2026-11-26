# Tutoriel pas-à-pas : Prendre en main COEUS Terminal

Bienvenue dans ce tutoriel d'initiation à **COEUS Terminal**. Ce guide vous accompagne étape par étape pour installer, lancer et explorer le système virtuel fictif de Titanus Corporation.

---

## 1. Prérequis et installation

Avant de démarrer, assurez-vous de remplir les conditions suivantes :

- **Système d'exploitation :** Windows (requis pour la gestion des séquences ANSI du terminal et de l'audio).
- **Python :** Version 3.10 ou supérieure installée sur votre machine.

### Étape 1 : Récupérer les dépendances

Ouvrez un terminal (PowerShell ou Invite de commandes) à la racine du dossier du projet, puis installez les bibliothèques nécessaires :

```powershell
python -m pip install -r requirements.txt
```

---

## 2. Lancer le terminal COEUS

Une fois les dépendances installées, démarrez la simulation avec la commande suivante :

```powershell
python main.py
```

### Ce qu'il se passe au démarrage :

1. **Séquence d'amorçage (BIOS) :** Le terminal initialise la mémoire virtuelle et charge le noyau `COEUS v3.1` accompagné d'effets sonores de haut-parleur interne des années 90.
2. **Avertissements système :** Des messages d'information s'affichent progressivement à l'écran.
3. **Invite de commande (Prompt) :** Une fois le chargement terminé, l'invite suivante apparaît :

```text
C:\Users\Damian> 
```

Vous êtes prêt à saisir vos premières commandes. *(Astuce : le raccourci `Ctrl + C` est volontairement intercepté par le terminal ; pour copier ou coller du texte, sélectionnez-le à la souris et faites un clic droit).*

---

## 3. Découvrir les commandes de base

Toutes les commandes doivent être validées avec la touche **Entrée**.

### Afficher l'aide (`help`) et la version (`ver`)

Pour consulter la liste des commandes internes reconnues par le noyau :

```text
C:\Users\Damian> help
```

Pour vérifier les informations du BIOS et du noyau :

```text
C:\Users\Damian> ver
```

---

## 4. Explorer le système de fichiers virtuel

Le système de fichiers de COEUS est entièrement simulé en mémoire : aucune de vos actions de navigation ne modifie vos vrais dossiers Windows.

### Étape 1 : Lister le contenu du répertoire actuel (`ls`)

Tapez `ls` pour voir les dossiers (`<DIR>`) et les fichiers présents dans votre répertoire courant :

```text
C:\Users\Damian> ls

 Répertoire de C:\Users\Damian

  <DIR>          Documents
                 readme.txt
                 secret.txt
```

### Étape 2 : Lire un fichier texte (`read`)

Pour afficher le contenu d'un fichier, utilisez la commande `read` suivie du nom exact du fichier :

```text
C:\Users\Damian> read readme.txt
```

### Étape 3 : Ouvrir un fichier protégé par mot de passe

Certains fichiers sensibles sont verrouillés. Lorsque vous tentez de les lire, le système vous demande une authentification :

```text
C:\Users\Damian> read secret.txt
Ce fichier est protégé. Veuillez entrer le mot de passe : 
```

- Saisissez le mot de passe correspondant et appuyez sur **Entrée**.
- **En cas d'erreur :** Un signal sonore grave retentit et l'accès est refusé.
- **En cas de succès :** Le contenu s'affiche et le fichier reste déverrouillé pour le reste de votre session.

### Étape 4 : Naviguer entre les dossiers (`cd`)

Pour entrer dans un sous-dossier affiché avec la mention `<DIR>` :

```text
C:\Users\Damian> cd Documents
```

L'invite de commande se met automatiquement à jour pour refléter votre nouvelle position :

```text
C:\Users\Damian\Documents> 
```

Pour revenir au dossier parent, utilisez `cd ..` :

```text
C:\Users\Damian\Documents> cd ..
C:\Users\Damian> 
```

---

## 5. Quitter proprement la simulation

Lorsque vous avez terminé votre exploration, utilisez la commande `quit` plutôt que de fermer brutalement la fenêtre :

```text
C:\Users\Damian> quit
Voulez-vous vraiment quitter le terminal ? (y/n) y
```

Confirmez avec `y` : le terminal joue le signal d'extinction et se ferme.

---

## 6. Résolution des problèmes courants

- **Aucun son ne sort lors de l'exécution :** Vérifiez qu'un périphérique audio est branché et actif sur Windows. Si aucune carte son n'est détectée, COEUS bascule automatiquement en mode silencieux sans interrompre le jeu.
- **Une anomalie survient pendant une partie :** Consultez le fichier `debug.log` généré à la racine du projet pour inspecter les événements enregistrés lors de votre session.