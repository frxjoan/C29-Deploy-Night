# 06. Port Collision

**19h05 • 20 min · Équipe de 3 · PixelForge / Game Night**

## Contexte

Dernière rotation obligatoire. À moins d’une heure de l’ouverture, une tentative de redéploiement échoue avant même que l’API puisse répondre. La console du terminal indique une ressource déjà utilisée sur la machine. Le troisième Commander doit identifier le conflit sans arrêter arbitrairement les applications du poste.

## Objectifs pédagogiques

Comprendre le mapping de ports, distinguer EXPOSE et ports, lire les erreurs Docker.

## Fichiers concernés

[`compose.yaml`](../compose.yaml), [`.env`](../.env.example), état et sortie Docker. Journal : [`work/ops/JOURNAL.md`](../work/ops/JOURNAL.md).

## Votre mission

1. Faites tourner les rôles. Depuis la racine, déclenchez la panne :

   ```bash
   ./incident 3
   ```

   Windows : `.\incident.cmd 3`. Attendez la fin du script. Une erreur Docker peut être le symptôme attendu.

2. Observez le navigateur si le gateway répond, puis `docker compose ps -a` et les logs ciblés. Ne consultez pas le code des injecteurs.
3. Lisez le message d’erreur affiché par l’injecteur. Identifiez quel port est déjà utilisé, puis comparez les publications des services. Corrigez uniquement le conflit de publication : gardez le port interne et le routage du gateway cohérents. Vous pouvez choisir un port hôte API libre ou supprimer sa publication si vous expliquez pourquoi elle n’est pas nécessaire au gateway.
4. Notez la preuve, l’hypothèse, la correction et les heures dans [`work/ops/JOURNAL.md`](../work/ops/JOURNAL.md). Lancez le check dédié ; lui seul clôture l’incident et arrête le chronomètre.
5. Faites un commit ciblé si des fichiers suivis ont changé. Documentez les changements `.env` sans les valeurs sensibles.

## Résultat attendu

Le gateway et l’API redémarrent sans conflit ; le catalogue reste accessible.

## Validation

```bash
./check incident-3
```

Windows PowerShell : `.\check.cmd incident-3`. Un résultat `[OK]` autorise le passage à la suite. En cas de KO, corrigez la cause indiquée avant de relancer.

## Indices progressifs

N’ouvrez un indice que si votre équipe est réellement bloquée. Discutez de chaque piste avant d’ouvrir la suivante.

<details>
<summary>Indice 1</summary>

Cherchez allocated, bind ou port dans l’erreur.

</details>

<details>
<summary>Indice 2</summary>

Listez les ports publiés et comparez la configuration résolue avec la stack en cours.

</details>

<details>
<summary>Indice 3</summary>

Deux containers peuvent écouter le même port interne. Le conflit apparaît où ? Le gateway utilise-t-il le port hôte de l’API ?

</details>

## À expliquer à votre équipe

Quelle différence entre HOST:CONTAINER et EXPOSE ? Est-il nécessaire de publier PostgreSQL pour que l’API y accède ?

---

[← Précédent](5_tache_5.md) · [Carte des missions](0_Intro.md) · [Suivant →](7_tache_7.md)
