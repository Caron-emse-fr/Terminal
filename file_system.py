"""
Module représentant le contenu des éléments du système de fichiers virtuel du terminal COEUS. Contient les différents fichiers textes et leurs propriétés.
"""
# Imports
import UTIL

# Fichier textes
notes_txt = {
    "type": "texte",
    "content": (
        f"""Lorem ipsum dolor sit amet, consectetur adipiscing elit. Suspendisse laoreet urna a dolor pellentesque, ut aliquam nulla bibendum. Quisque odio justo, sagittis in sagittis commodo, sagittis non mauris. Suspendisse vel sagittis felis. Vivamus nisl quam, finibus eu nisi at, interdum tincidunt elit. Morbi eu eros id est dapibus ultrices ac interdum augue. Praesent pulvinar eros at ipsum sagittis lobortis. """
        f"""Pellentesque quis consectetur lorem. Suspendisse eros sapien, iaculis nec consectetur sit amet, vehicula a turpis. Nam in tempus est, vel accumsan ipsum. Curabitur et vehicula libero. Suspendisse eu tortor vitae dolor vestibulum mollis. Nunc cursus magna arcu, quis scelerisque nisi aliquam vel. Curabitur gravida, erat eleifend vestibulum ultricies, risus arcu vestibulum quam, quis viverra lorem lacus vitae nulla. Interdum et malesuada fames ac ante ipsum primis in faucibus. Pellentesque eu sapien eu quam porta tincidunt ac porttitor turpis. Morbi nulla nisl, placerat sit amet ante ac, commodo lobortis ligula """
        f"""{UTIL.VERT_FONCE}Les émeus m'ont toujours donnés envie par amour. Sincèrement si Emma est sur toi ouvre son cœur, observe donc ses entrailles. """
        f"""{UTIL.VERT}Vestibulum euismod ex sit amet ligula mattis, sit amet malesuada nulla fringilla. Aliquam mattis, arcu ac sodales auctor, felis eros facilisis felis, sed dictum orci dolor lobortis tortor. Aenean nec viverra purus. Duis id tincidunt sapien, eget feugiat tortor. Nullam in dolor quis ex fringilla mattis. Praesent molestie sed augue vel tempor. Suspendisse lacus dui, luctus sed luctus in, vestibulum nec dolor. Pellentesque habitant morbi tristique senectus et netus et malesuada fames ac turpis egestas. Cras imperdiet hendrerit fringilla. Nullam blandit euismod libero, at egestas erat."""
    ),
    "protected": False
}

readme_md = {
    "type": "texte",
    "content": """
Le coeur COEUS est un projet de Titanus Corporation visant à créer un système d'exploitation avancé et sécurisé. Cette version expérimentale est destinée à des fins de test et ne dois être manipulée que par des developpeurs compétents. Aucune donnée ne sera sauvegardée, il est donc conseillé de noter tout mot de passe ou information importante sur un support externe. Titanus corporation se dédouane de tout problème liée à une utilisation non autorisée de ce programme.
Nan sérieux ça fait 2 ans qu'on a jamais montré ce kernel a personne, genre c'est pas mon fric qui est investi la dedans, mais bon qui y crois encore dans l'équipe ? On va dans le mur avec ce projet, ou pire encore.
""",
    "protected": False
}

secrets_txt = {
    "type": "texte",
    "content": "Tu as vraiment encore oublié ? .. Asteria",
    "protected": True,  # Fichier protégé
    "password": "oscodse"
}

asteria_secret_txt = {
    "type": "texte",
    "content": "Serieusement ?? Tu fais LA MAUVAISE COMMANDE dans LE MAUVAISE DOSSIER ??",
    "protected": False,
    "hidden": True
}

welcome_txt = {
    "type": "texte",
    "content": """Bienvenue chez investisseur, entrepreneur ou developpeur de talent sur le coeur COEUS, le système d'exploitation de la startup française Titanus.
    Nous sommes très fier de vous présenter cette version vitrine de notre kernel, qui est encore en cours de développement.
    Chez Titanus, nous mettons l'innovation au coeur de notre travail, et nous croyons que ce coeur est la clé pour le futur de l'informatique, nos meilleurs ingénieurs travaillent corps et âme sur ce projet, et nous espérons qu'il vous séduira autant qu'il nous séduit.
    Nous vous invitons à explorer les fonctionnalités de ce kernel, à découvrir ses performances et à nous faire part de vos retours. Votre avis est précieux pour nous aider à améliorer notre produit et à répondre aux besoins de nos utilisateurs.
    Pour toute question ou demande d'assistance, n'hésitez pas à contacter Damian, le responsable technique qui vous a installé ce kernel, et accompagné dans toute les démarches, ainsi que l'homme qui vous à convaincu de considérer notre produit, afin de franchir le pas vers une nouvelle ère de la technologie.""",
    "protected": False
}

log_inside_txt = {
    "type": "texte",
    "content": """Ce message n'apparait que si vous avez exécuté une version du coeur COEUS en mode développeur, si vous êtes pas un développeur de Titanus Corporation, veullez :
    1- Quitter immédiatement ce kernel et le désinstaller de votre machine.
    2- Informer l'équipe de Titanus Corporation que la version que vous avez exécuté n'est pas destinée à un usage public, et qu'elle est encore en cours de développement. Nous vous remplacerons par une version vitrine incessamment sous peu.

    Si vous êtes un developpeur et que vous êtes ici, c'est que vous avez oublié votre mot de passe, allez dans le bureau de Hakim le responsable de la sécurité (il n'y ai surement pas, il a beaucoup de chose a faire !), vous y trouverez un tableau avec les logins de tous le monde, écrit conformément au protocole de cryptage TITAN. Si vous ne savez pas décrypter vos credentials, n'hésitez pas à contacter le département RH pour poser votre démission.""",
    "protected": False
}

changelog_txt = {
    "type": "texte",
    "content": """Changelog pour la V6.0 de Asteria :
    - Correction de bugs mineurs sur l'UX qui rendait illisible certains textes.
    - Amélioration du système de recherche, avec une meilleure correspondance des résultats et une rapidité x10
    - Amélioration de la sécurité avec l'intégration du mode de cryptage TITAN automatique pour tous les fichiers sensibles.
    - Communication possible et intraçable partout dans le monde. Enfin. C'est réussi.""",
    "protected": False,
}

asteria_exe = {
    "type": "executable",
    "content": """ """,
    "protected": False,
    "exectuable": "x"
}

# Fichier image

coeus_jpg = {
    "type": "image",
    "content": r"""

              ____    ___    _____   _   _   ____
             / ___|  / _ \  | ____| | | | | / ___|
            | |     | |.| | |  _|   | | | | \___ \
            | |___  | |_| | | |___  | |_| |  ___) |
             \____|  \___/  |_____|  \___/  |____/


Copyright (c) 1998-2003 Titanus Corporation.

// Peut être qu'il faudrai faire un vrai logo un jour plutôt que ce ASCII fait à l'arrache il y'a 5 ans ?
""",
    "protected": False
}
