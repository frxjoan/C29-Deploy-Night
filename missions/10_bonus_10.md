# Bonus 01. Bad Gateway

**Optionnel · Équipe de 3 · PixelForge / Game Night**

## Contexte

La soirée a reçu son feu vert. Mais un nouveau signal apparaît : les appels /api renvoient 502 alors que les containers semblent démarrés. Le frontend reste accessible. L’équipe réseau vous demande de suivre le chemin HTTP complet.

## Objectifs pédagogiques

Distinguer santé d’un processus et chemin de requête ; inspecter le reverse proxy.

## Fichiers concernés

[`work/config/default.conf`](../work/config/default.conf), logs gateway et API. Journal : [`work/ops/JOURNAL.md`](../work/ops/JOURNAL.md).

## Votre mission

1. Faites tourner les rôles. Depuis la racine, déclenchez la panne :

   ```bash
   ./incident 4
   ```

   Windows : `.\incident.cmd 4`. Attendez la fin du script. Une erreur Docker peut être le symptôme attendu.

2. Observez le navigateur si le gateway répond, puis `docker compose ps -a` et les logs ciblés. Ne consultez pas le code des injecteurs.
3. Comparez une requête directe vers l’API depuis le réseau Docker avec la même requête via le gateway. Localisez la frontière de panne, corrigez la configuration Nginx réellement montée et validez.
4. Notez la preuve, l’hypothèse, la correction et les heures dans [`work/ops/JOURNAL.md`](../work/ops/JOURNAL.md). Lancez le check dédié ; lui seul clôture l’incident et arrête le chronomètre.
5. Faites un commit ciblé si des fichiers suivis ont changé. Documentez les changements `.env` sans les valeurs sensibles.

## Résultat attendu

API directe et via gateway opérationnelles, catalogue accessible.

## Validation

```bash
./check bonus-4
```

Windows PowerShell : `.\check.cmd bonus-4`. Un résultat `[OK]` autorise le passage à la suite. En cas de KO, corrigez la cause indiquée avant de relancer.

## Indices progressifs

N’ouvrez un indice que si votre équipe est réellement bloquée. Discutez de chaque piste avant d’ouvrir la suivante.

<details>
<summary>Indice 1</summary>

Comparez les deux chemins HTTP.

</details>

<details>
<summary>Indice 2</summary>

Inspectez le fichier monté dans Nginx, pas uniquement le modèle dans private.

</details>

<details>
<summary>Indice 3</summary>

Le port cible du proxy correspond-il au port interne écouté par l’API ?

</details>

## À expliquer à votre équipe

Pourquoi docker compose ps peut être rassurant alors que l’utilisateur reçoit une 502 ?

---

[← Précédent](9_tache_9.md) · [Carte des missions](0_Intro.md) · [Suivant →](11_bonus_11.md)
