# Bonus 02. Cache Phantom

**Optionnel · Équipe de 3 · PixelForge / Game Night**

## Contexte

Le catalogue est toujours là : aucun joueur ne signale d’indisponibilité. Pourtant, le tableau d’observabilité indique que les requêtes ne bénéficient plus du cache. L’équipe souhaite éviter que la base supporte seule toute la charge.

## Objectifs pédagogiques

Reconnaître le mode dégradé et vérifier le fallback PostgreSQL puis le retour du cache.

## Fichiers concernés

[`.env`](../.env.example), [`compose.yaml`](../compose.yaml), logs API/cache. Journal : [`work/ops/JOURNAL.md`](../work/ops/JOURNAL.md).

## Votre mission

1. Faites tourner les rôles. Depuis la racine, déclenchez la panne :

   ```bash
   ./incident 5
   ```

   Windows : `.\incident.cmd 5`. Attendez la fin du script. Une erreur Docker peut être le symptôme attendu.

2. Observez le navigateur si le gateway répond, puis `docker compose ps -a` et les logs ciblés. Ne consultez pas le code des injecteurs.
3. Prouvez que l’API reste disponible avec PostgreSQL. Observez les logs Redis côté API et identifiez sa destination de connexion. Rétablissez la connexion sans rendre le cache indispensable au démarrage. Vérifiez plusieurs appels catalogue.
4. Notez la preuve, l’hypothèse, la correction et les heures dans [`work/ops/JOURNAL.md`](../work/ops/JOURNAL.md). Lancez le check dédié ; lui seul clôture l’incident et arrête le chronomètre.
5. Faites un commit ciblé si des fichiers suivis ont changé. Documentez les changements `.env` sans les valeurs sensibles.

## Résultat attendu

Redis est joignable par l’API et une réponse catalogue provient réellement du cache.

## Validation

```bash
./check bonus-5
```

Windows PowerShell : `.\check.cmd bonus-5`. Un résultat `[OK]` autorise le passage à la suite. En cas de KO, corrigez la cause indiquée avant de relancer.

## Indices progressifs

N’ouvrez un indice que si votre équipe est réellement bloquée. Discutez de chaque piste avant d’ouvrir la suivante.

<details>
<summary>Indice 1</summary>

Observez d’abord le statut de la base et du cache, puis la source des données.

</details>

<details>
<summary>Indice 2</summary>

Les logs API contiennent-ils un signal sur la connexion Redis ?

</details>

<details>
<summary>Indice 3</summary>

Comparez le nom du service cache dans Compose avec la configuration du client.

</details>

## À expliquer à votre équipe

Une dégradation sans panne totale est-elle un incident ? Pourquoi ?

---

[← Précédent](10_bonus_10.md) · [Carte des missions](0_Intro.md) · [Suivant →](12_bonus_12.md)
