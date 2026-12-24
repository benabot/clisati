# Clisati — Cahier des charges du site officiel

P6.5.1 · Validé par le mainteneur · 17 décembre 2026.
P6.5.2 · Maquettes définitives Penpot approuvées · 17 décembre 2026.
Architecture actualisée le 18 décembre 2026.
[Ordre validé le 24 décembre](DECISIONS.md#ordre-publication) — P6.5.1 à P6.5.5h
qualifiées. Les hypothèses techniques et les exemples RC2 ci-dessous décrivent
le cadrage initial. Voir le dépôt web pour le build et les réserves en vigueur.

## Objectif et décisions acquises

Clisati est un logiciel libre d’entraînement au terminal. La vitrine s’adresse
aux personnes qui découvrent la ligne de commande et à celles qui veulent
consolider leurs automatismes. Elle doit rendre l’exercice compréhensible dès
l’arrivée, montrer une séance réelle, expliquer la méthode pédagogique, puis
conduire au bon téléchargement, au Wiki et aux canaux de contribution.

Le mainteneur a retenu **une page d’accueil par langue avec des ancres partageables**
et **la réutilisation des dix médias existants**, avec légendes et descriptions
éditoriales en anglais et en français. Aucune capture supplémentaire n’est
requise. La [décision du 18 décembre](DECISIONS.md#decision-p65-site-depot-independant)
fixe Nuxt 4, TypeScript, CSS natif et la génération statique dans le dépôt
indépendant `benabot/clisati-website`, hébergé sur Netlify.
L’URL cible est `https://clisati.beabot.fr/`.
Le retour d’expérience technique sur beabot.fr relève de [P7](../TODO.md#p7-fiche-projet-clisati).

La pratique reste dans la CLI. Le site présente le produit et redirige vers
les ressources de référence. Son périmètre exclut le terminal dans le
navigateur, les comptes, le backend, le CMS, les formulaires marketing,
le profilage publicitaire, la télémétrie applicative et les frameworks CSS.
GoatCounter est envisagé pour le site seul, sous réserve de validation. Le
[benchmark](P65_LANDING_PAGE_BENCHMARK.md) reste le document de recherche.

## Parcours et contenu

L’ouverture présente une personne qui apprend à afficher le répertoire
courant. La capture montre la réponse `pwd`, sa correction et l’explication
fournie par Clisati. Le texte en donne le sens dès le premier écran, y compris
sur un petit écran où les caractères de la capture se lisent difficilement.

| Section ou ancre | Objectif et contenu | Médias et interactions |
| --- | --- | --- |
| En-tête | Revenir à l’accueil par le logo, accéder à Installation, Documentation et GitHub, choisir la langue et le thème. | Documentation ouvre le Wiki de la langue active. Lien d’évitement et liens HTML, avec un ordre visuel cohérent avec le clavier. |
| Accueil | Présenter **Make your terminal second nature.** et expliquer en une phrase que Clisati fait pratiquer les commandes et raccourcis dans son propre terminal. | Exercice `pwd` en capture fixe. Actions Installer Clisati et Voir les démonstrations. Lien vers l’image à sa taille native. |
| `#demo` | Montrer la première séance, la capture réelle d’un raccourci et l’examen de la progression. | Trois affiches fixes associées aux GIF. Lien ou commande de lecture explicite, durée et taille annoncées, légende et déroulé textuel dans la langue active. |
| `#method` | Présenter **Learn the terminal by doing.** puis la séquence pratiquer, comprendre, réviser. Expliquer les QCM, la correction et les modes Learn et Review avec leurs règles réelles. | Exemple de correction et capture du QCM accessible à la demande. Traduction du passage montré. |
| `#curriculum` | Donner l’étendue du programme, des exemples, les trois niveaux et le lien vers le détail des 13 chapitres. | Trois groupes éditoriaux. La liste des chapitres et l’écran des préférences peuvent s’ouvrir à la demande. |
| `#compatibility` | Identifier les distributions et architectures proposées. Comprendre les prérequis du terminal et le recours au mode texte si nécessaire. | Tableau système et architecture ou groupes sémantiques adaptés aux écrans étroits. Renvoyer vers la matrice détaillée. |
| `#privacy` | Expliquer l’entraînement hors ligne après installation, la progression locale et l’absence de compte et de télémétrie dans le logiciel. | Texte court. La politique de confidentialité présente le stockage du thème du site. |
| `#installation` | Choisir le canal, vérifier le téléchargement et lancer une première séance. | Canaux visibles et accessibles par ancre. Commandes sélectionnables et libellées par plateforme. Liens vers les fichiers, les SHA-256 et la release exacte. |
| `#faq` | Répondre aux questions sur le réseau, le compte, Go, les outils enseignés, le terminal compatible et l’emplacement de la progression. | Éléments natifs `details` et `summary`. Renvoyer vers le Wiki pour les procédures. |
| `#documentation` et `#community` | Accéder au Wiki EN ou FR, à l’historique des versions, à la feuille de route et aux instructions de contribution. | Liens vers le dépôt, les Issues et le signalement de sécurité. Publier le lien Discussions après vérification de son ouverture publique. |
| `#about` | Expliquer l’origine du nom et identifier le projet open source de Benoît Abot. | Texte bref en EN et FR. Lier le nom de l’auteur à `https://beabot.fr/`. |
| Pied de page | Retrouver la version, la licence MIT, l’auteur, la politique de confidentialité et l’installation. | Liens HTML vers les ressources et la politique de la langue active. |

Privilégier une rédaction idiomatique pour chaque langue. Conserver les
slogans anglais de la marque, avec `lang="en"` dans la page française. Les
deux éditions couvrent les mêmes décisions d’installation, limites et gestes.
Les libellés, textes alternatifs, états de contrôle et métadonnées suivent la
langue de la page. Les médias signalent que l’interface filmée est en anglais.

<a id="confidentialite-du-site"></a>

### Politique de confidentialité éditoriale

Prévoir deux pages statiques secondaires, `/privacy/` et
`/fr/confidentialite/`, via un gabarit commun réutilisant l’en-tête,
le pied de page, les préférences et la typographie du site.
Distinguer la progression et les préférences locales du logiciel, les accès
réseau d’installation, l’hébergement Netlify, les liens externes, le stockage
facultatif du thème et les éventuels traitements GoatCounter.
Exclure publicité et profilage. GoatCounter reste désactivé jusqu’à validation
des traitements et des exigences CNIL et RGPD. Vérifier l’identité de
l’éditeur, le contact, les sous-traitants, les durées de conservation,
les éventuels transferts et les droits des visiteurs avant publication.

### Vérité produit et installation

Le comptage des YAML embarqués au SHA documentaire donne 446 exercices
bilingues répartis sur 13 chapitres et trois niveaux. Le corpus est identique
à celui du tag RC2 dans `data/chapters/`.

| Famille affichée en anglais | Libellé français | Chapitres | Exercices |
| --- | --- | ---: | ---: |
| Unix & Shell Fundamentals | Fondamentaux Unix et shell | 9 | 325 |
| Keyboard Shortcuts | Raccourcis clavier | 1 | 31 |
| Modern CLI & macOS | Outils CLI modernes et macOS | 3 | 90 |

Classer **Git Essentials / Git essentiel** dans Unix et shell
(`10-workflows-dotfiles`, 30 exercices). Les outils tiers des leçons simulées
ne sont pas requis pour les suivre. Pour les raccourcis Bash et Zsh, préciser
que la capture dépend des touches transmises par le terminal compatible.
Présenter Learn comme l’entraînement sur les exercices non maîtrisés et
Review comme la révision des exercices admissibles dans un ordre mélangé.
[Programme par chapitre](CURRICULUM.md#bilan-par-chapitre) ·
[Spécification produit](SPEC.md) · [README EN](../README.md) · [README FR](../README.fr.md)

À la rédaction, la version publique est `v1.0.0-rc.2`. Pour une vitrine RC2,
afficher la mention **candidate** et proposer les canaux publics ci-dessous.
Vérifier leurs liens et prérequis sur la release présentée au déploiement.

| Canal | Présentation RC2 |
| --- | --- |
| Homebrew | Tap candidat sur macOS ou Linux, commande `brew install --cask benabot/clisati-rc/clisati-rc`. |
| Archives | Quatre archives macOS et Linux, ARM64 et AMD64. Indiquer comment lire le manifeste SHA-256 avant extraction. |
| Paquets Debian | Fichiers `.deb` ARM64 et AMD64, à installer localement avec APT sur les systèmes documentés. |
| Compilation depuis les sources | Cloner le tag présenté avec Git, utiliser la version de Go documentée, compiler avec `go build -mod=readonly -o clisati ./cmd/clisati` puis vérifier avec `./clisati --version`. Le binaire compilé directement affiche `dev` et le SHA Git si disponible. Voir les README pour la procédure. |
| Go | Module versionné `go install github.com/benabot/clisati/cmd/clisati@v1.0.0-rc.2`, avec le prérequis Go documenté. |

La bascule stable dépend de P6.6 et de la disponibilité de chacun des canaux
publics. Le PKG RC2 relève de la qualification et le tap stable de la
publication stable. Après l’installation, proposer `clisati --version` et
`clisati`, avec `clisati train` pour commencer en mode texte.
[Compatibilité et limites](COMPATIBILITY.md) ·
[Qualification des canaux RC2](RELEASE.md#qualification-publique-rc2) ·
[GitHub Releases](https://github.com/benabot/clisati/releases)

## Direction artistique et médias

La direction retenue est **Terminal Premium enrichie de Creative
Terminal**, conformément à l’[arbitrage P6.5.2](DECISIONS.md#decision-p652-direction-artistique).
Le desktop constitue la référence de conception. Sur écran large, placer
le texte et les deux actions à côté de la grande capture authentique. Sur
écran étroit, garder l’ordre texte, actions, aperçu dans une déclinaison
simple à une colonne. Alterner de grandes séquences éditoriales et des
listes courtes plutôt que de fractionner la page en petites cartes. Employer
les filets et l’espace pour rythmer la lecture. Réserver la monospace aux
commandes, raccourcis et légendes techniques.

Privilégier le thème sombre comme référence artistique et dériver un
thème clair cohérent. Conserver le thème système par défaut. Utiliser les
accents de marque selon les usages : cyan pour les commandes et actions,
fuchsia pour les raccourcis et menthe pour la progression. Donner un poids
visuel comparable aux trois démonstrations. Reprendre le traitement
graphique des touches de B avec des libellés explicites (`kbd` lors de
l’intégration), mais pas sa grille fortement asymétrique. Employer
ponctuellement l’ASCII officiel dans une section secondaire, hors du hero.

Retenir d’Atuin la place donnée au produit, de Ghostty la sobriété terminal,
de Charm le caractère des accents, de Zed la hiérarchie éditoriale, de Learn
Terminal les détails issus d’Unix et de shortcutFoo la présentation par
étapes. Les fonds restent opaques et calmes. Le symbole et les couleurs
cyan, menthe et fuchsia portent l’expression de marque. Les maquettes
clair et sombre montreront la capture à sa taille de lecture réelle.
[Benchmark](P65_LANDING_PAGE_BENCHMARK.md) · [Charte](BRAND.md)

| Ressources inspectées | Usage prévu |
| --- | --- |
| Neuf SVG, deux PNG de communication, favicon, palette et bannière ASCII dans `docs/assets/brand/` | Signature web sombre et composition claire, favicon existant et PNG social. Garder les tracés, proportions et couleurs du kit. L’avatar et les autres variantes restent disponibles pour leurs usages propres. |
| Sept PNG dans `docs/assets/demo/` | `clisati-corrected-exercise.png` dans le hero et pour la première démo, `clisati-shortcut.png` et `clisati-progress.png` comme autres affiches. Accès volontaire aux écrans accueil, chapitres, QCM et préférences. |
| Trois GIF dans `docs/assets/demo/` | Première séance (19,18 s), raccourci réel (20,37 s) et progression (27,93 s, version courte). Servir le fichier choisi uniquement après activation. |
| Dossiers locaux CodeNotes `logos/`, `p6-media/gif/` et `p6-media/images/` | Sources et exports complémentaires consultés en lecture seule. La palette du dépôt est la référence web. Les GIF de première séance et de raccourcis, ainsi que le PNG du QCM, sont identiques aux fichiers homonymes intégrés. Les deux exports des préférences ont les mêmes pixels décodés et des octets différents. |

La preuve visuelle doit provenir d’une capture réelle. Pour une variante
responsive, produire si nécessaire un dérivé fidèle et conserver l’accès
à la capture complète. Donner ses dimensions intrinsèques à chaque image
et employer `srcset` et `sizes` lorsque plusieurs tailles sont servies.
Chaque démonstration conserve son affiche jusqu’à une action volontaire.
Le contrôle de fermeture retire le GIF, restaure l’affiche et rend le focus
au déclencheur. Avec mouvement réduit, offrir en premier l’affiche et le
déroulé. Un lien clairement identifié permet encore d’ouvrir le GIF à la
demande. La page conserve les déroulés lorsque les médias échouent.
[Provenance, durées et octets](DEMONSTRATIONS.md) ·
[Ressources de marque](BRAND.md#choisir-une-ressource)

<a id="p652-maquettes-definitives"></a>

### P6.5.2 — Finalisation des maquettes dans Penpot

L’arbitrage et les maquettes définitives sont approuvés (commit `f310206`).
Les opérations ci-dessous constituent le cahier de recette historique du
[fichier Penpot existant](../PROJECT_STATE.md#p652-exploration-penpot).

1. **Consolider la référence desktop.** Reprendre les wireframes complets
   et la structure de A ; appliquer les accents, les touches illustrées et
   les détails techniques retenus de B. Stabiliser d’abord le desktop
   sombre EN à 1 440 px. Clarifier dans le hero la pratique locale, les
   plateformes macOS/Linux, la disponibilité EN/FR et la correction sans
   exécution des commandes. Éviter les répétitions de ces informations.
2. **Compléter le parcours.** Traiter toutes les sections et ancres de la
   [table de contenu](#parcours-et-contenu), notamment la méthode, les trois
   familles du corpus, les plateformes, la confidentialité, l’installation,
   la FAQ, la documentation et la communauté. Présenter les canaux RC2
   réellement publics, sans anticiper le PKG ou le tap stable. Conserver
   les trois affiches, différencier le rôle de `pwd` dans le hero et la
   première démonstration et rendre les légendes compréhensibles seules.
3. **Consolider le système de design.** Relire les 52 tokens et les trois
   composants existants avant de les étendre. Définir les usages de chaque
   accent, les surfaces, la typographie, les filets, les espacements et les
   états utiles. Corriger le contraste des contours de contrôles, prévoir
   le focus, les états sélectionnés, les retours à la ligne et les liens de
   lecture explicites avec durée et taille. Prévoir thème Système/Clair/
   Sombre, navigation et choix de langue, états des démonstrations et FAQ.
   Ne pas figer la structure à des hauteurs dépendant du texte anglais.
4. **Décliner puis relire.** Produire quatre planches desktop complètes
   à 1 440 px (EN/FR, clair/sombre), puis quatre planches mobiles complètes
   à 390 px avec les mêmes contenus et composants, empilés sans recherche
   graphique indépendante. Contrôler à 1 280 px et à 320 px les zones
   sensibles : navigation, actions, titres, commandes, tableaux, touches,
   libellés français et légendes. Les actions peuvent revenir à la ligne ;
   aucune disposition étroite ne doit masquer les informations essentielles.
   La priorité desktop ne retire ni les contenus du mobile ni les critères
   de recette responsive, d’accessibilité et de référencement de P6.5.1.
5. **Soumettre à validation.** Relire les huit planches exportées et leurs
   objets Penpot, vérifier les ressources officielles, la parité EN/FR,
   les deux thèmes, la hiérarchie, les actions, les contrastes calculables,
   les textes longs, les marges et l’absence de chevauchement. Consigner
   les résultats, les ressources et les limites dans l’état du projet.
   Obtenir l’approbation du mainteneur avant P6.5.3.

Les maquettes ne certifient ni le comportement des contrôles au clavier,
ni la conformité WCAG, ni les budgets réseau. Leurs états et équivalents
textuels préparent les tests de la vitrine construite. La validation des
maquettes ne dispense pas de la recette prévue en P6.5.5 et P6.5.6.

## Architecture recommandée

| Sujet | Proposition et compromis |
| --- | --- |
| Emplacement | Racine du dépôt indépendant `benabot/clisati-website`, localement `/Users/benoitabot/Sites/clisati-website`, avec manifeste npm, verrou, configuration Nuxt et tests. Le dépôt Go `benabot/clisati` reste dans `/Users/benoitabot/Sites/cli-drill`. Aucun submodule ni subtree. |
| Routes | Anglais à `/`, français à `/fr/`, confidentialité à `/privacy/` et `/fr/confidentialite/`. Pages prérendues accessibles directement, canonical et ancres propres. |
| Traduction | Deux catalogues TypeScript stricts, vérifiés pendant le build, et des composants Vue 3 communs. Les ancres, identifiants de médias et données techniques sont partagés. Un module i18n apporterait des fonctions de routage utiles à un site plus vaste. Deux routes fixes justifient des catalogues locaux. |
| Composition | Un gabarit commun et des composants pour en-tête, hero, démonstrations, programme, installation et pied de page. Garder en HTML les commandes, les liens, le contenu de FAQ et les alternatives des médias. Le fichier 404 doit ramener vers les deux accueils. |
| Interactions | Évaluer le prérendu Nuxt avec `noScripts` sur les deux routes pour omettre le runtime d’hydratation. Le choix de `noScripts` reste à confirmer par les tests techniques de P6.5.3. Préférer les contrôles natifs. De petits scripts locaux peuvent améliorer l’ouverture refermable des GIF, la conservation de l’ancre au changement de langue et le contrôle de thème. Contrôler leur présence effective dans le HTML statique. Sans script, le lien de langue ouvre l’accueil traduit et les liens de démonstration ouvrent directement le fichier choisi. |
| Thème | Suivre `prefers-color-scheme` par défaut. Proposer Système, Clair et Sombre via un contrôle nommé lorsque le script est disponible. Persister uniquement le choix explicite dans `localStorage`. Le retour à Système supprime la préférence. Si le stockage est inaccessible, garder le choix pour la page courante. Vérifier le premier rendu et le changement de préférence système à chaud. |
| Médias et outils | Copies explicites et versionnées des médias utiles du dépôt logiciel, avec provenance et SHA source documentés. Build sans accès au dépôt Go. Nuxt, Vue et les dépendances nécessaires au build n’imposent aucun runtime au parcours de lecture. Réserver les outils de typage, navigateur et accessibilité à la validation. Le build compile localement contenu et métadonnées. |
| Distribution | Un registre commun aux deux langues fixe la version présentée, son statut, les couples système et architecture, les commandes, les fichiers et leurs liens publics. Contrôler l’intégrité du registre à chaque build et vérifier les URL de release pendant la qualification. Le navigateur ne consulte pas GitHub pour déterminer la version. |
| Pages | Génération statique Nuxt, base URL `/`, publication de `.output/public` sur un projet Netlify indépendant. Vérifier le build et le SHA autorisé. Tester les accès directs aux quatre routes et aux médias. Domaine personnalisé et HTTPS en P6.5.6. Ne modifier ni NS, ni DNS du portfolio, ni MX, SPF, DKIM ou DMARC. |

Alternative à la solution proposée pour les interactions, l’hydratation
Vue générale faciliterait des composants interactifs complexes. Les
interactions retenues se prêtent à des contrôles natifs et à quelques
améliorations indépendantes. En P6.5.3, examiner la sortie réelle de la
version Nuxt 4 verrouillée et tester avec JavaScript désactivé.
[Nuxt 4 et les pages principalement statiques](https://nuxt.com/docs/4.x/guide/recipes/mostly-static-sites).

### Design system et socle CSS

- Organiser la cascade en couches dans l’ordre reset, tokens, base,
  compositions, composants, utilitaires. Limiter le reset au dimensionnement
  des boîtes, aux marges utiles et à l’héritage des contrôles. Préserver le
  focus natif et les marqueurs de liste.
- Définir les valeurs primitives de palette, d’espacement et de typographie
  en custom properties. Les rôles sémantiques couvrent surface, texte, lien,
  bordure et focus. Les propriétés de composant servent uniquement aux
  variations locales effectives, par exemple la surface d’une affiche.
- Utiliser la pile système sans-serif et la pile monospace système. Partir
  d’un corps de `1rem`, d’un interligne sans unité et de lignes d’environ
  60 à 70 `ch`. Préférer les échelles d’espacement en `rem`, les alignements
  et propriétés logiques et les titres fluides bornés en `rem`. Vérifier
  que la part liée au viewport permet l’agrandissement effectif du texte.
- Construire d’abord à une colonne. Employer Grid pour les grandes
  compositions et Flexbox avec retour à la ligne pour les actions. Tester
  les chaînes longues, les URL, les commandes et les libellés français.
  Autoriser la réduction des pistes et enfants flexibles. Garder le
  défilement horizontal local aux contenus intrinsèquement larges et
  vérifier leur accès clavier.
- Ajouter `subgrid` ou une requête de conteneur uniquement si la maquette
  en démontre l’utilité. Garder un empilement ou une grille indépendante
  comme repli. Utiliser Baseline *widely available* comme repère et
  vérifier les limites sur les dernières versions stables de Chromium,
  Firefox, Safari macOS et Safari iOS lors de la recette. Consigner les
  versions et tester chaque repli retenu.
- Employer les SVG de marque locaux et des icônes simples avec libellé
  visible ou nom accessible. Donner un contour de focus visible et
  préserver la lisibilité en couleurs forcées. Éviter les animations
  permanentes. Respecter `prefers-reduced-motion` pour toute transition.
  [HTML par fonction](https://blog.alena.rocks/en/artifacts/html-elements/) ·
  [Unités CSS](https://cssunits.com/) · [Baseline](https://web.dev/baseline)

Contrastes calculés en sRGB pour des couleurs opaques de la palette
officielle sur leurs fonds de référence. Le rendu final devra aussi
vérifier les légendes, les variantes de boutons, les liens et le focus
contre leurs surfaces effectives, dans les deux thèmes.

| Fond | Texte | Cyan | Menthe | Fuchsia |
| --- | ---: | ---: | ---: | ---: |
| Clair `#FFFFFF` | 15,55:1 | 5,16:1 | 5,34:1 | 6,32:1 |
| Sombre `#15171E` | 16,34:1 | 12,35:1 | 11,74:1 | 7,27:1 |

Viser au minimum 4,5:1 pour le texte courant, 3:1 pour le grand texte au
sens WCAG et 3:1 pour les éléments graphiques et états nécessaires qui
relèvent du critère de contraste non textuel. Ne pas arrondir un ratio
insuffisant pour le faire passer.
[Palette et provenance](BRAND.md) · [WCAG 2.2](https://www.w3.org/TR/WCAG22/)

### Référencement et diffusion

Donner aux deux pages des titres, descriptions et métadonnées Open Graph
localisés. Réutiliser le PNG social de 1 280 × 640 px, avec son URL absolue
et une description adaptée à la langue, dans les métadonnées sociales
et les cartes X. Utiliser le favicon existant. Déclarer les canonical
absolus et les liens `hreflang` réciproques `en` et `fr`, avec `x-default`
vers l’accueil anglais. Le sitemap statique liste les deux URL canoniques.
Publier `robots.txt` à la racine de `clisati.beabot.fr` et vérifier
l’exploration des routes publiques et la référence au sitemap.
Écarter les données structurées tant qu’aucun usage concret ne les justifie.
[Portée de robots.txt](https://developers.google.com/crawling/docs/robots-txt/create-robots-txt)

Réutiliser les textes du plan de communication pour le positionnement et
les messages de lancement. Le Wiki reste accessible depuis chaque langue.
Vérifier que la version annoncée, les fichiers proposés et la release
effectivement ouverte correspondent avant les annonces de P7.
[Communication](COMMUNICATION.md) ·
[Wiki EN](https://github.com/benabot/clisati/wiki/Home) ·
[Wiki FR](https://github.com/benabot/clisati/wiki/Accueil) ·
[Issues](https://github.com/benabot/clisati/issues) ·
[Signalement de sécurité](../SECURITY.md)

## Budgets et protocole d’écoconception

Le mainteneur a validé l’ensemble des plafonds ci-dessous comme critères de recette. Les tailles brutes
des fichiers existants sont mesurées. Le transfert et le rendu de la
vitrine seront mesurés sur le build de production.

| Indicateur | Plafond validé | Périmètre et justification |
| --- | ---: | --- |
| Total initial | 240 Kio transférés | Une entrée utile et lisible. Inclure les requêtes anticipées par le chargement différé et les en-têtes dans le total réseau. |
| HTML | 28 Kio | Une page complète dans sa langue, avec métadonnées et contenu de repli. |
| CSS | 20 Kio | Une composition native et les deux thèmes. |
| JavaScript | 8 Kio | Interactions progressives ciblées. Reporter séparément la taille des scripts incorporés et compter ces octets une seule fois dans le total de transfert. |
| Images et icônes | 180 Kio | Le PNG du hero pèse 57 961 octets bruts. Le reste couvre les signes de marque et les affiches effectivement déclenchées. |
| Polices téléchargées | 0 octet | Piles système. |
| Ressources tierces et GIF avant action | 0 requête | Liens externes ordinaires, sans prefetch vers GitHub ni intégration de lecteur. |
| Requêtes initiales | 10 | Suivre les ressources réellement déclenchées par chaque page à froid. |
| DOM | 550 éléments | Compter les éléments du document rendu avant interaction. Favoriser les listes et groupes sémantiques pour les contenus répétés. |
| Démonstration activée | 1 GIF, 3 Mio au plus par activation à froid | Inclure le coût réel de la demande. Les trois fichiers actuels pèsent 961 702, 1 394 500 et 3 027 085 octets bruts. |
| Core Web Vitals | LCP ≤ 2,5 s, INP ≤ 200 ms, CLS ≤ 0,1 | Cibles terrain au 75ᵉ percentile lorsqu’il existe assez de données publiques. Examiner les traces de laboratoire pour diagnostiquer les écarts. |

1. Tester chaque langue avec la même version stable de Chromium, le build
   de production servi à la racine `/`, puis l’URL effectivement déployée.
   Utiliser un profil mobile de 390 × 844 pixels CSS à DPR 2 et un profil
   ordinateur de 1 280 × 800 à DPR 1. Pour le mobile de référence, consigner
   un débit descendant de 1,6 Mbit/s, 150 ms de latence et un ralentissement
   CPU ×4. Noter la machine, le profil et les versions pour les comparaisons.
2. À froid, lancer une navigation dans un contexte neuf. À chaud, recharger
   avec le cache disponible dans le même contexte. Relever les requêtes
   lancées entre le départ et deux secondes après `load` avant tout
   défilement ou clic. Identifier aussi tout transfert différé automatique
   détecté ensuite. Faire cinq passages à froid et cinq à chaud par langue
   et profil. Conserver médiane et étendue. Un dépassement reproductible
   du plafond doit être traité ou revu par le mainteneur avant publication.
3. Enregistrer HAR et traces avec les outils réseau et performance de
   Chromium. Comparer les tailles brutes des fichiers, le corps transféré
   après encodage et le transfert total observé. Affecter aux catégories
   leurs corps encodés et garder le total de la capture réseau comme mesure
   de référence. Noter les réponses de cache, la compression, `currentSrc`,
   le candidat LCP, les décalages et le temps du thread principal. Charger
   l’image d’ouverture dans le HTML initial. Appliquer `fetchpriority="high"`
   si elle est effectivement prioritaire. Différer nativement les affiches
   hors écran et relever les chargements anticipés.
4. Rejouer la navigation vers l’installation, puis l’ouverture et la
   fermeture de chacun des GIF sur une arrivée à froid. Comparer le nombre
   de requêtes et les octets au parcours sans action. Confirmer l’absence
   d’hydratation générale et de chargement automatique des GIF. Vérifier
   l’absence de requête tierce hors exception GoatCounter approuvée. Refaire le même parcours après toute correction.
5. Utiliser Lighthouse et les traces pour observer LCP, CLS et le
   traitement des interactions en laboratoire. Rapporter l’INP terrain
   seulement si des données publiques suffisantes sont disponibles.
   Ne pas ajouter de collecte de performance par le site. Décrire les résultats
   comme des mesures de transferts et de rendu, avec leurs conditions et
   limites. Un score de performance ne donne aucune mesure du bilan carbone.
   [Core Web Vitals](https://web.dev/articles/vitals) ·
   [Web Sustainability Guidelines du W3C](https://www.w3.org/TR/web-sustainability-guidelines/)

### Mesure d’audience et budgets

GoatCounter est une option du site seul, désactivée par défaut. Limiter la
mesure aux pages et provenances agrégées ; les événements de clic restent
optionnels et soumis à validation. Exclure les identifiants persistants,
le profilage et les paramètres d’URL susceptibles de contenir des données
personnelles. Vérifier les traitements réels et la nécessité éventuelle du
consentement avant activation. Le refus ou l’échec du service ne doit pas
altérer la navigation. Ne pas modifier le logiciel Go.

Les plafonds validés restent inchangés, notamment zéro requête tierce avant
action. Si GoatCounter exige une exception, la soumettre au mainteneur avant
activation ; mesurer séparément le coût avec et sans mesure d’audience et
inclure ses scripts et requêtes dans les budgets globaux. Sans approbation
explicite de cette exception et validation de confidentialité, publier le
site sans mesure d’audience.

## Recette fonctionnelle et accessibilité

L’objectif est WCAG 2.2 AA. Les contrôles automatisés couvrent les défauts
détectables et la recette manuelle confirme les parcours et états rendus.
[WCAG 2.2](https://www.w3.org/TR/WCAG22/)

| Type | Contrôles d’acceptation |
| --- | --- |
| Build et typage | Générer les accueils et les politiques EN/FR sous le chemin de base, vérifier TypeScript strict et la parité des catalogues, des ancres et des canaux affichés. Vérifier 404, médias, canonical, hreflang, titres, descriptions et sitemap. |
| Navigateur automatisé | Avec Playwright, tester les accès directs, les liens d’installation, la préservation des ancres au changement de langue avec script, le repli sans script, la persistance du thème, le stockage refusé et le chargement volontaire d’un seul GIF. Contrôler et documenter les réponses d’échec des médias. |
| Accessibilité automatisée | Utiliser axe-core sur les deux pages et les deux thèmes, au repos et avec une démonstration ouverte. Vérifier le HTML généré, la hiérarchie des titres, les landmarks, les noms accessibles, les alternatives et les contrastes détectables. Corriger les violations constatées et examiner les contrôles que l’outil ne peut conclure. |
| Clavier et tactile | Parcourir lien d’évitement, navigation, changement de langue, thème, FAQ et démonstrations. Vérifier le focus visible et non masqué, l’absence de piège, la restitution du focus et l’accès sans survol. Viser des cibles de 24 × 24 pixels CSS au minimum, sous réserve des exceptions WCAG. |
| Lecteurs d’écran | Avec VoiceOver et Safari, puis NVDA et Firefox, vérifier l’annonce des titres, liens, changements de langue, figures, déroulés, options de téléchargement et états des contrôles. Consigner plateforme et version. |
| Adaptation visuelle | Vérifier les deux langues et thèmes à 320, 390 et 1 280 pixels CSS. Tester texte à 200 %, zoom à 400 % et espacement de texte personnalisé. Le parcours de lecture et les actions restent accessibles sans défilement horizontal global. Vérifier mouvement réduit, couleurs forcées, images désactivées et libellés longs. |
| Recette publique | Dans chaque langue, suivre découverte, installation et Wiki. Vérifier les fichiers par architecture, le canal affiché, la navigation clavier, le thème, les liens de GitHub et la présence des équivalents textuels des trois GIF. |

## Découpage et critères de passage

| Sous-phase | Périmètre et livrable | Critère de passage et dépendance |
| --- | --- | --- |
| P6.5.1 — Cahier des charges | Ce document, mise à jour de l’état du projet et découpage du backlog. | Vérifier cohérence, liens, ancres et périmètre sur le point de départ qualifié. Obtenir l’approbation explicite du mainteneur avant la suite. |
| P6.5.2 — Direction artistique | Wireframes et maquettes originales sur petit et grand écran, en EN et FR, en clair et sombre. | Après validation de P6.5.1, faire approuver la hiérarchie, la lisibilité de l’exercice réel, les actions principales et les usages des ressources de marque. |
| P6.5.3 — Architecture et design system | Socle Nuxt isolé, pages et composants partagés, tokens, source de distribution et outillage de recette. | Après validation des maquettes, obtenir les pages statiques et leurs ressources à la racine du domaine, vérifier TypeScript, la navigation et les replis. |
| P6.5.4 — Vitrine bilingue | Contenu EN/FR, médias, installation, FAQ, navigation et métadonnées. | Sur le socle vérifié, établir la parité éditoriale, la conformité à la version présentée et le chargement volontaire des trois GIF. |
| P6.5.5 — Audits et remédiations | Procès-verbal de recette fonctionnelle, accessibilité et performance avec captures de mesures et limites. | Sur le build de production, rejouer les parcours identiques après correction. Faire accepter les résultats et tout écart résiduel. |
| P6.5.6 — Déploiement et recette finale | Configuration Netlify dédiée, déploiement du build vérifié, HTTPS et recette de l’URL publique. | Après la stable P6.6d, la requalification P6.6e et l’autorisation de publication, déployer le SHA choisi. Vérifier les deux langues, les médias et les liens publics puis renseigner Website. |

## Validation du mainteneur

Le mainteneur a approuvé le cahier des charges P6.5.1 et validé les choix
suivants.

- Développer dans le dépôt indépendant `benabot/clisati-website`.
- Servir l’anglais à `/` et le français à `/fr/`, sans préfixe.
- Publier sur Netlify à `https://clisati.beabot.fr/` après qualification.
- Prévoir GoatCounter pour le site seul, sous réserve des validations
  de confidentialité et de budgets réseau.
- Suivre le thème système par défaut et mémoriser le choix manuel.
- Appliquer l’ensemble des budgets d’écoconception de ce cahier des charges.
- Couvrir Chromium, Firefox, Safari macOS et Safari mobile lors de la recette.
- Réutiliser les dix médias existants avec des descriptions localisées.
  Aucune nouvelle capture n’est requise.

La direction artistique est approuvée par la
[décision P6.5.2 du 17 décembre](DECISIONS.md#decision-p652-direction-artistique).
Les maquettes définitives sont approuvées et intégrées dans `dev` au
commit `f310206`.
Les essais techniques de P6.5.3 détermineront si `noScripts` convient aux
deux pages, à leurs scripts locaux et à leurs replis.
[Backlog P6.5](../TODO.md#p65-site-officiel).
