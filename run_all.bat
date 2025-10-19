@echo off
echo ==========================================================
echo           SCRIPT D'AUTOMATISATION - PROJET PETROLE
echo           Heure de lancement: %date% %time%
echo ==========================================================
echo.

REM Definit le chemin absolu du dossier ou se trouve ce script .bat
set "BASE_DIR=%~dp0"

echo [ETAPE 1/2] Lancement de la collecte de donnees...
echo.
REM Se deplace dans le dossier de collecte et execute le script Python
cd /d "%BASE_DIR%collecte_donnees"
call python.exe run_collecte.py
echo.
echo Fin de la collecte.
echo.

echo [ETAPE 2/2] Lancement de la preparation RAG (vectorisation)...
echo.
REM Se deplace dans le dossier de preparation et execute le script Python
cd /d "%BASE_DIR%preparation_rag"
call python.exe run_preparation.py
echo.
echo Fin de la preparation RAG.
echo.

echo ==========================================================
echo           Toutes les etapes sont terminees.
echo ==========================================================
echo.

REM Optionnel: Mettre en pause pour voir le resultat si execute manuellement
REM pause
