# 05. Too Fast

**18h40 • 25 min · Équipe de 3 · PixelForge / Game Night**

## Contexte

La première alerte est clôturée. Les équipes veulent désormais redémarrer la plateforme pour s’assurer qu’elle supportera une maintenance. Le cold start est déclenché ; la base met volontairement du temps à accepter les connexions. L’API se lance trop tôt et s’arrête. Le deuxième Commander prend la main.

## Objectifs pédagogiques

Distinguer démarrage et disponibilité ; comprendre healthcheck, readiness et depends_on.

## Fichiers concernés

[`compose.yaml`](../compose.yaml), [`.env`](../.env.example) et logs API/DB. Journal : [`work/ops/JOURNAL.md`](../work/ops/JOURNAL.md).

## Votre mission

1. Faites tourner les rôles. Depuis la racine, déclenchez la panne :

   ```bash
   ./incident 2
   ```

   Windows : `.\incident.cmd 2`. Attendez la fin du script. Une erreur Docker peut être le symptôme attendu.

2. Observez le navigateur si le gateway répond, puis `docker compose ps -a` et les logs ciblés. Ne consultez pas le code des injecteurs.
3. Comparez les logs horodatés de la base et de l’API. Prouvez que le problème est le timing, pas le host ou le mot de passe. Faites déclarer son état de santé à PostgreSQL et rendez la dépendance API fiable. Conservez le délai de simulation de 15 secondes jusqu’au check : supprimer le délai ne résout pas la cause. Le check effectuera un vrai cold start et retirera le délai local après validation.
4. Notez la preuve, l’hypothèse, la correction et les heures dans [`work/ops/JOURNAL.md`](../work/ops/JOURNAL.md). Lancez le check dédié ; lui seul clôture l’incident et arrête le chronomètre.
5. Faites un commit ciblé si des fichiers suivis ont changé. Documentez les changements `.env` sans les valeurs sensibles.

## Résultat attendu

PostgreSQL est healthy, l’API attend cet état, et le redémarrage complet fonctionne malgré le délai.

## Validation

```bash
./check incident-2
```

Windows PowerShell : `.\check.cmd incident-2`. Un résultat `[OK]` autorise le passage à la suite. En cas de KO, corrigez la cause indiquée avant de relancer.

## Indices progressifs

N’ouvrez un indice que si votre équipe est réellement bloquée. Discutez de chaque piste avant d’ouvrir la suivante.

<details>
<summary>Indice 1</summary>

Comparez le démarrage du container et le moment où PostgreSQL accepte les connexions.

</details>

<details>
<summary>Indice 2</summary>

Le starter contient déjà un exemple de healthcheck Redis dans [`compose.yaml`](../compose.yaml). Lisez-le et identifiez un outil équivalent côté PostgreSQL.

</details>

<details>
<summary>Indice 3</summary>

Comment exprimer une dépendance à un état `healthy` plutôt qu’à un simple `started` ? Le test doit vérifier la disponibilité réelle, pas seulement la présence du processus.

</details>

## À expliquer à votre équipe

Quelle différence entre started et ready ? Que garantit service_healthy au démarrage, et que ne garantit-il pas ensuite ?

---

[← Précédent](4_tache_4.md) · [Carte des missions](0_Intro.md) · [Suivant →](6_tache_6.md)
