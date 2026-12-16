CREATE TABLE IF NOT EXISTS games (
  id SERIAL PRIMARY KEY,
  title TEXT NOT NULL,
  genre TEXT NOT NULL,
  players TEXT NOT NULL,
  rating NUMERIC(2,1) NOT NULL,
  image TEXT NOT NULL
);

INSERT INTO games (id,title,genre,players,rating,image) VALUES
(1,'Grand Theft Auto V','Action / Monde ouvert','1-30',4.8,'https://media.vandal.net/m/15192/grand-theft-auto-v-2015413122229_1.jpg'),
(2,'League of Legends','MOBA','5v5',4.7,'https://static-cdn.jtvnw.net/ttv-boxart/League%20of%20Legends-285x380.jpg'),
(3,'Minecraft','Sandbox / Aventure','1-8',4.9,'https://minecraft.wiki/w/Special:Redirect/file/MC_vertical_key_art_2024.jpg'),
(4,'VALORANT','FPS tactique','5v5',4.7,'https://cmsassets.rgpub.io/sanity/images/dsfx7636/news_live/8f0df8efd5b986039cd37a4d5f3bf31b815d0c54-3840x2160.jpg'),
(5,'Rocket League','Sport / Arcade','1-8',4.6,'https://commons.wikimedia.org/wiki/Special:Redirect/file/Rocket_League_coverart.jpg'),
(6,'Elden Ring','Action RPG','1-3',4.9,'https://static-cdn.jtvnw.net/ttv-boxart/Elden%20Ring-285x380.jpg'),
(7,'EA SPORTS FC 26','Football','1-4',4.5,'https://s25.q4cdn.com/103200307/files/doc_multimedia/2025/7/1009957747/FC26_SE_Cover_16x9.jpg'),
(8,'Cyberpunk 2077','Action RPG','Solo',4.7,'https://static.cdprojektred.com/common/wysiwyg/CP77_1920x1080_EN_1583660625.jpg')
ON CONFLICT (id) DO UPDATE SET title=EXCLUDED.title, genre=EXCLUDED.genre, players=EXCLUDED.players, rating=EXCLUDED.rating, image=EXCLUDED.image;
