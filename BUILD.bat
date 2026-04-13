@echo off
REM Script pour créer l'exécutable PS5 Macro Player
REM Double-cliquez sur ce fichier pour créer l'exe

echo ========================================
echo   PS5 Macro Player - Build Script
echo ========================================
echo.

REM Vérifie Python
python --version >nul 2>&1
if errorlevel 1 (
    echo [ERREUR] Python n'est pas installe ou pas dans le PATH
    echo.
    echo Installez Python depuis: https://python.org
    echo N'oubliez pas de cocher "Add to PATH" !
    pause
    exit /b 1
)

echo [OK] Python detecte
echo.

REM Installe les dépendances
echo Installation des dependances...
pip install pygame pyvjoy pyinstaller pyautogui
if errorlevel 1 (
    echo [ERREUR] Impossible d'installer les dependances
    pause
    exit /b 1
)

echo.
echo [OK] Dependances installees
echo.

REM Crée le dossier macros s'il n'existe pas
if not exist "macros" (
    mkdir macros
    echo [INFO] Dossier 'macros' cree
)

REM Lance la création de l'exe
echo Creation de l'executable...
echo.
python build_exe.py

if errorlevel 1 (
    echo.
    echo [ERREUR] La creation de l'exe a echoue
    pause
    exit /b 1
)

echo.
echo ========================================
echo   BUILD TERMINE !
echo ========================================
echo.
echo L'executable se trouve dans: dist\PS5MacroPlayer.exe
echo.
echo Pour utiliser:
echo   1. Copiez dist\PS5MacroPlayer.exe
echo   2. Copiez le dossier 'macros' avec vos scripts
echo   3. Installez vJoy: https://github.com/njz3/vJoy/releases
echo.

pause
