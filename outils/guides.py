"""Génère les guides pratiques et le glossaire de la vitrine (français)."""
import json, sys
from pathlib import Path

RACINE = Path(sys.argv[1])
BASE = "https://marlyx151-blip.github.io/dimensionnement-facile/"
APP = "https://dimensionnement-facile.onrender.com"
DATE = "2026-12-10"
LOGO = '<svg viewBox="0 0 64 64" aria-hidden="true"><circle cx="32" cy="32" r="30" fill="#f2a516"/><g stroke="#0f2340" stroke-width="4" stroke-linecap="round"><path d="M32 8v6M32 50v6M8 32h6M50 32h6M15 15l4 4M45 45l4 4M49 15l-4 4M19 45l-4 4"/></g><circle cx="32" cy="32" r="13" fill="#0f2340"/><path d="M26 32.5l4.2 4.2L38.5 28" fill="none" stroke="#f2a516" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/></svg>'
WA = "https://wa.me/22998021053?text=Bonjour%2C%20je%20suis%20installateur%20et%20je%20souhaite%20participer%20au%20pilote%20Dimensionnement%20facile."

RESERVE = ('<p class="reserve">Ce guide explique quelles informations recueillir et comment les lire. '
           'Il ne donne volontairement aucune formule de calcul : dans Dimensionnement facile, une méthode de calcul '
           'n\'est ouverte qu\'après sa relecture par un ingénieur.</p>')

def appel():
    return f'''<div class="appel">
  <h2>Préparez vos projets dans Dimensionnement facile</h2>
  <p>Phase pilote ouverte au Bénin, gratuite pendant la phase de lancement. Vous pouvez déjà saisir les besoins, le site et votre catalogue ; les calculs s'ouvriront après la relecture des méthodes.</p>
  <a class="bouton" href="{APP}/compte/inscription/">Créer mon compte pilote</a>
</div>'''

def page(chemin, titre, titre_court, description, corps, fil, jsonld, prof):
    """prof = profondeur du dossier (1 pour guides/, 2 pour guides/x/)."""
    r = "../" * prof
    url = BASE + chemin
    html = f'''<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{titre} — Dimensionnement facile</title>
<meta name="description" content="{description}">
<link rel="canonical" href="{url}">
<meta name="theme-color" content="#0F2340">
<link rel="icon" href="{r}favicon.svg" type="image/svg+xml">
<link rel="preload" href="{r}polices/AtkinsonHyperlegibleNext-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{r}site.css">
<meta property="og:type" content="article">
<meta property="og:locale" content="fr_FR">
<meta property="og:site_name" content="Dimensionnement facile">
<meta property="og:title" content="{titre_court}">
<meta property="og:description" content="{description}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{BASE}apercu.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<script type="application/ld+json">
{json.dumps(jsonld, ensure_ascii=False, indent=1)}
</script>
</head>
<body>
<header class="haut">
  <div class="barre">
    <a class="marque" href="{r}" aria-label="Dimensionnement facile, accueil">{LOGO}Dimensionnement facile</a>
    <nav aria-label="Navigation principale"><a href="{r}guides/">Guides</a><a href="{r}glossaire/">Glossaire</a><a class="acces" href="{APP}/compte/connexion/">Se connecter</a></nav>
  </div>
</header>
<main class="contenu">
<p class="fil">{fil}</p>
<p class="raccourci">Phase pilote ouverte au Bénin : <a href="{APP}/compte/inscription/">Créer mon compte pilote</a> · <a href="{APP}/compte/connexion/">Se connecter</a></p>
{corps}
</main>
<footer>
  <div class="contenu">
    <p class="liens"><a href="{r}">Accueil</a><a href="{r}guides/">Guides pratiques</a><a href="{r}glossaire/">Glossaire</a><a href="{r}en/">English</a><a href="{APP}/compte/inscription/">Créer mon compte pilote</a><a href="{APP}/compte/connexion/">Se connecter</a></p>
    <p><strong style="color:#fff">Dimensionnement facile</strong> — nom provisoire. Outil de dimensionnement solaire en phase pilote au Bénin.</p>
    <p>Contact : <a href="{WA}">WhatsApp +229 98 02 10 53</a> · <a href="mailto:marlyx151@gmail.com">marlyx151@gmail.com</a></p>
    <p>Ce site ne dépose aucun cookie.</p>
  </div>
</footer>
</body>
</html>
'''
    dest = RACINE / chemin / "index.html"
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(html, encoding="utf-8")
    return url

