# 04. Ghost Host

**18h20 • 20 min · Équipe de 3 · PixelForge / Game Night**

## Contexte

Le catalogue vient de disparaître alors que la release était saine une minute plus tôt. Le navigateur répond toujours, mais les appels catalogue échouent. Un changement de configuration a été déployé ; l’API ne parvient plus à établir sa connexion PostgreSQL et quitte au démarrage. Le premier Commander prend la garde.

## Objectifs pédagogiques

Diagnostiquer une erreur de connexion, comprendre le DNS Compose et la portée de localhost.

## Fichiers concernés

Configuration de la stack : [`compose.yaml`](../compose.yaml), [`.env`](../.env.example) ; logs API et DB. Journal : [`work/ops/JOURNAL.md`](../work/ops/JOURNAL.md).

## Votre mission

1. Faites tourner les rôles. Depuis la racine, déclenchez la panne :

   ```bash
   ./incident 1
   ```

   Windows : `.\incident.cmd 1`. Attendez la fin du script. Une erreur Docker peut être le symptôme attendu.

2. Observez le navigateur si le gateway répond, puis `docker compose ps -a` et les logs ciblés. Ne consultez pas le code des injecteurs.
3. Identifiez le service qui échoue et le premier message significatif. Vérifiez la destination de connexion de l’API et comparez-la à l’architecture. Formulez votre hypothèse avant d’éditer la configuration. Rétablissez le catalogue sans changer le code Node.
4. Notez la preuve, l’hypothèse, la correction et les heures dans [`work/ops/JOURNAL.md`](../work/ops/JOURNAL.md). Lancez le check dédié ; lui seul clôture l’incident et arrête le chronomètre.
5. Faites un commit ciblé si des fichiers suivis ont changé. Documentez les changements `.env` sans les valeurs sensibles.

## Résultat attendu

API et PostgreSQL communiquent de nouveau ; catalogue accessible ; check validé.

## Validation

```bash
./check incident-1
```

Windows PowerShell : `.\check.cmd incident-1`. Un résultat `[OK]` autorise le passage à la suite. En cas de KO, corrigez la cause indiquée avant de relancer.

## Indices progressifs

N’ouvrez un indice que si votre équipe est réellement bloquée. Discutez de chaque piste avant d’ouvrir la suivante.

<details>
<summary>Indice 1</summary>

Quel service quitte ? Commencez par ses logs.

</details>

<details>
<summary>Indice 2</summary>

Repérez le host et le port vers lesquels l’API tente de se connecter.

</details>

<details>
<summary>Indice 3</summary>

Dans un réseau Compose, comment un service retrouve-t-il un autre service ? Que représente localhost pour un processus dans un container ?

</details>

## À expliquer à votre équipe

Pourquoi localhost a-t-il causé la panne ? Pourquoi un container en cours d’exécution ne garantit-il pas un service disponible ?

---

[← Précédent](3_tache_3.md) · [Carte des missions](0_Intro.md) · [Suivant →](5_tache_5.md)
