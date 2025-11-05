#!/bin/bash

echo "================================="
echo "  MÉDIATHÈQUE DJANGO - LANCEUR"
echo "================================="
echo

echo "[1/5] Vérification de Python..."
if ! command -v python3 &> /dev/null; then
    if ! command -v python &> /dev/null; then
        echo "❌ ERREUR: Python n'est pas installé"
        echo "Installation:"
        echo "  Ubuntu/Debian: sudo apt install python3 python3-pip python3-venv"
        echo "  MacOS: brew install python3"
        exit 1
    else
        PYTHON_CMD="python"
    fi
else
    PYTHON_CMD="python3"
fi
echo "✅ Python détecté ($PYTHON_CMD)"

echo
echo "[2/5] Création de l'environnement virtuel..."
if [ ! -d ".venv" ]; then
    $PYTHON_CMD -m venv .venv
    echo "✅ Environnement virtuel créé"
else
    echo "✅ Environnement virtuel existe déjà"
fi

echo
echo "[3/5] Activation de l'environnement..."
source .venv/bin/activate

echo
echo "[4/5] Installation de Django..."
pip install django > /dev/null 2>&1
echo "✅ Django installé"

echo
echo "[5/5] Configuration de la base de données..."
python manage.py migrate > /dev/null 2>&1
echo "✅ Base de données prête"

echo
echo "================================="
echo "  🚀 LANCEMENT DU SERVEUR"
echo "================================="
echo
echo "L'application va s'ouvrir sur: http://127.0.0.1:8000/"
echo
echo "Pour arrêter le serveur: Ctrl + C"
echo
echo "Appuyez sur Entrée pour continuer..."
read

echo "Démarrage du serveur Django..."
python manage.py runserver