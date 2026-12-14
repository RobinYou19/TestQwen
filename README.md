# Téléchargeur MP3

Script Python qui télécharge le contenu audio d'une URL (vidéo, piste ou
playlist) au format **MP3** dans un dossier local, à l'aide de `yt-dlp`
et `ffmpeg`.

## Prérequis

- Python 3
- **ffmpeg** installé sur le système (nécessaire pour la conversion en MP3) :
  - Debian/Ubuntu : `sudo apt install ffmpeg`
  - macOS : `brew install ffmpeg`
  - Windows : `choco install ffmpeg` (ou récupérer le binaire et l'ajouter au PATH)

## Installation du venv

L'environnement virtuel est déjà configuré dans `./venv`. Pour le recréer
sur une autre machine :

```bash
python3 -m venv venv
source venv/bin/activate        # Windows : venv\Scripts\activate
pip install -r requirements.txt
```

## Utilisation

```bash
source venv/bin/activate
python telecharger_mp3.py "<URL>" "<dossier_destination>"
```

Exemples :

```bash
# Une seule vidéo/piste
python telecharger_mp3.py "https://www.youtube.com/watch?v=XXXX" ./musique

# Une playlist entière (tout est téléchargé, un MP3 par entrée)
python telecharger_mp3.py "https://www.youtube.com/playlist?list=YYYY" ./musique

# Une URL directe vers un fichier .mp3
python telecharger_mp3.py "https://exemple.com/audio.mp3" ./musique
```

Sans activer le venv :

```bash
./venv/bin/python telecharger_mp3.py "<URL>" "<dossier_destination>"
```

## Notes

- Les fichiers sont nommés d'après le titre de la piste.
- Si un fichier existe déjà, il n'est pas écrasé.
- Certains sites (YouTube notamment) peuvent demander des cookies
  (`--cookies-from-browser firefox`) ou bloquer les téléchargements depuis
  des serveurs ; consultez la documentation de `yt-dlp` si besoin.
