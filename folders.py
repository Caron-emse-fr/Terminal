"""
Module représentant le système de fichiers virtuel du terminal COEUS. L'entière arborescence des dossiers ainsi que le "lien" vers leur contenu dans "file_system.py"
"""
import file_system

SYSTEME_FICHIERS = {
    "C:": {
        "Users": {
            "invite": {
                "welcome.txt": file_system.welcome_txt,
                "log-inside.txt": file_system.log_inside_txt,
            },
            "Damian": {
                "coeus.jpg": file_system.coeus_jpg,
                "notes.txt": file_system.notes_txt,
                "readme.md": file_system.readme_md,
                "Secret": {
                    "secrets.txt": file_system.secrets_txt,
                    "Asteria": file_system.asteria_secret_txt,
                },
                "Asteria": {
                    "hidden": True,
                    "changelog.txt": file_system.changelog_txt,
                }
            },
            "Hakim": {
                "hidden": True,
            },
        }
    }
}
