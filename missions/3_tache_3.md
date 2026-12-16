# 03. Déployer Game Night

**17h55 • 25 min · Équipe de 3 · PixelForge / Game Night**

## Contexte

Les deux images sont prêtes. Il reste à faire fonctionner l’ensemble : gateway, frontend, API, PostgreSQL et Redis. Le responsable événementiel souhaite une première démonstration. Un container démarré ne signifie pas que le parcours utilisateur fonctionne : le catalogue doit réellement provenir de la base, et Redis doit être disponible.

## Objectifs pédagogiques

Lire Compose, comprendre les ports, réseaux, variables, dépendances et volumes, puis contrôler la disponibilité de bout en bout.

## Fichiers concernés

[`compose.yaml`](../compose.yaml), [`.env`](../.env.example), [`work/config/default.conf`](../work/config/default.conf) (à lire).

## Votre mission

1. Lisez le starter [`compose.yaml`](../compose.yaml) et identifiez pour chaque service son image ou contexte de build, ses ports, variables, dépendances et volumes.
2. Exécutez `docker compose config` pour vérifier la configuration résolue (ne partagez pas les valeurs sensibles).
3. Lancez `./check stack` (Windows : `.\check.cmd stack`). Pour éviter une panne de timing prématurée, ce check démarre d’abord la base et le cache, attend la disponibilité initiale, puis lance `docker compose up -d --build` et contrôle le parcours HTTP.
4. Utilisez `docker compose ps -a` et `docker compose logs --tail=30` pour comprendre l’état des services.
5. Ouvrez `http://localhost:8080` (ou votre GATEWAY_PORT). Observez le catalogue, la santé et la source des données. Notez votre état de référence avant de continuer.
6. Ne corrigez pas encore la dépendance PostgreSQL : vous serez confrontés à ce sujet pendant la garde.

## Résultat attendu

- Les cinq services sont présents ; le catalogue contient huit jeux.
- L’API communique avec PostgreSQL et Redis, le gateway sert l’interface.
- Les étudiants savent expliquer le trajet navigateur → gateway → frontend/API → données.

## Validation

```bash
./check stack
```

Windows PowerShell : `.\check.cmd stack`. Un résultat `[OK]` autorise le passage à la suite. En cas de KO, corrigez la cause indiquée avant de relancer.

![Console Game Night de référence, avant les améliorations de suivi](assets/game-night-reference.png)

## Indices progressifs

N’ouvrez un indice que si votre équipe est réellement bloquée. Discutez de chaque piste avant d’ouvrir la suivante.

<details>
<summary>Indice 1</summary>

Comparez `image:` et `build:`. Lesquels de vos services construisent une image locale ?

</details>

<details>
<summary>Indice 2</summary>

Les ports internes ne sont pas les ports publiés. Observez également le volume de PostgreSQL.

</details>

<details>
<summary>Indice 3</summary>

Si le navigateur affiche une 502, inspectez d’abord `docker compose ps -a`, puis les logs du gateway et du service cible.

</details>

## À expliquer à votre équipe

Pourquoi Compose est-il utile ici ? Quel service porte les données persistantes ? Quel est le rôle du gateway ?

---

[← Précédent](2_tache_2.md) · [Carte des missions](0_Intro.md) · [Suivant →](4_tache_4.md)
