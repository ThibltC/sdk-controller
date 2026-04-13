# 🪟 Guide de création de l'exécutable Windows

## Sur votre machine Windows

### Étape 1: Préparer l'environnement

```bash
# Cloner ou télécharger le projet
cd ps5-controller-sdk

# Installer Python (si pas déjà fait)
# Téléchargez depuis https://python.org (3.9+)

# Installer les dépendances
pip install pygame pyvjoy pyinstaller
```

### Étape 2: Installer vJoy

1. Téléchargez vJoy: https://github.com/njz3/vJoy/releases
2. Installez `vJoySetup.exe`
3. Ouvrez "Configure vJoy" depuis le menu Démarrer
4. Activez le Device #1
5. Redémarrez Windows

### Étape 3: Tester l'interface

```bash
# Testez d'abord que tout fonctionne
python gui_player.py
```

Vous devriez voir l'interface graphique s'ouvrir.

### Étape 4: Créer l'exécutable

```bash
# Lance la création de l'exe
python build_exe.py
```

Cela va créer:
- `dist/PS5MacroPlayer.exe` - L'application standalone

### Étape 5: Distribuer

Créez un dossier avec:
```
PS5MacroPlayer/
├── PS5MacroPlayer.exe
└── macros/
    └── (vos scripts .txt)
```

## Alternative: Build manuel avec PyInstaller

Si le script automatique ne fonctionne pas:

```bash
pyinstaller --name=PS5MacroPlayer ^
            --onefile ^
            --windowed ^
            --add-data="macros;macros" ^
            gui_player.py
```

## Résolution de problèmes

### "PyInstaller not found"
```bash
pip install pyinstaller
```

### "pyvjoy not found" 
```bash
pip install pyvjoy
```

### L'exe ne se lance pas
1. Vérifiez que vJoy est installé
2. Testez d'abord avec `python gui_player.py`
3. Regardez les logs d'erreur

### Import errors dans l'exe
Ajoutez les modules manquants:
```bash
pyinstaller --name=PS5MacroPlayer ^
            --onefile ^
            --windowed ^
            --hidden-import=module_name ^
            gui_player.py
```

## Taille de l'exe

L'exe final fait environ 15-20 MB (contient Python et toutes les dépendances).

Pour réduire la taille, utilisez `--exclude-module` pour retirer des modules inutiles.

## Notes

- L'exe est autonome (pas besoin d'installer Python)
- Mais vJoy doit être installé séparément
- Les scripts .txt doivent être dans le dossier `macros/`

---

Bon build! 🔨
