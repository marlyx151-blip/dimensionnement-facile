# Dimensionnement facile : ancien site vitrine

Depuis le 22 décembre 2026, tout est dans l'application : <https://dimensionnement-facile.onrender.com/>. Ce dépôt ne sert plus qu'à **rediriger** les anciennes adresses.

**À garder public, avec GitHub Pages actif** : des rapports PDF, des messages et des moteurs de recherche citent encore ces adresses, et la balise `google-site-verification` garde l'historique dans Search Console.

| Ancienne adresse | Nouvelle adresse |
|---|---|
| `/`, `/en/` | la page d'accueil de l'application, en français ou en anglais |
| `/guides/`, `/guides/bilan-des-besoins/`, `/guides/donnees-du-site/`, `/guides/fiche-technique/` | mêmes chemins dans l'application |
| `/glossaire/` | même chemin dans l'application |

- Toutes les pages, `404.html` et `sitemap.xml` sont fabriqués par `python3 outils/redirections.py .` Modifier le script, pas les pages. Si l'application change d'adresse (domaine à soi), changer `APP` dans ce script et relancer.
- `apercu.png` et `apercu-en.png` : images des aperçus WhatsApp et Facebook.
- Le texte des guides et du glossaire se modifie dans le dépôt `systeme-de-dimensionnement` : `application/templates/guides/` et `application/config/glossaire.py`.