def fil_ariane(*etapes):
    items = [{"@type": "ListItem", "position": i + 1, "name": n, "item": BASE + c} for i, (n, c) in enumerate(etapes)]
    return {"@type": "BreadcrumbList", "itemListElement": items}

def article(chemin, titre, description):
    return {"@type": "Article", "headline": titre, "description": description, "inLanguage": "fr",
            "datePublished": DATE, "dateModified": DATE, "mainEntityOfPage": BASE + chemin,
            "author": {"@type": "Organization", "name": "Dimensionnement facile", "url": BASE},
            "publisher": {"@type": "Organization", "name": "Dimensionnement facile", "url": BASE,
                          "logo": {"@type": "ImageObject", "url": BASE + "favicon.svg"}},
            "image": BASE + "apercu.png"}

def tableau(entetes, lignes):
    th = "".join(f"<th scope=\"col\">{e}</th>" for e in entetes)
    tr = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in l) + "</tr>" for l in lignes)
    return f'<div class="tableau"><table><thead><tr>{th}</tr></thead><tbody>{tr}</tbody></table></div>'

GUIDES = []

# ---------------------------------------------------------------- Guide 1
c = "guides/bilan-des-besoins/"
t = "Faire le bilan des besoins d'une installation solaire autonome"
d = "Méthode pas à pas pour recenser les appareils d'un client avant de dimensionner une installation solaire hors réseau : puissances, durées d'utilisation, démarrages, besoins critiques. Guide gratuit."
corps = f'''<article>
<h1>{t}</h1>
<p class="chapeau">Tout le dimensionnement repose sur le bilan des besoins. Un appareil oublié ou une durée sous-estimée, et l'installation sera trop petite, quelle que soit la qualité du matériel. Voici comment recueillir ces informations chez le client, sans rien oublier.</p>
<p class="date">Publié le 10 décembre 2026</p>
{RESERVE}
<h2>1. Préparer la visite</h2>
<ul>
<li>Demandez au client à quoi servira l'installation : maison, boutique, forage, centre de santé, école, atelier.</li>
<li>Prévoyez de faire le tour des lieux avec lui, pièce par pièce. Le bilan se fait sur place, pas au téléphone.</li>
<li>Prenez de quoi noter, et votre téléphone pour photographier les plaques signalétiques des appareils.</li>
</ul>
<h2>2. Pour chaque appareil, notez ces informations</h2>
{tableau(["Information", "Où la trouver", "Exemple"], [
 ["Nom de l'appareil", "Le nom que le client utilise", "Réfrigérateur de la boutique"],
 ["Quantité", "Comptez les appareils identiques", "4 lampes"],
 ["Puissance", "Plaque signalétique ou notice, en watts (W)", "60 W"],
 ["Nature du courant", "Alternatif (branché sur une prise murale) ou continu (appareil 12 V ou 24 V)", "Alternatif"],
 ["Durée d'utilisation par jour", "Les habitudes du client : de quelle heure à quelle heure", "De 18 h à 23 h, soit 5 h"],
 ["Remarques", "Démarrage fort, besoin critique, usage saisonnier", "Fonctionne par cycles"],
])}
<p>Si la plaque n'indique pas de puissance en watts mais une tension (V) et un courant (A), notez les deux valeurs telles qu'elles sont écrites, et photographiez la plaque.</p>
<p>Certains appareils ne consomment pas leur puissance en continu : un réfrigérateur ou un congélateur fonctionne par cycles. Notez la puissance de la plaque, la durée pendant laquelle l'appareil reste branché, et précisez qu'il fonctionne par cycles. La façon d'en tenir compte relève de la méthode de calcul, pas d'une estimation à l'œil.</p>
<h2>3. Repérez les appareils qui démarrent fort</h2>
<p>Les appareils à moteur ou à compresseur demandent, pendant un court instant au démarrage, une puissance bien plus élevée que leur puissance habituelle : réfrigérateur, congélateur, climatiseur, pompe de forage ou surpresseur, machine à laver, moulin, outils électriques.</p>
<p>Notez-les à part et relevez la puissance ou le courant de démarrage s'il figure sur la notice. Cette information compte pour le choix de l'onduleur.</p>
<h2>4. Distinguez les besoins critiques</h2>
<p>Un besoin est critique quand, sans lui, l'installation ne remplit pas sa fonction : la pompe d'un forage, le réfrigérateur de vaccins d'un centre de santé, l'éclairage d'une salle de soins. Posez la question au client : « Si un seul appareil devait toujours fonctionner, lequel ? »</p>
<h2>5. Ce qui fonctionne en même temps</h2>
<p>Demandez quels appareils fonctionnent ensemble aux heures les plus chargées, par exemple le soir. Notez-le : ce qui fonctionne en même temps compte aussi pour le choix de l'onduleur.</p>
<h2>6. Les oublis les plus fréquents</h2>
<ul>
<li><strong>Les appareils de nuit</strong> : éclairage extérieur, ventilateur, routeur internet, caméra de surveillance.</li>
<li><strong>Les veilles</strong> : télévision, décodeur, chargeurs branchés en permanence.</li>
<li><strong>Les usages saisonniers</strong> : ventilateurs plus utilisés en saison chaude.</li>
<li><strong>Les appareils occasionnels mais puissants</strong> : fer à repasser, bouilloire, sèche-cheveux, micro-ondes. Décidez avec le client s'ils seront alimentés par l'installation, et écrivez-le.</li>
<li><strong>Les projets du client</strong> : « l'an prochain, j'achète un congélateur ». Demandez-le avant, pas après.</li>
</ul>
<h2>7. Faites confirmer le bilan par le client</h2>
<p>Relisez la liste avec lui et faites-la confirmer par écrit, par exemple par un message. En cas de désaccord plus tard, c'est votre référence.</p>
<h2>Modèle de tableau à remplir</h2>
{tableau(["Appareil", "Quantité", "Puissance (W)", "Courant", "Heures par jour", "Démarrage fort", "Critique", "Remarques"], [
 ["Lampe LED", "4", "", "Alternatif", "", "Non", "Non", ""],
 ["Réfrigérateur", "1", "", "Alternatif", "", "Oui", "", "Fonctionne par cycles"],
 ["Ventilateur", "2", "", "Alternatif", "", "Non", "Non", "Surtout en saison chaude"],
 ["", "", "", "", "", "", "", ""],
])}
<h2>Dans Dimensionnement facile</h2>
<p>L'étape « Besoins » reprend exactement ces informations : appareil, quantité, puissance, nature du courant, durée d'utilisation par jour, besoin critique, et, dans les paramètres avancés, la puissance et la durée d'appel au démarrage, la simultanéité et la tension. Vous pouvez aussi importer votre liste depuis un fichier Excel : l'outil vous montre un aperçu et signale les valeurs douteuses avant d'enregistrer.</p>
<p>Guides liés : <a href="../donnees-du-site/">recueillir les données du site</a> · <a href="../fiche-technique/">lire une fiche technique</a> · <a href="../../glossaire/">glossaire</a></p>
{appel()}
</article>'''
fil = '<a href="../../">Accueil</a> › <a href="../">Guides</a> › Bilan des besoins'
GUIDES.append((c, t, d, page(c, t, "Bilan des besoins d'une installation solaire autonome", d, corps, fil,
      {"@context": "https://schema.org", "@graph": [article(c, t, d), fil_ariane(("Accueil", ""), ("Guides", "guides/"), ("Bilan des besoins", c))]}, 2)))

