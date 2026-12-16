# 09. GO LIVE !

**19h55 • 5 min · Équipe de 3 · PixelForge / Game Night**

## Contexte

Les joueurs sont devant les portes. Le responsable événementiel attend votre décision : ouvrez-vous Game Night ? Vous êtes responsables du verdict. Il faut une stack opérationnelle, des preuves de résolution et une transmission de garde exploitable.

## Objectifs pédagogiques

Valider la release de bout en bout, vérifier les livrables et présenter une décision de mise en service.

## Fichiers concernés

[`compose.yaml`](../compose.yaml), [`work/ops/TEAM.md`](../work/ops/TEAM.md), [`JOURNAL.md`](../work/ops/JOURNAL.md), [`DORA.md`](../work/ops/DORA.md), [`POSTMORTEM.md`](../work/ops/POSTMORTEM.md), historique Git.

## Votre mission

1. Lancez `./check go-live` (Windows : `.\check.cmd go-live`). Il contrôle les checks obligatoires, l’absence d’incident actif et l’état live de la stack.
2. Ouvrez le navigateur : catalogue de huit jeux, connexions DB/cache, aucun incident actif, 7/7 checks.
3. Vérifiez les livrables : rotation des rôles ([`TEAM.md`](../work/ops/TEAM.md)), [`journal`](../work/ops/JOURNAL.md), quatre métriques ([`DORA.md`](../work/ops/DORA.md)), [`post-mortem`](../work/ops/POSTMORTEM.md).
4. Vérifiez Git : au moins trois types de Conventional Commits (chore, fix, docs par exemple), aucun secret ni état généré commité.
5. Chaque membre présente une décision ou une correction qu’il comprend. Prononcez ensemble votre GO ou NO GO en vous appuyant sur les preuves.

## Résultat attendu

- Stack fonctionnelle, trois incidents résolus et attente PostgreSQL healthy conservée.
- Livrables complets et historique propre.
- Décision argumentée. Les bonus ne sont jamais nécessaires à la réussite.

## Validation

```bash
./check go-live
```

Windows PowerShell : `.\check.cmd go-live`. Un résultat `[OK]` autorise le passage à la suite. En cas de KO, corrigez la cause indiquée avant de relancer.

**20h00 : Game Night est live !** Si le groupe dispose encore de temps, [lancez le premier bonus](10_bonus_10.md). Sinon passez directement au débrief.

## Indices progressifs

N’ouvrez un indice que si votre équipe est réellement bloquée. Discutez de chaque piste avant d’ouvrir la suivante.

<details>
<summary>Indice 1</summary>

Un check vert passé il y a une heure ne prouve pas l’état présent : vérifiez la console.

</details>

<details>
<summary>Indice 2</summary>

Vérifiez que votre correction Too Fast est toujours dans Compose et que les documents sont renseignés.

</details>

<details>
<summary>Indice 3</summary>

Le GO suppose à la fois un service utilisable et une équipe capable d’expliquer ses décisions.

</details>

## À expliquer à votre équipe

Quelle preuve présenteriez-vous au responsable de release ? Que feriez-vous en cas de NO GO ?

---

[← Précédent](8_tache_8.md) · [Carte des missions](0_Intro.md) · [Suivant →](quizz_final.md)
