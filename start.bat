@echo off
REM Script de démarrage pour Windows - Moteur de Recherche Intelligent

echo ================================================
echo    Moteur de Recherche Intelligent
echo    Demarrage du serveur...
echo ================================================
echo.

REM Aller dans le sous-répertoire search-engine
cd /d "%~dp0search-engine"

REM Vérifier que nous sommes dans le bon répertoire
if not exist "backend\main_simple.py" (
    echo Erreur: Fichier backend\main_simple.py non trouve
    echo Repertoire actuel: %CD%
    pause
    exit /b 1
)

echo Verification de Python...
python --version >nul 2>&1
if errorlevel 1 (
    echo Python n'est pas installe ou pas dans le PATH
    pause
    exit /b 1
)

echo Python trouve!
echo.

echo ================================================
echo Demarrage des serveurs...
echo ================================================
echo.

REM Démarrer le backend dans une nouvelle fenêtre
echo Demarrage du backend sur http://localhost:8000
start "Backend Server" cmd /k "cd /d %CD%\backend && C:/Python313/python.exe main_simple.py"

REM Attendre 3 secondes
timeout /t 3 /nobreak >nul

REM Démarrer le frontend dans une nouvelle fenêtre
echo Demarrage du frontend sur http://localhost:3000
start "Frontend Server" cmd /k "cd /d %CD%\frontend && python -m http.server 3000"

REM Attendre 2 secondes
timeout /t 2 /nobreak >nul

echo.
echo ================================================
echo   SERVEURS DEMARRES !
echo ================================================
echo.
echo   Backend API:  http://localhost:8000
echo   Documentation: http://localhost:8000/docs
echo   Frontend Web: http://localhost:3000
echo.
echo ================================================
echo.

REM Ouvrir automatiquement le navigateur
echo Ouverture du navigateur...
timeout /t 2 /nobreak >nul
start http://localhost:3000

echo.
echo Les serveurs tournent dans des fenetres separees.
echo Fermez ces fenetres pour arreter les serveurs.
echo.
pause