# ---------------------------------------------------------------- Guide 2
c = "guides/donnees-du-site/"
t = "Recueillir les données du site d'une installation solaire"
d = "Les données à relever sur le site avant de dimensionner une installation solaire autonome : ensoleillement mois par mois, températures extrêmes, ombrages, emplacement des panneaux et des batteries. Sources gratuites."
corps = f'''<article>
<h1>{t}</h1>
<p class="chapeau">Le même besoin ne demande pas la même installation à Cotonou et à Natitingou. Avant de dimensionner, il faut connaître le site : son ensoleillement, ses températures, et les contraintes de l'emplacement. Voici quoi relever, et où trouver gratuitement les données.</p>
<p class="date">Publié le 10 décembre 2026</p>
{RESERVE}
<h2>1. Situer le site</h2>
<p>Notez la ville, le quartier ou le village, et les coordonnées GPS. Sur un téléphone, une application de cartes donne les coordonnées d'un appui long sur votre position. Ces coordonnées servent à consulter les bases de données d'ensoleillement.</p>
<h2>2. L'ensoleillement, mois par mois</h2>
<p>La donnée utile est l'énergie solaire reçue chaque jour par mètre carré de panneau, en moyenne pour chaque mois, exprimée en kWh/m²/j. Elle dépend du lieu, mais aussi de l'inclinaison et de l'orientation des panneaux : notez toujours dans quel plan la valeur a été obtenue.</p>
<p>Pourquoi mois par mois ? Parce que l'ensoleillement change au fil de l'année, avec la saison des pluies et l'harmattan. Une moyenne annuelle peut cacher le mois le plus difficile.</p>
<p>Deux sources gratuites couvrent le Bénin et toute l'Afrique :</p>
<ul>
<li><a href="https://joint-research-centre.ec.europa.eu/pvgis-online-tool_en" rel="noopener">PVGIS</a>, l'outil en ligne du Centre commun de recherche de la Commission européenne ;</li>
<li><a href="https://power.larc.nasa.gov/" rel="noopener">NASA POWER</a>, les données de la NASA, avec une couverture mondiale.</li>
</ul>
<p>Notez la source, l'inclinaison et l'orientation utilisées. Ne recopiez jamais une valeur trouvée sans source sur un forum ou dans une publicité.</p>
<h2>3. Les températures extrêmes</h2>
<p>Relevez la température la plus froide et la plus chaude du lieu. La tension d'un panneau augmente quand il fait froid et baisse quand il fait chaud : ces deux valeurs servent à vérifier que le régulateur ou l'onduleur supporte la tension des panneaux en toute saison.</p>
<h2>4. L'emplacement des panneaux</h2>
<ul>
<li><strong>Orientation et inclinaison</strong> possibles : toit, dalle, sol, structure à construire.</li>
<li><strong>Ombrages</strong> : arbres, bâtiments voisins, château d'eau, poteaux. Regardez à différentes heures de la journée et photographiez. Une ombre sur une partie d'un panneau peut faire chuter fortement la production.</li>
<li><strong>Support</strong> : tôle, dalle en béton, sol ; état et solidité.</li>
<li><strong>Poussière et nettoyage</strong> : prévoyez un accès sûr pour nettoyer les panneaux, en particulier pendant l'harmattan.</li>
<li><strong>Sécurité</strong> : risque de vol, accès des enfants.</li>
</ul>
<h2>5. L'emplacement des batteries et de l'onduleur</h2>
<ul>
<li>Un local aéré, à l'abri du soleil direct, de la pluie et de la chaleur. La chaleur réduit la durée de vie des batteries.</li>
<li>Hors de portée des enfants.</li>
<li>Notez les distances : des panneaux aux batteries, et des batteries au tableau qui alimente les appareils. Elles serviront au choix des câbles.</li>
</ul>
<h2>6. Les contraintes du client</h2>
<p>Budget, délais, extension prévue, présence d'un groupe électrogène, coupures du réseau s'il existe à proximité : notez tout ce qui peut orienter la conception.</p>
<h2>Liste de contrôle avant de quitter le site</h2>
<ul>
<li>Coordonnées GPS relevées</li>
<li>Photos des emplacements des panneaux, des ombrages et du local technique</li>
<li>Orientation et inclinaison possibles notées</li>
<li>Distances notées</li>
<li>Contraintes du client notées</li>
<li>Bilan des besoins confirmé par le client</li>
</ul>
<h2>Dans Dimensionnement facile</h2>
<p>L'étape « Site et ressources » demande la localisation, les températures de calcul au froid et au chaud, et l'irradiation dans le plan des modules pour chacun des douze mois, ou une valeur unique. La source est obligatoire dès qu'une valeur est saisie. L'outil ne propose aucune valeur par défaut : chaque donnée vient de vous, et le rapport indique d'où elle vient.</p>
<p>Guides liés : <a href="../bilan-des-besoins/">faire le bilan des besoins</a> · <a href="../fiche-technique/">lire une fiche technique</a> · <a href="../../glossaire/">glossaire</a></p>
{appel()}
</article>'''
fil = '<a href="../../">Accueil</a> › <a href="../">Guides</a> › Données du site'
GUIDES.append((c, t, d, page(c, t, "Données du site d'une installation solaire", d, corps, fil,
      {"@context": "https://schema.org", "@graph": [article(c, t, d), fil_ariane(("Accueil", ""), ("Guides", "guides/"), ("Données du site", c))]}, 2)))

