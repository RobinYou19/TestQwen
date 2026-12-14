#!/usr/bin/env python3
"""
Télécharge le contenu audio (.mp3) d'une URL vers un dossier local.

Si l'URL est une playlist, tous les éléments sont téléchargés.
Utilise yt-dlp (installable via pip) + ffmpeg pour la conversion en mp3.

Usage :
    python telecharger_mp3.py <URL> <dossier_destination>

Exemples :
    python telecharger_mp3.py "https://www.youtube.com/watch?v=XXXX" ./musique
    python telecharger_mp3.py "https://www.youtube.com/playlist?list=YYYY" ./musique
"""

import argparse
import os
import shutil
import sys

try:
    import yt_dlp
except ImportError:
    sys.exit(
        "Erreur : le module 'yt_dlp' est introuvable.\n"
        "Installez-le avec :  pip install yt-dlp"
    )


def verifier_ffmpeg() -> bool:
    """Vérifie que ffmpeg est disponible sur le système."""
    return shutil.which("ffmpeg") is not None


def telecharger(url: str, dossier: str) -> int:
    """
    Télécharge l'audio de l'URL (vidéo unique ou playlist) en MP3 dans le dossier.

    Retourne le nombre de fichiers téléchargés (approximatif).
    """
    # Créer le dossier de destination s'il n'existe pas
    os.makedirs(dossier, exist_ok=True)

    options = {
        # On force le format audio
        "format": "bestaudio/best",
        # Chemin / nom des fichiers de sortie
        "outtmpl": os.path.join(dossier, "%(title)s.%(ext)s"),
        # En cas de playlist : tout télécharger, un fichier par entrée
        "ignoreerrors": "only_download",
        "noplaylist": False,
        # Post-processing : extraction du meilleur son puis conversion en mp3
        "postprocessors": [
            {
                "key": "FFmpegExtractAudio",
                "preferredcodec": "mp3",
                "preferredquality": "192",
            }
        ],
        # Progression lisible
        "progress_hooks": [_hook_progression],
        # Ne pas écraser silencieusement : réutiliser les fichiers déjà présents
        "overwrites": False,
    }

    if not verifier_ffmpeg():
        print(
            "Avertissement : ffmpeg est introuvable. "
            "Les fichiers ne pourront pas être convertis en .mp3 "
            "(le format original sera conservé si possible).\n"
            "Installez ffmpeg : sudo apt install ffmpeg",
            file=sys.stderr,
        )

    with yt_dlp.YoutubeDL(options) as ydl:
        # Récupérer les infos pour savoir si c'est une playlist
        try:
            infos = ydl.extract_info(url, download=False)
        except yt_dlp.utils.DownloadError as e:
            sys.exit(f"Erreur lors de la récupération des informations : {e}")

        nb = 0
        if infos is not None:
            if infos.get("_type") == "playlist":
                entries = [e for e in (infos.get("entries") or []) if e]
                nb = len(entries)
                print(f"Playlist détectée : {nb} élément(s) à télécharger.")
            else:
                nb = 1
                print("Piste unique détectée.")

        # Téléchargement réel
        retcode = ydl.download([url])

    if retcode != 0:
        print("Certains téléchargements ont échoué.", file=sys.stderr)
    return nb


def _hook_progression(d: dict) -> None:
    """Affiche une barre de progression simple."""
    status = d.get("status")
    if status == "downloading":
        total = d.get("total_bytes") or d.get("total_bytes_estimate") or 0
        done = d.get("downloaded_bytes", 0)
        speed = d.get("speed") or 0
        eta = d.get("eta")
        if total:
            pct = done / total * 100
            line = (
                f"\r  {pct:5.1f}% | {done/1_048_576:.1f}/"
                f"{total/1_048_576:.1f} MiB | {speed/1_048_576:.2f} MiB/s"
            )
            if eta is not None:
                line += f" | ETA {eta}s"
            sys.stdout.write(line[:120].ljust(120))
            sys.stdout.flush()
    elif status == "finished":
        sys.stdout.write("\r  Terminé. Conversion...".ljust(120) + "\n")


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Télécharge une vidéo/piste ou une playlist au format MP3."
    )
    parser.add_argument("url", help="URL de la vidéo ou de la playlist")
    parser.add_argument(
        "dossier",
        help="Dossier local où enregistrer les fichiers .mp3",
    )
    args = parser.parse_args()

    if not args.url.strip():
        sys.exit("Erreur : l'URL ne peut pas être vide.")

    nb = telecharger(args.url, args.dossier)
    print(f"\nTerminé. {nb} piste(s) traitée(s) vers '{args.dossier}'.")


if __name__ == "__main__":
    main()
