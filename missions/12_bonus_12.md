# Bonus 03. Access Denied

**Optionnel · Équipe de 3 · PixelForge / Game Night**

## Contexte

Le dernier changement de release est refusé par la base. Le serveur PostgreSQL est présent, mais l’API ne peut plus s’authentifier. L’équipe sécurité vous demande de rétablir les accès sans exposer de secrets ni réinitialiser les données.

## Objectifs pédagogiques

Distinguer erreur d’authentification, réseau et disponibilité ; gérer les variables d’environnement.

## Fichiers concernés

[`.env`](../.env.example), [`compose.yaml`](../compose.yaml), logs API (ne publiez aucun secret). Journal : [`work/ops/JOURNAL.md`](../work/ops/JOURNAL.md).

## Votre mission

1. Faites tourner les rôles. Depuis la racine, déclenchez la panne :

   ```bash
   ./incident 6
   ```

   Windows : `.\incident.cmd 6`. Attendez la fin du script. Une erreur Docker peut être le symptôme attendu.

2. Observez le navigateur si le gateway répond, puis `docker compose ps -a` et les logs ciblés. Ne consultez pas le code des injecteurs.
3. Identifiez l’erreur d’authentification. Comparez les variables réellement lues par la DB et l’API. Corrigez le client qui se connecte sans supprimer le volume, changer le mot de passe serveur ni écrire de secret dans Git.
4. Notez la preuve, l’hypothèse, la correction et les heures dans [`work/ops/JOURNAL.md`](../work/ops/JOURNAL.md). Lancez le check dédié ; lui seul clôture l’incident et arrête le chronomètre.
5. Faites un commit ciblé si des fichiers suivis ont changé. Documentez les changements `.env` sans les valeurs sensibles.

## Résultat attendu

Authentification rétablie, catalogue et cache opérationnels.

## Validation

```bash
./check bonus-6
```

Windows PowerShell : `.\check.cmd bonus-6`. Un résultat `[OK]` autorise le passage à la suite. En cas de KO, corrigez la cause indiquée avant de relancer.

## Indices progressifs

N’ouvrez un indice que si votre équipe est réellement bloquée. Discutez de chaque piste avant d’ouvrir la suivante.

<details>
<summary>Indice 1</summary>

Cherchez authentication failed ou password authentication failed.

</details>

<details>
<summary>Indice 2</summary>

La base et l’API ne lisent pas forcément les mêmes variables.

</details>

<details>
<summary>Indice 3</summary>

Corrigez la configuration du client qui se connecte, pas les données ou le code du serveur.

</details>

## À expliquer à votre équipe

Pourquoi supprimer le volume serait-il une mauvaise réponse ? Comment traiteriez-vous les secrets en production ?

---

[← Précédent](11_bonus_11.md) · [Carte des missions](0_Intro.md) · [Suivant →](quizz_final.md)