# ---------------------------------------------------------------- Guide 3
c = "guides/fiche-technique/"
t = "Lire la fiche technique d'un panneau, d'une batterie, d'un régulateur et d'un onduleur"
d = "Les valeurs à repérer sur les fiches techniques avant de choisir son matériel solaire : puissance crête, tension à vide, capacité et régime de décharge, tension d'entrée, puissance de pointe. Les pièges à éviter."
corps = f'''<article>
<h1>{t}</h1>
<p class="chapeau">La publicité met en avant un chiffre ; la fiche technique donne les conditions. Pour savoir si un panneau, une batterie, un régulateur et un onduleur vont ensemble, ce sont les valeurs de la fiche du fabricant qui comptent. Voici celles à repérer.</p>
<p class="date">Publié le 10 décembre 2026</p>
{RESERVE}
<h2>Panneau solaire</h2>
{tableau(["Valeur", "Symbole et unité", "À quoi elle sert"], [
 ["Puissance crête", "Wc", "Puissance du panneau dans les conditions d'essai normalisées (STC : 1 000 W/m², cellule à 25 °C). Sur un toit au soleil, le panneau est plus chaud et produit généralement moins."],
 ["Tension à vide", "Voc, en V", "Tension du panneau quand rien n'est branché. Elle augmente par temps froid : elle se compare à la tension maximale admise par le régulateur ou l'onduleur."],
 ["Courant de court-circuit", "Isc, en A", "Courant maximal que le panneau peut fournir."],
 ["Tension et courant au point de puissance maximale", "Vmp et Imp", "Les valeurs de fonctionnement normal du panneau."],
 ["Coefficients de température", "en %/°C", "Comment la puissance, la tension et le courant varient avec la température."],
 ["Température nominale de fonctionnement", "NOCT ou NMOT, en °C", "Température atteinte par le panneau dans des conditions réelles types."],
 ["Tension maximale du système", "en V", "Limite à ne pas dépasser quand on met plusieurs panneaux en série."],
])}
<h2>Batterie</h2>
{tableau(["Valeur", "Unité", "À quoi elle sert"], [
 ["Technologie", "—", "Plomb (AGM, gel, OPzS…) ou lithium (le plus souvent LiFePO4). Leurs règles d'utilisation et de charge diffèrent."],
 ["Tension nominale", "V", "12, 24 ou 48 V selon la batterie et le montage du parc."],
 ["Capacité nominale et régime de décharge", "Ah, avec C10, C20 ou C100", "La capacité dépend de la durée de la décharge : la même batterie annonce une capacité plus grande sur 100 heures que sur 10 heures. Comparez toujours deux batteries au même régime."],
 ["Profondeur de décharge et nombre de cycles", "%", "Le fabricant indique combien de cycles la batterie supporte pour une profondeur de décharge donnée."],
 ["Courants maximaux de charge et de décharge", "A", "Limites à respecter par le régulateur et par l'onduleur."],
 ["Plage de températures", "°C", "La chaleur réduit la durée de vie."],
 ["Système de gestion (lithium)", "BMS", "Protections intégrées et, souvent, communication avec l'onduleur ou le régulateur : vérifiez qu'ils sont compatibles."],
])}
<h2>Régulateur de charge</h2>
{tableau(["Valeur", "Unité", "À quoi elle sert"], [
 ["Type", "MPPT ou PWM", "Le MPPT fait travailler les panneaux à leur point de puissance maximale ; le PWM est plus simple."],
 ["Tension maximale d'entrée photovoltaïque", "V", "La tension à vide des panneaux montés en série, par le temps le plus froid, doit rester en dessous."],
 ["Courant de charge maximal", "A", "Courant maximal que le régulateur envoie aux batteries."],
 ["Tensions de batterie acceptées", "V", "12, 24 ou 48 V, parfois avec détection automatique."],
 ["Puissance photovoltaïque maximale", "W", "Souvent donnée pour chaque tension de batterie."],
 ["Plage de tension MPPT", "V", "Plage dans laquelle le régulateur MPPT fonctionne efficacement."],
])}
<h2>Onduleur</h2>
{tableau(["Valeur", "Unité", "À quoi elle sert"], [
 ["Tension d'entrée continue", "V", "Doit correspondre à la tension du parc de batteries."],
 ["Puissance nominale (permanente)", "W ou VA", "Ce que l'onduleur fournit en continu. Les VA et les W ne sont pas la même grandeur : lisez bien l'unité."],
 ["Puissance de pointe et sa durée", "W, pendant quelques secondes", "Ce que l'onduleur supporte au démarrage des moteurs et compresseurs."],
 ["Forme d'onde", "sinus pur ou modifié", "Certains appareils (moteurs, électronique sensible) fonctionnent mal avec un sinus modifié."],
 ["Tension et fréquence de sortie", "V, Hz", "Celles des appareils du client : 50 Hz au Bénin."],
 ["Rendement et consommation à vide", "%, W", "La consommation à vide compte quand l'onduleur reste allumé toute la journée."],
])}
<p>Un <strong>onduleur-chargeur</strong> ou onduleur « hybride » contient aussi un régulateur, et parfois un chargeur depuis un groupe électrogène : lisez les deux parties de la fiche.</p>
<h2>Les pièges à éviter</h2>
<ul>
<li>Une puissance de pointe présentée comme la puissance de l'onduleur.</li>
<li>Une capacité de batterie donnée sans régime de décharge.</li>
<li>Des VA confondus avec des W.</li>
<li>La fiche d'un autre modèle de la même gamme : vérifiez la référence exacte.</li>
<li>Une valeur absente : demandez-la par écrit au fournisseur plutôt que de la supposer.</li>
</ul>
<h2>Dans Dimensionnement facile</h2>
<p>Le catalogue garde une fiche par équipement, remplie avec les valeurs de la fiche technique du fabricant. Une valeur manquante n'est jamais inventée : le contrôle qui en a besoin répond « non évaluable », et vous savez exactement quelle information demander. L'outil reste neutre : aucune marque n'est mise en avant.</p>
<p>Guides liés : <a href="../bilan-des-besoins/">faire le bilan des besoins</a> · <a href="../donnees-du-site/">recueillir les données du site</a> · <a href="../../glossaire/">glossaire</a></p>
{appel()}
</article>'''
fil = '<a href="../../">Accueil</a> › <a href="../">Guides</a> › Lire une fiche technique'
GUIDES.append((c, t, d, page(c, t, "Lire la fiche technique du matériel solaire", d, corps, fil,
      {"@context": "https://schema.org", "@graph": [article(c, t, d), fil_ariane(("Accueil", ""), ("Guides", "guides/"), ("Fiche technique", c))]}, 2)))

