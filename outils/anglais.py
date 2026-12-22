"""Fabrique en/index.html à partir de index.html (français) par remplacements contrôlés."""
import sys
from pathlib import Path
R = Path(sys.argv[1]); t = (R / "index.html").read_text()
B = "https://marlyx151-blip.github.io/dimensionnement-facile/"
WA_FR = "https://wa.me/22998021053?text=Bonjour%2C%20je%20suis%20installateur%20et%20je%20souhaite%20participer%20au%20pilote%20Dimensionnement%20facile."
WA_EN = "https://wa.me/22998021053?text=Hello%2C%20I%20am%20a%20solar%20installer%20and%20I%20would%20like%20to%20join%20the%20Dimensionnement%20facile%20pilot."
R1 = [  # (ancien, nouveau, nombre attendu)
 ('<html lang="fr">', '<html lang="en">', 1),
 ('<title>Dimensionnement facile — dimensionnement solaire photovoltaïque autonome en ligne</title>', '<title>Dimensionnement facile — online off-grid solar PV sizing for installers</title>', 1),
 ('<meta name="description" content="Outil en ligne pour les installateurs solaires, en phase pilote au Bénin : bilan des besoins, calcul des panneaux, batteries, régulateur et onduleur, vérification de compatibilité et rapport client. Les calculs s\'ouvriront après relecture des méthodes. Gratuit pendant la phase de lancement.">',
  '<meta name="description" content="Online off-grid solar sizing tool for installers, in pilot phase in Benin: load assessment, sizing of panels, batteries, charge controller and inverter, compatibility check and client report. Calculations will open once the methods have been reviewed. Free during the launch phase.">', 1),
 (f'<link rel="canonical" href="{B}">', f'<link rel="canonical" href="{B}en/">', 1),
 ('href="favicon.svg"', 'href="../favicon.svg"', 1),
 ('href="polices/', 'href="../polices/', 1),
 ('<meta property="og:locale" content="fr_FR">\n<meta property="og:locale:alternate" content="en_US">', '<meta property="og:locale" content="en_US">\n<meta property="og:locale:alternate" content="fr_FR">', 1),
 ('<meta property="og:title" content="Dimensionnement facile — le dimensionnement solaire vérifié">', '<meta property="og:title" content="Dimensionnement facile — solar sizing, checked">', 1),
 ('<meta property="og:description" content="Phase pilote ouverte au Bénin : créez votre compte et préparez vos projets. Les calculs s\'ouvriront après relecture des méthodes. Gratuit pendant la phase de lancement.">',
  '<meta property="og:description" content="Pilot open in Benin: create your account and prepare your projects. Calculations will open once the methods have been reviewed. Free during the launch phase.">', 1),
 (f'<meta property="og:url" content="{B}">', f'<meta property="og:url" content="{B}en/">', 1),
 ('url("polices/', 'url("../polices/', 1),
 (f'"url": "{B}",\n      "inLanguage": "fr"', f'"url": "{B}en/",\n      "inLanguage": "en"', 1),
 # FAQ (données structurées puis page)
 ("L'outil est-il gratuit ?", "Is the tool free?", 2),
 ("Oui, toutes les fonctions seront gratuites pendant la phase de lancement. Cette gratuité est une phase, annoncée comme telle. Vous pourrez soutenir le projet par une contribution volontaire, jamais obligatoire.",
  "Yes, all features are free during the launch phase. This free period is a phase, announced as such. You will be able to support the project with a voluntary contribution, never compulsory.", 2),
 ("Quelles installations pourra-t-on dimensionner ?", "Which systems will it size?", 2),
 ("D'abord les installations photovoltaïques autonomes (hors réseau) avec stockage. Les installations hybrides hors réseau, avec groupe électrogène ou éolien, viendront ensuite.",
  "First, stand-alone (off-grid) photovoltaic systems with storage. Off-grid hybrid systems, with a generator or wind turbine, will come later.", 2),
 ("L'outil fonctionne-t-il sans connexion ?", "Does it work offline?", 2),
 ("Non. L'outil est entièrement en ligne : vos projets sont enregistrés automatiquement et accessibles depuis votre téléphone comme depuis un ordinateur.",
  "No. The tool is fully online: your projects are saved automatically and available from your phone as well as from a computer.", 2),
 ("Dans quels pays l'outil sera-t-il disponible ?", "In which countries will it be available?", 2),
 ("Le lancement se fait au Bénin. L'outil s'ouvrira ensuite progressivement au reste de l'Afrique. L'application est disponible en français et en anglais.",
  "The launch is in Benin. The tool will then open step by step to the rest of Africa, starting with neighbouring countries. The application is available in French and English.", 2),
 ("Le rapport vaut-il certification ?", "Is the report a certification?", 2),
 ("Non. Le rapport présente les besoins, les hypothèses, les calculs et les résultats de vérification. Il aide à justifier vos choix, mais ne remplace ni une certification ni une attestation de conformité.",
  "No. The report sets out the loads, the assumptions, the calculations and the check results. It helps you justify your choices, but it is neither a certification nor a certificate of compliance.", 2),
 # En-tête
 ('<a class="marque" href="./" aria-label="Dimensionnement facile, accueil">', '<a class="marque" href="./" aria-label="Dimensionnement facile, home">', 1),
 ('<nav aria-label="Navigation principale"><a href="#fonctionnement">Comment ça marche</a><a href="#pilote">Installateurs pilotes</a><a href="guides/">Guides</a><a href="en/" hreflang="en" lang="en">English</a><a class="acces" href="https://dimensionnement-facile.onrender.com/compte/connexion/">Se connecter</a></nav>',
  '<nav aria-label="Main navigation"><a href="#how">How it works</a><a href="#pilot">Pilot installers</a><a href="#questions">Questions</a><a href="../" hreflang="fr" lang="fr">Français</a><a class="acces" href="https://dimensionnement-facile.onrender.com/compte/connexion/">Sign in</a></nav>', 1),
 ('<span class="pastille">Phase pilote ouverte au Bénin. Gratuit pendant la phase de lancement.</span>', '<span class="pastille">Pilot open in Benin. Free during the launch phase.</span>', 1),
 ('<h1>Le dimensionnement solaire, du besoin au rapport client.</h1>', '<h1>Solar sizing, from the client\'s needs to the client report.</h1>', 1),
 ('<p class="chapeau">Décrivez le besoin de votre client. L\'outil calculera ce que l\'installation doit fournir, vérifiera que le matériel choisi y répond et préparera un rapport à lui remettre. <strong style="color:#fff">Pendant le pilote, vous pouvez déjà créer votre compte et préparer vos projets ; les calculs s\'ouvriront dès que les méthodes auront été relues.</strong></p>',
  '<p class="chapeau">Describe your client\'s needs. The tool will work out what the system must deliver, check that the equipment you choose meets it, and prepare a report to hand over. <strong style="color:#fff">During the pilot, you can already create your account and prepare your projects; calculations will open as soon as the methods have been reviewed.</strong></p>', 1),
 ('<a class="bouton principal" href="https://dimensionnement-facile.onrender.com/compte/inscription/">Créer mon compte pilote</a>\n      <a class="bouton second" href="#fonctionnement">Voir comment ça marche</a>',
  '<a class="bouton principal" href="https://dimensionnement-facile.onrender.com/compte/inscription/">Create my pilot account</a>\n      <a class="bouton second" href="#how">See how it works</a>', 1),
 ('aria-label="Exemple de contrôle de compatibilité"', 'aria-label="Example of a compatibility check"', 1),
 ('<h2>Tension à vide maximale du champ</h2>', '<h2>Maximum open-circuit voltage of the array</h2>', 1),
 ('<p class="liaison">3 modules de 335&#8239;Wc en série → régulateur MPPT 150/35</p>', '<p class="liaison">3 × 335&#8239;Wp modules in series → MPPT charge controller 150/35</p>', 1),
 ('Compatible dans les limites évaluées</span>', 'Compatible within the limits checked</span>', 1),
 ('<span class="v">129,0&#8239;', '<span class="v">129.0&#8239;', 1),
 ('<span class="marge">marge 14&#8239;%</span>', '<span class="marge">14&#8239;% margin</span>', 1),
 ('aria-label="129,0 volts sur une limite de 150 volts"', 'aria-label="129.0 volts against a 150 volt limit"', 1),
 ('<span class="repere">limite 150&#8239;V</span>', '<span class="repere">limit 150&#8239;V</span>', 1),
 ('<figcaption class="exemple">Aperçu de présentation, valeurs fictives : ce n\'est pas un résultat de calcul. Les calculs s\'ouvriront après relecture des méthodes.</figcaption>',
  '<figcaption class="exemple">Illustration with fictitious values: this is not a calculation result. Calculations will open once the methods have been reviewed.</figcaption>', 1),
 # Fonctionnement
 ('<section id="fonctionnement">', '<section id="how">', 1),
 ("<h2>Le besoin d'abord, le matériel ensuite</h2>", "<h2>Needs first, equipment second</h2>", 1),
 ("<p class=\"intro\">Trop souvent, on part du kit disponible et on espère qu'il suffira. Ici, c'est l'inverse : le calcul part de ce que votre client consomme vraiment.</p>",
  "<p class=\"intro\">Too often, we start from the kit in stock and hope it will be enough. Here it is the other way round: the calculation starts from what your client really uses.</p>", 1),
 ("<li><h3>Décrire le besoin</h3><p>Appareils, puissances, heures d'utilisation, jours d'autonomie souhaités et site d'installation.</p></li>",
  "<li><h3>Describe the needs</h3><p>Appliances, power ratings, hours of use, desired days of autonomy and installation site.</p></li>", 1),
 ("<li><h3>Calculer l'installation</h3><p>Puissance des panneaux, capacité des batteries, régulateur et onduleur nécessaires, avec les formules et hypothèses visibles.</p></li>",
  "<li><h3>Size the system</h3><p>Panel power, battery capacity, charge controller and inverter required, with formulas and assumptions shown.</p></li>", 1),
 ("<li><h3>Choisir votre matériel</h3><p>Dans votre propre catalogue d'équipements, que vous complétez avec les fiches des produits que vous utilisez.</p></li>",
  "<li><h3>Choose your equipment</h3><p>From your own equipment catalogue, which you fill in with the datasheets of the products you use.</p></li>", 1),
 ("<li><h3>Vérifier et remettre le rapport</h3><p>La compatibilité est contrôlée, puis un rapport présente le besoin, les calculs, le matériel et les réserves.</p></li>",
  "<li><h3>Check and hand over the report</h3><p>Compatibility is checked, then a report sets out the needs, the calculations, the equipment and the limitations.</p></li>", 1),
 # Trois réponses
 ("<h2>Une vérification honnête, en trois réponses</h2>", "<h2>An honest check, with three possible answers</h2>", 1),
 ("<p class=\"intro\">Chaque contrôle de compatibilité donne l'une de ces trois réponses. Ce qui n'a pas pu être vérifié n'est jamais présenté comme réussi.</p>",
  "<p class=\"intro\">Every compatibility check gives one of these three answers. Anything that could not be checked is never shown as passed.</p>", 1),
 ("Compatible dans les limites évaluées</strong><p>Le matériel répond au besoin calculé, et la marge restante est affichée pour chaque contrôle.</p>",
  "Compatible within the limits checked</strong><p>The equipment meets the calculated need, and the remaining margin is shown for each check.</p>", 1),
 ("Incompatible</strong><p>Un écart a été trouvé. L'outil indique lequel, pour que vous puissiez corriger avant le chantier.</p>",
  "Not compatible</strong><p>A mismatch was found. The tool says which one, so you can fix it before going on site.</p>", 1),
 ("Non évaluable</strong><p>Une donnée manque, par exemple sur la fiche d'un équipement. L'outil le dit clairement au lieu de deviner.</p>",
  "Cannot be assessed</strong><p>A value is missing, for example on an equipment datasheet. The tool says so clearly instead of guessing.</p>", 1),
 ("<p class=\"note\">Le rapport aide à justifier vos choix devant votre client. Il ne remplace ni une certification, ni une attestation de conformité.</p>",
  "<p class=\"note\">The report helps you justify your choices to your client. It is neither a certification nor a certificate of compliance.</p>", 1),
 # Pour qui
 ("<h2>Pour qui ?</h2>", "<h2>Who is it for?</h2>", 1),
 ("<p class=\"intro\">Un seul moteur de calcul, avec un mode guidé pour apprendre et un mode expert pour tout maîtriser.</p>",
  "<p class=\"intro\">One calculation engine, with a guided mode to learn and an expert mode to control everything.</p>", 1),
 ("<span class=\"etiquette\">Priorité du lancement</span><h3>Installateurs</h3><p>Dimensionner vite, éviter les erreurs de matériel et remettre au client un rapport professionnel qui inspire confiance.</p>",
  "<span class=\"etiquette\">Launch priority</span><h3>Installers</h3><p>Size quickly, avoid equipment mistakes and give the client a professional report that builds trust.</p>", 1),
 ("<h3>Bureaux d'études et ingénieurs</h3><p>Maîtriser chaque hypothèse et justifier chaque résultat, avec les versions de calcul tracées.</p>",
  "<h3>Engineering firms and engineers</h3><p>Control every assumption and justify every result, with calculation versions tracked.</p>", 1),
 ("<h3>Étudiants et formateurs</h3><p>Comprendre la démarche étape par étape, avec les formules visibles et un parcours guidé.</p>",
  "<h3>Students and trainers</h3><p>Understand the approach step by step, with formulas shown and a guided path.</p>", 1),
 # Pilote
 ('<section class="alt" id="pilote">', '<section class="alt" id="pilot">', 1),
 ("<h2>Devenez installateur pilote</h2>", "<h2>Become a pilot installer</h2>", 1),
 ("<p style=\"color:#d9e2ee;margin:0\">Nous cherchons 20 à 30 installateurs au Bénin, à Cotonou comme dans le reste du pays, pour construire l'outil avec eux avant son ouverture au public.</p>",
  "<p style=\"color:#d9e2ee;margin:0\">We are looking for 20 to 30 installers in Benin, in Cotonou and across the country, to build the tool with them before it opens to the public. English-speaking installers from neighbouring countries are welcome to try it too.</p>", 1),
 ("<strong style=\"color:#fff\">Les inscriptions sont ouvertes.</strong> Créez votre compte dans l'application pilote. Vous recevrez un courriel de confirmation pour activer votre compte.",
  "<strong style=\"color:#fff\">Sign-up is open.</strong> Create your account in the pilot application. You will receive a confirmation email to activate it. If the application opens in French, choose English at the bottom of any page.", 1),
 (">Créer mon compte pilote</a><a class=\"bouton second\" href=\"https://dimensionnement-facile.onrender.com/compte/connexion/\">J'ai déjà un compte</a>",
  ">Create my pilot account</a><a class=\"bouton second\" href=\"https://dimensionnement-facile.onrender.com/compte/connexion/\">I already have an account</a>", 1),
 ("Une question avant de vous inscrire ? Écrivez-nous sur ", "A question before signing up? Write to us on ", 1),
 (" ou par courriel à ", " or by email at ", 1),
 ("<h3>Ce que vous recevez</h3>", "<h3>What you get</h3>", 1),
 ("<ul><li>Un accès en avant-première, gratuit</li><li>Un contact direct avec l'équipe</li><li>Des fonctions pensées pour vos vrais chantiers</li><li>Votre nom parmi les installateurs pionniers, si vous le souhaitez</li></ul>",
  "<ul><li>Early access, free of charge</li><li>A direct line to the team</li><li>Features designed for your real projects</li><li>Your name among the pioneer installers, if you wish</li></ul>", 1),
 ("<h3 style=\"margin-top:20px\">Ce que nous vous demandons</h3>", "<h3 style=\"margin-top:20px\">What we ask of you</h3>", 1),
 ("<ul><li>Un échange de 20 minutes sur votre façon de travailler</li><li>Tester l'outil sur quelques projets réels</li><li>Nous dire franchement ce qui ne va pas</li></ul>",
  "<ul><li>A 20-minute conversation about how you work</li><li>Testing the tool on a few real projects</li><li>Telling us frankly what does not work</li></ul>", 1),
 # Questions (page)
 ("<h2>Questions fréquentes</h2>", "<h2>Frequently asked questions</h2>", 1),
 ("<details><summary>Puis-je déjà calculer une installation ?</summary><p>Pas encore. L'application pilote est en ligne : vous pouvez créer votre compte et préparer vos projets. Les résultats de calcul s'afficheront seulement quand les méthodes auront été relues et approuvées. Nous préférons ne rien afficher plutôt qu'un résultat non vérifié. Nous n'annonçons pas de date tant qu'elle n'est pas sûre.</p></details>",
  "<details><summary>Can I already size a system?</summary><p>Not yet. The pilot application is online: you can create your account and prepare your projects. Calculation results will only be shown once the methods have been reviewed and approved. We would rather show nothing than an unchecked result. We will not announce a date until it is certain.</p></details>", 1),
 ("<details><summary>Est-ce lié à une marque de matériel ?</summary><p>Non. L'outil est indépendant des fabricants et des distributeurs. Aucune marque ne peut payer pour être mieux placée dans les résultats.</p></details>",
  "<details><summary>Is it tied to an equipment brand?</summary><p>No. The tool is independent of manufacturers and distributors. No brand can pay to be ranked higher in the results.</p></details>", 1),
 # Pied
 ("<p><strong style=\"color:#fff\">Dimensionnement facile</strong> — nom provisoire. Outil de dimensionnement solaire en préparation, lancement au Bénin, puis dans le reste de l'Afrique.</p>",
  "<p><strong style=\"color:#fff\">Dimensionnement facile</strong> (working name, French for “easy sizing”). Solar sizing tool in pilot phase, launching in Benin, then in the rest of Africa.</p>", 1),
 ("<p>Contact : <a ", "<p>Contact: <a ", 1),
 ('    <p>Guides pratiques : <a href="guides/bilan-des-besoins/" style="color:#F2A516">bilan des besoins</a> · <a href="guides/donnees-du-site/" style="color:#F2A516">données du site</a> · <a href="guides/fiche-technique/" style="color:#F2A516">lire une fiche technique</a> · <a href="glossaire/" style="color:#F2A516">glossaire</a> · <a href="en/" hreflang="en" lang="en" style="color:#F2A516">English version</a></p>',
  '    <p>Practical guides (in French): <a href="../guides/" hreflang="fr" style="color:#F2A516">guides</a> · <a href="../glossaire/" hreflang="fr" style="color:#F2A516">glossary</a> · <a href="../" hreflang="fr" lang="fr" style="color:#F2A516">Version française</a></p>', 1),
 ('<p>Application : <a href="https://dimensionnement-facile.onrender.com/" style="color:#F2A516">l\'outil des installateurs solaires au Bénin, en images</a></p>',
  '<p>Application: <a href="https://dimensionnement-facile.onrender.com/en/" style="color:#F2A516">the tool for solar installers in Benin, in pictures</a></p>', 1),
 ("<p>Ce site ne dépose aucun cookie.</p>", "<p>This site sets no cookies.</p>", 1),
 (WA_FR, WA_EN, 2),
]
for a, b, n in R1:
    c = t.count(a)
    assert c == n, f"{c} != {n} : {a[:80]}"
    t = t.replace(a, b)
(R / "en").mkdir(exist_ok=True)
(R / "en" / "index.html").write_text(t)
# Contrôle : mots français résiduels visibles
import re
texte = re.sub(r"<script.*?</script>|<style.*?</style>|<[^>]+>", " ", t, flags=re.S)
for mot in ["Bénin", "installateur", "projet", "outil", "calcul", "réponse", "Phase", "besoin", "gratuit"]:
    for m in re.finditer(mot, texte):
        print("reste ?", texte[max(0, m.start()-40):m.end()+40].replace("\n", " "))
print("en ok")
