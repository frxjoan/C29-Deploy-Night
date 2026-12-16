FROM nginx:1.27-alpine

WORKDIR /usr/share/nginx/html/

COPY index.html app.js styles.css ./
COPY assets/ ./assets/
COPY nginx.conf /etc/nginx/conf.d/default.conf

EXPOSE 80

# CHECKPOINT 2 - FRONTEND
# L'image de base est imposee pour que tous les groupes travaillent dans le meme environnement.
# A vous de servir l'interface statique avec Nginx.
#
# Votre image doit :
# - copier index.html, app.js, styles.css et assets/ dans l'emplacement servi par Nginx ;
# - copier la configuration FOURNIE frontend/nginx.conf vers /etc/nginx/conf.d/default.conf ;
# - documenter le port sur lequel Nginx ecoute dans le container.
#
# Important : ne dependez pas du default.conf eventuellement present dans l'image de base.
# Le projet fournit sa propre configuration pour que le resultat soit identique sur toutes les machines.
#
# Si vous ne connaissez pas le repertoire web par defaut de l'image Nginx officielle,
# cherchez-le dans la documentation ou inspectez l'image. Ne devinez pas.

# TODO_STUDENT
