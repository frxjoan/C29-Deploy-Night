# 01. Containeriser l’API

**17h10 • 25 min · Équipe de 3 · PixelForge / Game Night**

## Contexte

Le développeur backend a livré le service catalogue. Son code fonctionne dans son environnement de développement, mais personne ne veut dépendre de sa machine pour ouvrir Game Night. Vous devez produire une image reproductible, capable d’embarquer le code et ses dépendances et d’exécuter le processus Node. La base et le cache seront raccordés au checkpoint suivant.

## Objectifs pédagogiques

Construire une image Node, comprendre les couches Docker, le processus principal et les ports internes.

## Fichiers concernés

[`work/api/Dockerfile`](../work/api/Dockerfile) (à compléter), [`work/api/package.json`](../work/api/package.json), [`work/api/server.js`](../work/api/server.js) (à lire).

## Votre mission

1. Identifiez le script de lancement, les dépendances et le port réellement écouté.
2. Complétez le [`Dockerfile`](../work/api/Dockerfile) en conservant `node:20-alpine`. Choisissez un répertoire de travail, installez les dépendances dans l’image et embarquez le code.
3. Documentez le port interne ; choisissez une commande de démarrage au premier plan.
4. Lancez le check. Si l’image seule ne peut pas se connecter à PostgreSQL, ne modifiez pas le backend : la base n’est pas encore raccordée.
5. Faites un commit ciblé après validation.

## Résultat attendu

- Image construite ; dépendances et `server.js` disponibles.
- Port 3000 documenté et commande de lancement cohérente.
- Aucun changement fonctionnel de l’API.

## Validation

```bash
./check api
```

Windows PowerShell : `.\check.cmd api`. Un résultat `[OK]` autorise le passage à la suite. En cas de KO, corrigez la cause indiquée avant de relancer.

## Indices progressifs

N’ouvrez un indice que si votre équipe est réellement bloquée. Discutez de chaque piste avant d’ouvrir la suivante.

<details>
<summary>Indice 1</summary>

Lisez [`package.json`](../work/api/package.json) : quelle commande est prévue par le développeur ?

</details>

<details>
<summary>Indice 2</summary>

Le répertoire de travail du container devient la référence des commandes suivantes. Copier le manifeste avant le code facilite le cache des couches.

</details>

<details>
<summary>Indice 3</summary>

Relisez les instructions `WORKDIR`, `COPY`, `RUN`, `EXPOSE` et `CMD` ; la commande de démarrage doit rester au premier plan.

</details>

## À expliquer à votre équipe

Pourquoi installer les dépendances lors du build ? Quelle différence entre image et container ?

---

[← Précédent](0_tache_0.md) · [Carte des missions](0_Intro.md) · [Suivant →](2_tache_2.md)
