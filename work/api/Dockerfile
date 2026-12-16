FROM node:20-alpine

WORKDIR /api
COPY package.json ./

RUN npm install
COPY . .

EXPOSE 3000

CMD ["node", "server.js"]

# CHECKPOINT 1 - API+
# L'image de base est imposee pour que tous les groupes travaillent dans le meme environnement.
# A vous de construire la suite du Dockerfile.
#
# Votre image doit :
# - choisir un dossier de travail dans le container ;
# - installer les dependances declarees dans package.json ;
# - embarquer le code de l'API ;
# - documenter le port reellement ecoute par server.js ;
# - lancer l'application avec la commande prevue par le projet.
#
# Conseil : observez package.json et server.js avant d'ecrire quoi que ce soit.

# TODO_STUDENT