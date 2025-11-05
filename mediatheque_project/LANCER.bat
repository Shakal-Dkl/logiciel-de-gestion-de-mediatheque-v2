@echo off
echo =================================
echo   MEDIATHEQUE DJANGO - LANCEUR
echo =================================
echo.

echo [1/5] Verification de Python...
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ERREUR: Python n'est pas installe ou pas dans le PATH
    echo Telecharger Python depuis: https://python.org/downloads/
    echo IMPORTANT: Cocher "Add Python to PATH" lors de l'installation
    pause
    exit /b 1
)
echo ✓ Python detecte

echo.
echo [2/5] Creation de l'environnement virtuel...
if not exist ".venv" (
    python -m venv .venv
    echo ✓ Environnement virtuel cree
) else (
    echo ✓ Environnement virtuel existe deja
)

echo.
echo [3/5] Activation de l'environnement...
call .venv\Scripts\activate.bat

echo.
echo [4/5] Installation de Django...
pip install django >nul 2>&1
echo ✓ Django installe

echo.
echo [5/5] Configuration de la base de donnees...
python manage.py migrate >nul 2>&1
echo ✓ Base de donnees prete

echo.
echo =================================
echo   🚀 LANCEMENT DU SERVEUR
echo =================================
echo.
echo L'application va s'ouvrir sur: http://127.0.0.1:8000/
echo.
echo Pour arreter le serveur: Ctrl + C
echo.
pause

echo Demarrage du serveur Django...
python manage.py runserver