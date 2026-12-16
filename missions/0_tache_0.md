# 00. Prendre son poste

**17h00 • 10 min · Équipe de 3 · PixelForge / Game Night**

## Contexte

Le canal d’astreinte vient de s’ouvrir. Le chef de projet vous transmet le kit Game Night ; les équipes événementielles comptent sur vous. Avant de toucher à la release, assurez-vous que votre poste ne génère pas lui-même les pannes que vous devrez analyser. Une installation Docker mal démarrée ou un port déjà utilisé peut vous faire perdre une demi-heure.

## Objectifs pédagogiques

Vérifier Docker et Compose, préparer les outils et organiser la collaboration. Savoir reconnaître un problème d’environnement plutôt qu’un défaut de l’application.

## Fichiers concernés

[`README.md`](../README.md), [`compose.yaml`](../compose.yaml), [`work/ops/TEAM.md`](../work/ops/TEAM.md), [`work/ops/JOURNAL.md`](../work/ops/JOURNAL.md), [`.env.example`](../.env.example).

## Votre mission

1. Ouvrez la racine du projet dans VS Code et vérifiez que Docker est démarré.
2. Lancez le preflight ci-dessous. Il contrôle les images, le réseau npm, les ports, la configuration et crée `.env` à partir de [`.env.example`](../.env.example). Le premier téléchargement peut prendre du temps : idéalement réalisez-le avant le créneau.
3. Identifiez A, B et C dans [`TEAM.md`](../work/ops/TEAM.md). Choisissez un poste de travail commun pour la stack ; les autres étudiants peuvent lire les fichiers et assister au diagnostic.
4. Initialisez Git si nécessaire avec `git init`, puis `git add .` et `git commit -m "chore: initialize deploy night starter"`. Vérifiez avec `git status` que `.env` et les états générés ne sont pas suivis.
5. Parcourez le schéma d’architecture. Reformulez le chemin d’une requête catalogue.

## Résultat attendu

- `PREFLIGHT VALIDE`.
- Rôles renseignés, dépôt initialisé, aucun secret suivi.

## Validation

```bash
./check env
```

Windows PowerShell : `.\check.cmd env`. Un résultat `[OK]` autorise le passage à la suite. En cas de KO, corrigez la cause indiquée avant de relancer.

## Indices progressifs

N’ouvrez un indice que si votre équipe est réellement bloquée. Discutez de chaque piste avant d’ouvrir la suivante.

<details>
<summary>Indice 1</summary>

Docker Desktop est-il ouvert ? `docker version` distingue le client du daemon.

</details>

<details>
<summary>Indice 2</summary>

`docker compose version` doit répondre. Si npm échoue, lisez le message du preflight et la documentation de dépannage.

</details>

<details>
<summary>Indice 3</summary>

Si un port est occupé, utilisez des ports libres dans [`.env`](../.env.example) et relancez le preflight ; ne fermez pas un processus inconnu.

</details>

## À expliquer à votre équipe

Quelle différence entre Docker installé et Docker opérationnel ? Pourquoi un seul poste de garde pour trois personnes ?

---

[← Précédent](0_Intro.md) · [Carte des missions](0_Intro.md) · [Suivant →](1_tache_1.md)
