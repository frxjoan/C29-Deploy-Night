# 08. Post-mortem blameless

**19h40 • 15 min · Équipe de 3 · PixelForge / Game Night**

## Contexte

L’ouverture approche. Vous devez transmettre une trace utile à la prochaine garde. Le manager ne cherche pas la personne qui a introduit l’erreur, mais les conditions qui l’ont rendue possible et les actions qui réduiraient le risque à l’avenir. Choisissez l’incident qui vous semble le plus instructif.

## Objectifs pédagogiques

Rédiger une analyse factuelle, distinguer impact, cause et correction, proposer des mesures préventives.

## Fichiers concernés

[`work/ops/POSTMORTEM.md`](../work/ops/POSTMORTEM.md), [`work/ops/JOURNAL.md`](../work/ops/JOURNAL.md), [`work/ops/DORA.md`](../work/ops/DORA.md).

## Votre mission

1. Choisissez un incident obligatoire. Reconstituez la timeline depuis le [`journal`](../work/ops/JOURNAL.md).
2. Décrivez le symptôme et l’impact utilisateur, la cause technique et le signal qui a permis de l’isoler dans [`POSTMORTEM.md`](../work/ops/POSTMORTEM.md).
3. Indiquez la correction validée et proposez trois actions préventives concrètes (test, configuration, alerte, documentation…). Donnez à chacune une priorité et un résultat observable.
4. Reliez l’incident aux métriques [`DORA`](../work/ops/DORA.md). Relisez à trois et supprimez toute formulation accusatrice.

## Résultat attendu

Timeline cohérente, impact, cause système, preuves, trois actions et lien DORA. Aucun nom de coupable.

## Validation

Validation humaine : chaque membre doit pouvoir expliquer la cause et justifier une action. Commitez le document.

## Indices progressifs

N’ouvrez un indice que si votre équipe est réellement bloquée. Discutez de chaque piste avant d’ouvrir la suivante.

<details>
<summary>Indice 1</summary>

Distinguez le premier symptôme de la cause technique.

</details>

<details>
<summary>Indice 2</summary>

Une action de prévention doit modifier le système ou le processus, pas simplement demander à quelqu’un de faire attention.

</details>

<details>
<summary>Indice 3</summary>

Pour chaque action, demandez-vous comment la prochaine équipe vérifiera qu’elle est réellement efficace.

</details>

## À expliquer à votre équipe

Pourquoi un post-mortem blameless favorise-t-il la fiabilité ? Quelle action aurait raccourci votre temps de restauration ?

---

[← Précédent](7_tache_7.md) · [Carte des missions](0_Intro.md) · [Suivant →](9_tache_9.md)
