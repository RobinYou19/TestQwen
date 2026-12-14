@echo off
REM ============================================================
REM  Installation du telecharger_mp3 (Windows) :
REM  - verifie que Python est installe
REM  - cree l'environnement virtuel .\venv
REM  - installe yt-dlp dans le venv
REM ============================================================

where py >nul 2>nul
if %errorlevel%==0 (
    set "PY=py -3"
) else (
    where python >nul 2>nul
    if %errorlevel%==0 (
        set "PY=python"
    ) else (
        echo ERREUR : Python n'est pas installe ou pas dans le PATH.
        echo Telechargez-le depuis https://www.python.org/downloads/
        echo IMPORTANT : cochez "Add Python to PATH" pendant l'installation.
        pause
        exit /b 1
    )
)

echo [1/3] Creation de l'environnement virtuel "venv"...
%PY% -m venv venv
if errorlevel 1 (
    echo ERREUR lors de la creation du venv.
    pause
    exit /b 1
)

echo [2/3] Installation de yt-dlp...
venv\Scripts\python.exe -m pip install --upgrade pip
venv\Scripts\python.exe -m pip install -r requirements.txt
if errorlevel 1 (
    echo ERREUR lors de l'installation des dependances.
    pause
    exit /b 1
)

echo [3/3] Verification de ffmpeg...
where ffmpeg >nul 2>nul
if errorlevel 1 (
    echo ATTENTION : ffmpeg est introuvable dans le PATH.
    echo Installez-le avec :  winget install Gyan.FFmpeg
    echo ^(ou telechargez-le depuis https://www.gyan.dev/ffmpeg/builds/^)
    echo puis rouvrez la fenetre de commandes.
) else (
    echo ffmpeg : OK
)

echo.
echo Installation terminee !
echo Utilisation :
echo   installer.cmd                (une seule fois)
echo   telecharger.cmd "URL" "C:\chemin\vers\dossier"
echo.
pause
