# Dimensionnement facile — site vitrine

Page d'attente et site vitrine (statique, sans cookies) de l'outil de dimensionnement solaire en phase pilote.
Nom provisoire. Publié par GitHub Pages depuis la branche `main`.

## Pages

| Adresse | Fichier | Comment le modifier |
|---|---|---|
| `/` | `index.html` | À la main. Garder la balise `google-site-verification` (Search Console). |
| `/en/` | `en/index.html` | Généré : `python3 outils/anglais.py .` après toute modification de `index.html`. Le script échoue si une phrase française a changé : mettre alors sa traduction à jour dans le script. |
| `/guides/`, `/guides/*/`, `/glossaire/` | `guides/…`, `glossaire/index.html` | Générés : `python3 outils/guides.py .` (le contenu est dans le script). |
| `/404.html`, `/sitemap.xml`, `/robots.txt` | — | À la main ; ajouter toute nouvelle page au plan du site. |

Les guides n'énoncent aucune formule de calcul tant que les méthodes ne sont pas approuvées par le relecteur technique (règle du projet).
Feuille de style commune des guides : `site.css` (jetons du design system v0.1).
