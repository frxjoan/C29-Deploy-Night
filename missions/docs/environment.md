# Dépannage environnement

Utilisez ce document uniquement si une étape est bloquée. Les commandes se lancent à la racine. Python 3.9+, Docker et Compose v2 sont requis. Sous Windows, utilisez PowerShell et les lanceurs `.cmd` ; Python doit être disponible via `py -3` ou `python`. Docker Desktop doit être en mode containers Linux. Sous macOS/Linux, si un ZIP a perdu ses permissions, utilisez `chmod +x check incident dora` ou `sh ./check env`. Le kit n'est pas compatible iOS/iPadOS.

- **Docker ne répond pas** : vérifiez `docker version` et `docker compose version`, puis démarrez Docker Desktop/Engine.
- **npm inaccessible** : relancez le preflight ; vérifiez proxy/VPN/DNS. Sous Linux, il peut tester et activer le réseau host pour le build.
- **Ports déjà occupés avant la garde** : identifiez le conflit ; choisissez deux ports distincts dans `.env`, puis relancez le preflight. Les liens navigateur devront utiliser `GATEWAY_PORT`.
- **Build frontend** : vérifiez les chemins des ressources et la copie explicite de la configuration Nginx fournie. `docker compose build --no-cache frontend` reconstruit uniquement l'image frontend.
- **502** : `docker compose ps -a`, `docker compose logs --tail=40 gateway frontend api`, puis `docker compose exec -T gateway nginx -t`. Le check dédié à l'incident reste prioritaire si un incident est actif.
- **Docker signale un problème de montage** : vérifiez que `work/config/default.conf` est un fichier et que `runtime/` est un dossier créé par le preflight. Ne supprimez pas vos données.
- **Arrêt propre après la garde** : `docker compose down` (sans `-v`), depuis le dossier du projet. Pour recommencer avec une équipe neuve, arrêtez d'abord la stack de ce projet puis utilisez une nouvelle extraction et un `.env` neuf. Les volumes existants du projet sont conservés ; les identifiants fictifs doivent rester cohérents.

Les outils n'ont pas besoin de privilèges supplémentaires ni de Docker socket monté dans l'application. Ne lancez pas `docker system prune` ni `docker compose down -v` pour diagnostiquer une panne.
