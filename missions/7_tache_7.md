# 07. Snapshot DORA

**19h25 • 15 min · Équipe de 3 · PixelForge / Game Night**

## Contexte

Les trois incidents obligatoires sont résolus. Le responsable de release ne se satisfait pas d’un simple voyant vert : il veut savoir à quelle vitesse PixelForge livre et à quel prix en matière de stabilité. Vous recevez l’historique d’une journée fictive et les temps réels de votre garde.

## Objectifs pédagogiques

Calculer et interpréter les quatre métriques DORA du projet, distinguer throughput et stability.

## Fichiers concernés

[`work/ops/DORA.md`](../work/ops/DORA.md) ; historique fourni [`private/data/release-history.csv`](../private/data/release-history.csv) (lecture seule).

## Votre mission

1. Lancez `./dora` (Windows : `.\dora.cmd`) pour afficher les données brutes.
2. Calculez Deployment Frequency, Lead Time for Changes, Change Failure Rate et Time to Restore sur l’historique. Choisissez une moyenne ou une médiane en précisant la méthode ; exprimez les unités.
3. Classez les métriques en throughput ou stability. Expliquez quelle métrique est principalement impactée par chacun de vos incidents et comparez vos durées de restauration à l’historique, sans mélanger les deux populations.
4. Proposez une priorité d’amélioration argumentée. Complétez [`DORA.md`](../work/ops/DORA.md).

## Résultat attendu

Quatre valeurs/estimations justifiées, unités, catégories, lien avec les incidents et conclusion.

## Validation

Relisez [`work/ops/DORA.md`](../work/ops/DORA.md) en équipe. Aucun check automatique ne peut juger la pertinence de votre interprétation. Faites un commit `docs:`.

## Indices progressifs

N’ouvrez un indice que si votre équipe est réellement bloquée. Discutez de chaque piste avant d’ouvrir la suivante.

<details>
<summary>Indice 1</summary>

Combien de releases sur une journée ? Quel est le temps entre merge et déploiement ?

</details>

<details>
<summary>Indice 2</summary>

Le taux d’échec est un rapport entre déploiements ayant causé un incident et déploiements totaux.

</details>

<details>
<summary>Indice 3</summary>

Pour le temps de restauration, ne comptez que les déploiements en incident ; indiquez si vous utilisez la moyenne ou la médiane.

</details>

## À expliquer à votre équipe

Pourquoi une fréquence élevée ne suffit-elle pas à caractériser une bonne release ?

---

[← Précédent](6_tache_6.md) · [Carte des missions](0_Intro.md) · [Suivant →](8_tache_8.md)
