# 🎮 Interface Graphique PS5 Controller SDK

Interface graphique complète pour utiliser facilement votre SDK PS5 Controller.

## 🚀 Démarrage Rapide

### Lancement

```bash
python3 interface.py
```

L'interface se lance avec trois onglets principaux :

## 📋 Fonctionnalités

### 🕹️ Onglet 1 : Test des Inputs

**But** : Tester votre manette en temps réel

**Utilisation** :
1. Cliquez sur "▶️ Démarrer le Monitoring"
2. Appuyez sur les boutons, bougez les joysticks, utilisez les triggers
3. Tous les inputs s'affichent en temps réel dans la zone de texte
4. Cliquez sur "⏹️ Arrêter" quand vous avez terminé

**Idéal pour** :
- Vérifier que votre manette fonctionne correctement
- Voir les valeurs exactes des joysticks et triggers
- Débugger des problèmes de détection

### 🔴 Onglet 2 : Enregistrer

**But** : Enregistrer une nouvelle macro avec votre manette

**Utilisation** :
1. Donnez un nom à votre macro (ou gardez le nom auto-généré)
2. Cliquez sur "🔴 Commencer l'Enregistrement"
3. **Appuyez sur TRIANGLE** pour démarrer l'enregistrement
4. Effectuez vos actions (boutons, joysticks, triggers)
5. **Appuyez sur CIRCLE** pour arrêter l'enregistrement
6. La macro est automatiquement sauvegardée dans `macros/nom_de_la_macro.json`

**Statistiques en direct** :
- Durée de l'enregistrement
- Nombre de frames capturées
- Journal des événements

**Note** : Les boutons TRIANGLE, CIRCLE et PS ne sont pas enregistrés (ce sont des commandes de contrôle)

### ▶️ Onglet 3 : Lire Macros

**But** : Visualiser et rejouer vos macros enregistrées

**Utilisation** :
1. Sélectionnez une macro dans la liste (format `.json`)
2. Consultez les informations (durée, frames, date de création)
3. Cliquez sur "▶️ Jouer (une fois)" pour une lecture simple
4. Ou "🔄 Jouer en Boucle" pour une lecture répétée
5. Le journal affiche tous les inputs rejoués

**Boutons disponibles** :
- 🔄 Actualiser : Recharge la liste des macros
- ▶️ Jouer (une fois) : Exécute la macro une seule fois
- 🔄 Jouer en Boucle : Répète la macro indéfiniment (fermez l'app pour arrêter)

## 📁 Structure des Fichiers

```
ps5-controller-sdk/
├── interface.py              # Interface graphique principale
├── macros/
│   ├── macro_XXXXXXXX.json  # Vos macros enregistrées
│   └── ...
└── ...
```

## 🎯 Cas d'Usage

### Enregistrer un Combo de Jeu

1. Allez dans l'onglet "🔴 Enregistrer"
2. Nommez votre combo (ex: "hadouken")
3. Enregistrez la séquence de boutons
4. Rejouez-le depuis l'onglet "▶️ Lire Macros"

### Tester votre Manette

1. Allez dans "🕹️ Test des Inputs"
2. Démarrez le monitoring
3. Testez tous les boutons et joysticks
4. Vérifiez que tout fonctionne

### Automatiser une Action Répétitive

1. Enregistrez l'action une fois
2. Rejouez-la en boucle automatiquement

## 🎨 Interface

L'interface utilise :
- **Design moderne** avec en-tête coloré
- **Onglets** pour séparer les fonctionnalités
- **Logs en temps réel** style terminal (vert sur noir)
- **Boutons colorés** pour une meilleure UX
- **Barre de statut** pour les informations contextuelles

## 🔧 Prérequis

- Python 3.7+
- pygame (pour la détection de manette)
- tkinter (inclus avec Python sur la plupart des systèmes)
- Une manette PS5 connectée (USB ou Bluetooth)

## 💡 Astuces

### Enregistrement
- Préparez votre séquence avant de commencer
- Attendez bien le signal "🔴 ENREGISTREMENT" avant d'agir
- Les joysticks et triggers sont capturés avec une précision de 3 décimales

### Lecture
- Le mode visuel affiche uniquement les inputs (pas d'injection système)
- Pour une vraie injection, utilisez les autres outils du SDK (`gui_player.py`)
- La lecture en boucle est utile pour le farming automatique

### Test
- Le monitoring rafraîchit toutes les 50ms
- Seuls les changements significatifs sont affichés
- Utilisez la zone morte de 0.15 pour éviter le drift des joysticks

## 🆘 Dépannage

### "Aucune manette détectée"
- Vérifiez que votre manette est connectée (USB ou Bluetooth)
- Sur macOS, fermez PS Remote Play s'il capture la manette
- Reconnectez la manette et relancez l'application

### La fenêtre se fige pendant l'enregistrement
- C'est normal, l'interface attend vos inputs
- Appuyez sur TRIANGLE pour commencer
- Appuyez sur CIRCLE pour terminer

### Les macros ne s'affichent pas
- Cliquez sur "🔄 Actualiser"
- Vérifiez que le dossier `macros/` contient des fichiers `.json`
- Les fichiers `.txt` ne sont pas listés (c'est un format différent)

## 🔄 Compatibilité

Cette interface fonctionne avec :
- ✅ macOS (lecture de manette)
- ✅ Windows (lecture de manette)
- ✅ Linux (lecture de manette)

**Note** : Pour l'injection réelle des inputs (envoyer les commandes au jeu), utilisez :
- Sur Windows : `gui_player.py` avec vJoy
- Sur macOS : Limité (pas de vraie injection virtuelle)

## 📚 Voir Aussi

- `USAGE.md` - Documentation complète du SDK
- `MACROS_README.md` - Guide des macros textuelles
- `macro_player.py` - Version CLI de l'enregistrement
- `gui_player.py` - Interface pour jouer des macros textuelles

---

**Profitez bien de votre SDK PS5 Controller!** 🎮✨
