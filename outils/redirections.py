"""Fabrique les pages de redirection de l'ancien site vitrine vers l'application.

    python3 outils/redirections.py .

GitHub Pages ne sait pas répondre « 301 » : chaque page renvoie aussitôt (meta refresh à 0 seconde, que Google
traite comme une redirection permanente) et déclare la nouvelle adresse comme canonique. La balise
google-site-verification reste sur chaque page : elle garde la propriété et l'historique dans Search Console.
Les balises de partage restent aussi, pour les aperçus WhatsApp et Facebook des messages déjà envoyés.
"""
import html
import sys
from pathlib import Path

RACINE = Path(sys.argv[1])
ICI = "https://marlyx151-blip.github.io/dimensionnement-facile/"
APP = "https://dimensionnement-facile.onrender.com/"
VERIFICATION = "tWq9VlHgLbetvHw3ChYmv-j1P-AgizOc5v8ppE6kJDE"
DATE = "2026-12-22"
MARQUE = "Dimensionnement facile"

# Ancien chemin (et nouveau : ce sont les mêmes) → langue, titre, description
PAGES = {
    "": ("fr", "Dimensionnement solaire en ligne au Bénin",
         "Outil en ligne pour les installateurs solaires au Bénin : relevez les appareils, le site et le matériel, "
         "puis sortez un dossier PDF clair. Pilote gratuit."),
    "en/": ("en", "Solar sizing online in Benin",
            "Online tool for solar installers in Benin: record the appliances, the site and the equipment, then get a "
            "clear PDF file. Free pilot."),
    "guides/": ("fr", "Guides pratiques du dimensionnement solaire",
                "Guides gratuits pour les installateurs solaires : bilan des besoins, données du site, lecture des fiches "
                "techniques."),
    "guides/bilan-des-besoins/": ("fr", "Bilan des besoins d’une installation solaire autonome",
                                  "Recensez les appareils d’un client avant de dimensionner une installation solaire hors "
                                  "réseau."),
    "guides/donnees-du-site/": ("fr", "Données du site d’une installation solaire : quoi relever",
                                "Ensoleillement par mois, températures extrêmes, ombrages, place des panneaux et des "
                                "batteries."),
    "guides/fiche-technique/": ("fr", "Lire la fiche technique d’un panneau, d’une batterie, d’un onduleur",
                                "Les valeurs à repérer avant de choisir le matériel solaire, et les pièges à éviter."),
    "glossaire/": ("fr", "Glossaire du dimensionnement solaire",
                   "Les mots du solaire photovoltaïque expliqués simplement."),
}
TEXTES = {
    "fr": ("Cette page a changé d’adresse", "Vous allez être conduit à la nouvelle page. Si rien ne se passe, ouvrez-la ici :"),
    "en": ("This page has moved", "You are being taken to the new page. If nothing happens, open it here:"),
}
STYLE = ("body{font-family:system-ui,sans-serif;line-height:1.5;background:#0B5FBF;color:#fff;margin:0;min-height:100vh;"
         "display:grid;place-items:center;padding:20px;box-sizing:border-box}main{max-width:34rem}"
         "a{color:#fff;font-weight:700;overflow-wrap:anywhere;text-decoration-color:#FFCC1F;text-decoration-thickness:3px;"
         "text-underline-offset:5px}")


def page(chemin, langue, titre, description):
    vers = APP + chemin
    image = ICI + ("apercu.png" if langue == "fr" else "apercu-en.png")
    entete, phrase = TEXTES[langue]
    titre, description = html.escape(titre), html.escape(description)
    return f"""<!DOCTYPE html>
<html lang="{langue}">
<head>
<meta charset="utf-8">
<meta http-equiv="refresh" content="0; url={vers}">
<link rel="canonical" href="{vers}">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{titre} | {MARQUE}</title>
<meta name="description" content="{description}">
<meta name="google-site-verification" content="{VERIFICATION}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="{MARQUE}">
<meta property="og:locale" content="{"fr_FR" if langue == "fr" else "en_US"}">
<meta property="og:title" content="{titre}">
<meta property="og:description" content="{description}">
<meta property="og:url" content="{vers}">
<meta property="og:image" content="{image}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="{ICI}favicon.svg" type="image/svg+xml">
<style>{STYLE}</style>
</head>
<body>
<main>
<h1>{entete}</h1>
<p>{phrase}</p>
<p><a href="{vers}">{vers}</a></p>
</main>
</body>
</html>
"""


for chemin, (langue, titre, description) in PAGES.items():
    fichier = RACINE / chemin / "index.html"
    fichier.parent.mkdir(parents=True, exist_ok=True)
    fichier.write_text(page(chemin, langue, titre, description), encoding="utf-8")

(RACINE / "404.html").write_text(f"""<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Page introuvable | {MARQUE}</title>
<meta name="robots" content="noindex">
<style>{STYLE}</style>
</head>
<body>
<main>
<h1>Page introuvable</h1>
<p>{MARQUE} est maintenant à cette adresse :</p>
<p><a href="{APP}">{APP}</a></p>
<p><a href="{APP}guides/">Guides pratiques</a> · <a href="{APP}glossaire/">Glossaire</a> · <a href="{APP}en/" hreflang="en" lang="en">English</a></p>
</main>
</body>
</html>
""", encoding="utf-8")

# Anciennes adresses, gardées un temps dans le plan du site : Google les relit et découvre les redirections.
(RACINE / "sitemap.xml").write_text(
    '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    + "".join(f"  <url><loc>{ICI}{chemin}</loc><lastmod>{DATE}</lastmod></url>\n" for chemin in PAGES)
    + "</urlset>\n", encoding="utf-8")
print(len(PAGES), "redirections")
