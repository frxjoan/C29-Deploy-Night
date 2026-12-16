# Journal de garde

## Task 1 - Containeriser l'API

Pour chaque incident, ajoutez une entrée. N'inscrivez aucun mot de passe.

| Incident | Début | Symptôme | Premier signal / commande | Hypothèse testée | Correction | Check / heure de rétablissement |
|---|---|---|---|---|---|---|
| 01 | 15h21 | Échec du build de l'API | `docker build -t api` : requires 1 argument | Contexte de construction manquant | `docker build -t api .` | Résolu |
| 02 | 15h27 | Fichier server.js introuvable | ENOENT: no such file or directory | Fichier non copié dans l'image | Ajout de `COPY . .` dans le Dockerfile | [OK] à 15h29 |
| 03 | 15h38 | Le backend ne démarre pas | `docker logs backend` : MODULE_NOT_FOUND | Utilisation probable d'une ancienne image | Reconstruction de l'image et recréation du conteneur | Erreur disparue à 15h41 |
| 04 | 15h39 | Dockerfile introuvable | `docker build -t api .` | Mauvais dossier | Build depuis work/api | Build réussi à 15h41 |
| 05 | 15h41 | Connexion à PostgreSQL impossible | `docker logs backend` : ENOTFOUND db | API lancée seule sans accès à PostgreSQL | Aucune correction pour le moment | Non résolu |


## Task 2 - Containeriser le frontend

| Incident | Début | Symptôme | Premier signal / commande | Hypothèse testée | Correction | Check / heure de rétablissement |
|---|---|---|---|---|---|---|
| 01 | 15h54 | Échec du build du frontend | RUN npm install : npm not found | npm absent de l'image Nginx et inutile pour un frontend statique | Suppression de `RUN npm install` | Build réussi à 15h54 |
| 02 | 15h54 | Conteneur nginx introuvable | `docker logs nginx` : No such container | Aucun conteneur nommé nginx | Création du conteneur frontend et utilisation de `docker logs frontend` | Nginx démarré à 15h55 |
| 03 | 15h56 | Échec de la validation du frontend | `./check frontend` : [KO] | Fichiers assets copiés au mauvais endroit | Ajout de `COPY assets/ ./assets/` | [OK] à 16h09 |
| 04 | 16h03 | Échec du build du frontend | assets not found | Mauvais chemin source dans COPY | Séparation des deux instructions COPY | [OK] à 16h09 |


## Task 3 - Déployer Game Night

| Incident | Début | Symptôme | Premier signal / commande | Hypothèse testée | Correction | Check / heure de rétablissement |
|---|---|---|---|---|---|---|
|  |  |  |  |  |  |  |

## Task 4 - Ghost Host

| Incident | Début | Symptôme | Premier signal / commande | Hypothèse testée | Correction | Check / heure de rétablissement |
|---|---|---|---|---|---|---|
| 01 | 18h20 | API offline, DB & Cache Redis unknown. L’API ne parvient plus à joindre PostgreSQL. Les requêtes catalogue échouent. | `docker compose ps -a`: APi Exited (1), <br> `docker logs backend`: Database is not ready | Les autres services sont introuvables car l'API est indisponible. L'api s'appelé tous seul avec 127.0.0.1 dans le .env | remettre db dans le .env | [OK] à 17h50 |

