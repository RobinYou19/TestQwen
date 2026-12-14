# Télécharger MP3 — Version Windows

Script Python qui télécharge le contenu audio d'une URL au format **MP3**
dans un dossier local. Si l'URL est une **playlist**, tout est téléchargé.

## Prérequis

1. **Python 3.8+** : https://www.python.org/downloads/
   → pendant l'installation, cochez **« Add Python to PATH »**
2. **ffmpeg** (pour la conversion en MP3) :
   ```cmd
   winget install Gyan.FFmpeg
   ```
   (ou téléchargez-le depuis https://www.gyan.dev/ffmpeg/builds/ puis ajoutez-le au PATH)
   → rouvrez la fenêtre de commandes après installation

## Installation (une seule fois)

Double-cliquez sur **`installer.cmd`**, ou dans cmd/PowerShell :

```cmd
cd C:\chemin\vers\telecharger_mp3_windows
installer.cmd
```

Cela crée l'environnement virtuel `venv\` et y installe `yt-dlp`.

## Utilisation

```cmd
telecharger.cmd "URL" "C:\chemin\vers\dossier_destination"
```

Exemples :

```cmd
:: Une piste vidéo
telecharger.cmd "https://www.youtube.com/watch?v=dQw4w9WgXcQ" "C:\Users\moi\Musique"

:: Une playlist entière (tout est téléchargé)
telecharger.cmd "https://www.youtube.com/playlist?list=PLxxxxxxxx" ".\musique"

:: Un lien direct vers un fichier .mp3
telecharger.cmd "https://exemple.com/morceau.mp3" ".\musique"
```

Ou sans le `.cmd`, en activant le venv manuellement :

```cmd
venv\Scripts\activate
python telecharger_mp3.py "URL" "dossier_destination"
```

## Notes

- Le dossier de destination est créé s'il n'existe pas.
- Les noms de fichiers sont assainis pour Windows (caractères interdits remplacés).
- Fichiers déjà présents : non écrasés / réutilisés.
- Sur certaines plateformes (YouTube...), des cookies peuvent être nécessaires ;
  voir `yt-dlp --cookies-from-browser firefox` si besoin (le script accepte les
  options supplémentaires en éditant le dictionnaire `options`).
