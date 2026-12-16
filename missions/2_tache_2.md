# 02. Containeriser le frontend

**17h35 • 20 min · Équipe de 3 · PixelForge / Game Night**

## Contexte

L’équipe design vient de livrer l’Ops Console : cartes de jeux, indicateurs, bandeau d’incidents. Elle doit rester fidèle au visuel d’origine. Contrairement à l’API, cette interface utilise uniquement HTML, CSS, JavaScript et des images. Votre mission est de les servir avec Nginx sans ajouter de chaîne de compilation inutile.

## Objectifs pédagogiques

Comprendre le rôle d’un serveur statique, le chemin des ressources, la configuration Nginx et la différence avec une API Node.

## Fichiers concernés

[`work/frontend/Dockerfile`](../work/frontend/Dockerfile) (à compléter), [`work/frontend/nginx.conf`](../work/frontend/nginx.conf), [`index.html`](../work/frontend/index.html), [`styles.css`](../work/frontend/styles.css), [`app.js`](../work/frontend/app.js), [`assets/`](../work/frontend/assets/).

## Votre mission

1. Identifiez les fichiers nécessaires au navigateur et le dossier servi par Nginx.
2. Complétez le [`Dockerfile`](../work/frontend/Dockerfile) en conservant `nginx:1.27-alpine`. Copiez les ressources dans le répertoire web.
3. Copiez explicitement le [`nginx.conf`](../work/frontend/nginx.conf) fourni vers `/etc/nginx/conf.d/default.conf` : ne dépendez pas d’un fichier issu d’une ancienne image.
4. Documentez le port interne et laissez Nginx démarrer au premier plan.
5. Validez puis commitez le [`Dockerfile`](../work/frontend/Dockerfile).

## Résultat attendu

- HTML, CSS, JS et images servis.
- Configuration Nginx fournie présente et valide.
- Port 80 documenté, design inchangé.

## Validation

```bash
./check frontend
```

Windows PowerShell : `.\check.cmd frontend`. Un résultat `[OK]` autorise le passage à la suite. En cas de KO, corrigez la cause indiquée avant de relancer.

## Indices progressifs

N’ouvrez un indice que si votre équipe est réellement bloquée. Discutez de chaque piste avant d’ouvrir la suivante.

<details>
<summary>Indice 1</summary>

Le frontend est statique : aucune étape npm n’est nécessaire.

</details>

<details>
<summary>Indice 2</summary>

Inspectez l’image officielle ou le fichier [`nginx.conf`](../work/frontend/nginx.conf) fourni pour connaître le répertoire racine.

</details>

<details>
<summary>Indice 3</summary>

Vérifiez que la configuration fournie se trouve précisément dans `/etc/nginx/conf.d/default.conf` et que les chemins des assets correspondent au HTML.

</details>

## À expliquer à votre équipe

Pourquoi cette image n’a-t-elle pas besoin de Node ? Pourquoi le frontend seul ne suffit-il pas pour afficher les données live ?

---

[← Précédent](1_tache_1.md) · [Carte des missions](0_Intro.md) · [Suivant →](3_tache_3.md)