# ---------------------------------------------------------------- Index des guides
c = "guides/"
t = "Guides pratiques du dimensionnement solaire"
d = "Guides gratuits pour les installateurs solaires : bilan des besoins, données du site, lecture des fiches techniques. Méthode de collecte, sans formule non vérifiée."
items = "".join(f'<li><a href="{g[0][len("guides/"):]}">{g[1]}</a><p>{g[2]}</p></li>' for g in GUIDES)
corps = f'''<h1>{t}</h1>
<p class="chapeau">Des guides courts pour préparer un dimensionnement solaire autonome dans de bonnes conditions : quoi demander au client, quoi relever sur le site, quoi lire sur les fiches techniques.</p>
<ul class="liste-guides">{items}<li><a href="../glossaire/">Glossaire du dimensionnement solaire</a><p>Les mots du métier expliqués simplement : puissance crête, tension à vide, profondeur de décharge, MPPT…</p></li></ul>
{RESERVE.replace("Ce guide explique", "Ces guides expliquent")}
{appel()}'''
fil = '<a href="../">Accueil</a> › Guides'
page(c, t, t, d, corps, fil, {"@context": "https://schema.org", "@graph": [
    {"@type": "CollectionPage", "name": t, "description": d, "inLanguage": "fr", "url": BASE + c},
    fil_ariane(("Accueil", ""), ("Guides", c))]}, 1)

