# Aide-mémoire de garde

| Besoin | Commande |
|---|---|
| Voir tous les services, même arrêtés | `docker compose ps -a` |
| Observer les logs API | `docker compose logs --tail=40 api` |
| Comparer les timings | `docker compose logs --timestamps api db` |
| Lire la configuration résolue | `docker compose config` |
| Tester Nginx | `docker compose exec -T gateway nginx -t` |
| Tester le chemin via le gateway | `docker compose exec -T gateway wget -qO- http://127.0.0.1/api/status` |
| Tester le chemin direct vers l'API | `docker compose exec -T gateway wget -qO- http://api:3000/api/status` |
| Inspecter l'historique | `git log --oneline` |

Les commandes d'observation ne modifient pas l'état. Choisissez celle qui permet de confirmer ou infirmer votre hypothèse. N'utilisez pas `docker compose config` dans une capture publique si elle contient des secrets.
