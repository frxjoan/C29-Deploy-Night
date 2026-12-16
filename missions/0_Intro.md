# Bienvenue chez PixelForge

## Votre garde commence

Il est 17h00. Dans trois heures, Game Night accueille ses premiers joueurs. L'équipe produit a terminé le catalogue, les designers ont livré l'interface et les développeurs ont poussé la release candidate. Le responsable événementiel vous a transmis le kit de déploiement. Il ne vous demande pas d'ajouter un jeu ni de changer un bouton : il vous demande une plateforme qui fonctionne, une équipe capable de réagir et un historique qui permette à la prochaine garde de comprendre vos décisions.

Vous êtes trois ingénieurs DevOps d'astreinte. Vous disposez du code existant, d'un starter Compose et d'outils de validation. Les incidents sont réels dans vos containers, mais l'environnement est local et sans utilisateur réel. À vous de choisir les commandes, analyser les faits et décider des corrections. Le coach ne vous donne pas les réponses pendant la garde ; si un prérequis technique est impossible à satisfaire, signalez-le avant de commencer.

## Architecture

```mermaid
flowchart TD
  B[Navigateur :8080] --> G[Gateway Nginx :80]
  G --> F[Frontend Nginx :80]
  G --> A[API Node :3000]
  A --> D[PostgreSQL :5432]
  A --> R[Redis :6379]
```

Le navigateur utilise un port publié sur la machine. Le gateway distribue les requêtes vers le frontend statique ou l'API. Celle-ci récupère les jeux dans PostgreSQL et utilise Redis comme cache optionnel. Node 20 Alpine, Nginx 1.27 Alpine, PostgreSQL 16 Alpine et Redis 7 Alpine sont imposés.

## La règle des trois rôles

| Incident | Incident Commander | Navigator | Scribe |
|---|---|---|---|
| 01 | A | B | C |
| 02 | B | C | A |
| 03 | C | A | B |

Le Commander décide de la prochaine action et garde le rythme. Le Navigator explore les logs et la configuration. Le Scribe garde les faits, commandes, hypothèses et heures dans [`work/ops/JOURNAL.md`](../work/ops/JOURNAL.md). Chacun doit pouvoir expliquer la correction. Faites tourner les rôles aussi lors des bonus.

## Carte de garde

| Heure fictive | Mission | Temps |
|---|---|---:|
| 17:00 | [00. Prendre son poste](0_tache_0.md) | 10 min |
| 17:10 | [01. Containeriser l'API](1_tache_1.md) | 25 min |
| 17:35 | [02. Containeriser le frontend](2_tache_2.md) | 20 min |
| 17:55 | [03. Déployer Game Night](3_tache_3.md) | 25 min |
| 18:20 | [04. Ghost Host](4_tache_4.md) | 20 min |
| 18:40 | [05. Too Fast](5_tache_5.md) | 25 min |
| 19:05 | [06. Port Collision](6_tache_6.md) | 20 min |
| 19:25 | [07. Snapshot DORA](7_tache_7.md) | 15 min |
| 19:40 | [08. Post-mortem blameless](8_tache_8.md) | 15 min |
| 19:55 | [09. GO LIVE !](9_tache_9.md) | 5 min |

Les horaires sont fictifs. Le compteur commence au preflight réussi et sert de repère : il ne bloque aucune action. Bonus facultatifs après le go-live : [Bad Gateway](10_bonus_10.md), [Cache Phantom](11_bonus_11.md), [Access Denied](12_bonus_12.md). Terminez par le [débrief](quizz_final.md).

## Votre espace de travail

- [`work/api/`](../work/api/) : code fourni et [`Dockerfile`](../work/api/Dockerfile) à compléter.
- [`work/frontend/`](../work/frontend/) : design et assets fournis, [`Dockerfile`](../work/frontend/Dockerfile) à compléter.
- [`work/config/default.conf`](../work/config/default.conf) : configuration du gateway, utile lors d'un bonus.
- [`work/ops/`](../work/ops/) : [`équipe`](../work/ops/TEAM.md), [`journal`](../work/ops/JOURNAL.md), [`DORA`](../work/ops/DORA.md) et [`post-mortem`](../work/ops/POSTMORTEM.md).
- [`compose.yaml`](../compose.yaml) : orchestration à lire et à faire évoluer ; [`.env`](../.env.example) : configuration locale générée au preflight.
- `private/` : contrôles, injecteurs, base et données de release. Ne modifiez pas ces fichiers et ne cherchez pas les solutions dans les outils. Ce dossier n'est pas un coffre-fort : la séparation est une règle pédagogique.
- `runtime/` et `.incident-state/` : état produit par les outils, ignoré par Git. Ne les éditez pas.

## Méthode d'intervention

1. Observez le symptôme côté utilisateur, puis les services et leurs logs.
2. Formulez une hypothèse : quelle frontière du système est en cause et quelle preuve la confirmerait ?
3. Testez cette hypothèse avec la plus petite action utile.
4. Corrigez la configuration concernée sans dénaturer l'application.
5. Validez, documentez, commitez les fichiers pertinents.

Ne supprimez pas les volumes, ne désactivez pas les checks et ne changez pas les scripts. Les fichiers de configuration locaux contenant des secrets ne doivent pas être commités. Préservez les données et le design.

**Premier ordre de mission : [0_tache_0.md](0_tache_0.md).**