# ---------------------------------------------------------------- Glossaire
TERMES = [
 ("Autonome (installation)", "Installation solaire qui n'est pas raccordée au réseau électrique : toute l'énergie vient des panneaux et des batteries. On dit aussi « hors réseau »."),
 ("Besoin critique", "Appareil sans lequel l'installation ne remplit pas sa fonction : pompe d'un forage, réfrigérateur de vaccins."),
 ("Bilan des besoins", "Liste des appareils à alimenter, avec leur puissance, leur quantité et leur durée d'utilisation. C'est le point de départ du dimensionnement."),
 ("Capacité (batterie)", "Quantité de charge qu'une batterie peut fournir, en ampères-heures (Ah). Elle s'indique toujours avec son régime de décharge."),
 ("CC / CA", "Courant continu (batteries, panneaux, appareils 12 ou 24 V) et courant alternatif (prises murales)."),
 ("Charge", "Appareil électrique à alimenter : lampe, réfrigérateur, pompe, ventilateur."),
 ("Coefficient de température", "Variation, en % par degré, de la puissance, de la tension ou du courant d'un panneau quand sa température change."),
 ("Compatible dans les limites évaluées", "Réponse d'un contrôle de compatibilité dont les vérifications réalisées sont satisfaites."),
 ("Courant de court-circuit (Isc)", "Courant maximal que peut fournir un panneau solaire."),
 ("Dimensionnement", "Démarche qui détermine, à partir des besoins et du site, les caractéristiques que doit avoir une installation : puissance des panneaux, capacité des batteries, régulateur, onduleur."),
 ("Fiche technique", "Document du fabricant qui donne les caractéristiques d'un équipement et leurs conditions de mesure."),
 ("Incompatible", "Réponse d'un contrôle de compatibilité quand une vérification échoue : l'outil dit laquelle et pourquoi."),
 ("Irradiation dans le plan des modules", "Énergie solaire reçue chaque jour par mètre carré de panneau, selon son inclinaison et son orientation, en kWh/m²/j."),
 ("Jours d'autonomie", "Nombre de jours pendant lesquels les batteries doivent alimenter les appareils sans soleil."),
 ("MPPT", "Régulateur qui fait travailler les panneaux à leur point de puissance maximale."),
 ("NOCT / NMOT", "Température atteinte par un panneau dans des conditions de fonctionnement types, indiquée sur sa fiche technique."),
 ("Non évaluable", "Réponse d'un contrôle qui ne peut pas conclure faute de donnée ou de méthode. Elle n'est jamais présentée comme une réussite."),
 ("Onduleur", "Appareil qui transforme le courant continu des batteries en courant alternatif pour les appareils."),
 ("Parc de batteries", "Ensemble des batteries d'une installation, montées en série ou en parallèle."),
 ("Plaque signalétique", "Étiquette d'un appareil qui indique sa tension, sa puissance ou son courant."),
 ("Profondeur de décharge", "Part de la capacité d'une batterie que l'on s'autorise à utiliser, en %."),
 ("Puissance crête (Wc)", "Puissance d'un panneau dans les conditions d'essai normalisées (STC)."),
 ("Puissance d'appel", "Pic de puissance demandé au démarrage par un appareil à moteur ou à compresseur."),
 ("Puissance de pointe (onduleur)", "Puissance qu'un onduleur peut fournir pendant quelques secondes, par exemple au démarrage d'un moteur."),
 ("PWM", "Type de régulateur de charge plus simple que le MPPT, qui relie les panneaux aux batteries par découpage."),
 ("Régime de décharge", "Durée de décharge à laquelle la capacité d'une batterie est mesurée : C10 pour 10 heures, C20 pour 20 heures, C100 pour 100 heures."),
 ("Régulateur de charge", "Appareil qui contrôle la charge des batteries par les panneaux et les protège."),
 ("Simultanéité", "Part des appareils qui fonctionnent en même temps."),
 ("STC", "Conditions d'essai normalisées des panneaux : 1 000 W/m² d'éclairement, cellule à 25 °C."),
 ("Tension à vide (Voc)", "Tension d'un panneau quand rien n'est branché. Elle augmente par temps froid."),
 ("Vmp / Imp", "Tension et courant d'un panneau à son point de puissance maximale."),
]
c = "glossaire/"
t = "Glossaire du dimensionnement solaire"
d = "Les mots du dimensionnement solaire photovoltaïque expliqués simplement : puissance crête, tension à vide, capacité, régime de décharge, profondeur de décharge, MPPT, onduleur, non évaluable."
dl = "".join(f'<dt id="{n.split(" (")[0].lower().replace(" ", "-").replace("/", "").replace("--", "-").replace("’", "").replace("\'", "")}">{n}</dt><dd>{v}</dd>' for n, v in TERMES)
corps = f'''<h1>{t}</h1>
<p class="chapeau">Les mots du métier, expliqués simplement, tels qu'ils sont utilisés dans Dimensionnement facile.</p>
<dl class="glossaire">{dl}</dl>
<p style="margin-top:28px">Voir aussi les <a href="../guides/">guides pratiques</a>.</p>
{appel()}'''
fil = '<a href="../">Accueil</a> › Glossaire'
page(c, t, t, d, corps, fil, {"@context": "https://schema.org", "@graph": [
    {"@type": "DefinedTermSet", "name": t, "description": d, "inLanguage": "fr", "url": BASE + c,
     "hasDefinedTerm": [{"@type": "DefinedTerm", "name": n, "description": v} for n, v in TERMES]},
    fil_ariane(("Accueil", ""), ("Glossaire", c))]}, 1)
print("ok", len(GUIDES), "guides,", len(TERMES), "termes")
