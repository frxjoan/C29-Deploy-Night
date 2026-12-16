# Deploy Night | Game Night

**17h00. PixelForge vous confie la release. À 20h00, les joueurs arrivent.**

![Game Night, interface de référence du kit original](missions/assets/game-night-reference.png)

## Où commencer ?

Toutes les consignes se trouvent dans `missions/`. Les chemins de fichiers et les commandes des missions sont donnés depuis la racine du projet, pas depuis le dossier `missions/`.

1. Ouvrez [0_Intro.md](missions/0_Intro.md) : le scénario, les règles et la carte des missions.
2. Suivez [0_tache_0.md](missions/0_tache_0.md), puis les tâches dans l'ordre.
3. Modifiez uniquement `work/`, `compose.yaml` et votre `.env` local. `private/` contient les outils fournis : ne le modifiez pas.

Prérequis : Docker Desktop (macOS/Windows) ou Docker Engine + Compose v2 (Linux), Python 3.9+, Git et une connexion Internet pour les images/npm. Lancez les commandes depuis la racine du projet. Windows PowerShell : utilisez `.\check.cmd`, `.\incident.cmd`, `.\dora.cmd` à la place de `./check`, `./incident`, `./dora`.

Problème d'installation ? [Dépannage](missions/docs/environment.md). N'ouvrez pas les bonus avant la fin du parcours obligatoire.
