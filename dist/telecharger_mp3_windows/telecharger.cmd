@echo off
REM ============================================================
REM  Telechargement MP3 :
REM    telecharger.cmd <URL> <dossier_destination>
REM  Si l'URL est une playlist, tout est telecharge.
REM ============================================================

if "%~1"=="" (
    echo Usage : telecharger.cmd "URL" "dossier_destination"
    echo Exemple : telecharger.cmd "https://www.youtube.com/playlist?list=XXXX" "C:\Users\moi\Musique"
    exit /b 1
)
if "%~2"=="" (
    echo Erreur : indiquez un dossier de destination en 2eme argument.
    echo Usage : telecharger.cmd "URL" "dossier_destination"
    exit /b 1
)

if not exist venv\Scripts\python.exe (
    echo Environnement virtuel absent. Lancement de l'installation...
    call installer.cmd
)

venv\Scripts\python.exe telecharger_mp3.py %*
