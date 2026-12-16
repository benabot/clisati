# Clisati — Benchmark des landing pages (P6.5)

**Recherche et propositions du 16 décembre 2026.** Document préparatoire à la
conception du site officiel. Les recommandations ne constituent ni une
maquette validée ni une décision d’implémentation.

## 1. Objectif et cadre

Identifier les bonnes pratiques de contenu, de positionnement et de design
chez les outils d’apprentissage du terminal et les logiciels CLI/TUI open
source. L’objectif est de créer une vitrine originale pour Clisati, pas de
reproduire l’apparence ou les textes de ces sites.

Le périmètre de référence reste celui de [P6.5](../TODO.md#p65-site-officiel)
et de la [décision du 16 décembre 2026](DECISIONS.md#decision-site-officiel-portfolio-clisati) :
Nuxt 4, TypeScript, CSS natif, génération statique, GitHub Pages et déploiement
via GitHub Actions ; navigation EN/FR, thèmes clair et sombre, accessibilité,
écoconception, sans backend ni télémétrie. Le développement commencera à
l’ouverture de P6.5. Le site oriente vers GitHub Releases et le Wiki, sans
répliquer la documentation de référence.

**Méthode :** recherche Web, consultation des pages officielles et examen
visuel de dix accueils dans un navigateur à 1 280 × 720 px : Learn Terminal,
Clidrill, shortcutFoo, Turtle, ShellTrainer, Atuin, Ghostty, Starship, Yazi et
Charm. Zed et les références complémentaires ont été examinés à partir
de leurs contenus Web indexés. Terminal Dojo a refusé
la connexion lors de l’essai visuel. Il ne s’agit pas d’un audit exhaustif
d’accessibilité, de performances ou des fonctionnalités des concurrents ;
les chiffres mentionnés sont ceux affichés par leurs sites à cette date.

## 2. Concurrents directs et références pédagogiques

### 2.1. Learn Terminal

- Site : [learn-terminal.com](https://learn-terminal.com/).
- Produit : cours interactif dans un shell isolé dans le navigateur, avec
  curriculum, feedback et aperçu d’une leçon ; première leçon gratuite.
- Design : mise en page revisitée d’une page de manuel Unix (`NAME`,
  `SYNOPSIS`, `DESCRIPTION`, `EXAMPLES`, `OPTIONS`), typographie monospace
  et sans-serif, fond très sombre, accent vert acide et contraste marqué.
- Contenu : explique d’abord le problème utilisateur, la crainte de casser
  quelque chose, puis le programme et la méthode de travail.
- **À retenir :** les références graphiques à la culture Unix, la structure
  éditoriale et l’argumentaire sur l’apprentissage sans risque.
- **À éviter :** recopier l’organisation complète du manuel ou son identité
  colorée. Clisati reste un logiciel local, non un cours dans le navigateur.

### 2.2. Clidrill

- Site : [clidrill.com](https://clidrill.com/).
- Produit : pratique Linux dans un shell Web, missions vérifiées dans un
  système de fichiers de travail et sur des variantes cachées du scénario.
  Le site annonce 121 tâches et six niveaux, dont les 15 premières tâches
  accessibles gratuitement sans inscription.
- Design : fond clair, très grande accroche noire, vert olive en accent,
  démonstration sombre à droite de la présentation.
- Contenu : exemples de tâches réelles, aperçu de trois exercices et
  parcours décomposé en niveaux.
- **À retenir :** faire comprendre le produit par un exercice dès le hero,
  puis présenter les catégories de commandes et les bénéfices concrets.
- **À noter :** le nom est proche de l’ancien nom CLI-drill. Cette proximité
  conforte rétrospectivement la pertinence de l’identité Clisati ; elle
  n’établit aucun lien entre les deux projets.

### 2.3. shortcutFoo

- Site : [shortcutfoo.com](https://www.shortcutfoo.com/).
- Produit : entraînement à la mémorisation des raccourcis clavier de plus
  de 100 outils, avec saisie des touches, répétition espacée et exercices
  progressifs.
- Design : fond sombre, motifs discrets, typographie large, accent indigo,
  illustration de clavier et mascotte ; appel à l’action très visible.
- Contenu : problème utilisateur avant liste de fonctionnalités, démarche
  d’apprentissage en étapes, présentation des outils concernés.
- **À retenir :** expliquer la mémorisation active et les automatismes ;
  illustrer les raccourcis, la répétition et la progression.
- **À éviter :** importer la gamification, la répétition espacée algorithmique
  ou la couverture d’applications graphiques de ce service comme si ces
  éléments existaient dans Clisati.

### 2.4. Turtle

- [Présentation officielle](https://2389.ai/research/products/turtle/) ·
  [Dépôt GitHub](https://github.com/2389-research/turtle).
- Produit : TUI locale pour apprendre le terminal et tmux, distribuée via
  Homebrew et Go, sous licence MIT. Projet Go/Bubble Tea/Lip Gloss avec
  progression locale, micro-séances, répétition espacée et gamification.
- Design : fiche produit de 2389 Research, grande illustration rose,
  fond noir et typographie éditoriale forte. Moins une landing page dédiée
  qu’une présentation au sein du site de son éditeur.
- **À retenir :** c’est le concurrent technique le plus proche identifié
  dans cette recherche ; suivre son positionnement et la simplicité de
  son parcours d’installation.
- **À distinguer :** Clisati possède son propre corpus, ses trois niveaux,
  ses modes d’apprentissage et de révision et sa capture réelle des
  raccourcis compatibles. Il n’est pas nécessaire d’ajouter tmux, XP,
  streaks, déblocages ou planification SM-2 pour se différencier.

### 2.5. ShellTrainer

- Site : [shelltrainer.com](https://shelltrainer.com/).
- Produit : apprentissage Linux en ligne avec un shell, des leçons
  interactives et des guides de référence.
- Design : fond noir, accent vert, hero en deux colonnes avec le terminal
  à droite, boutons d’accès au cours et à la référence.
- Contenu : couverture des familles de commandes, indicateurs quantitatifs
  (52 guides de commandes et 60 leçons interactives affichés), organisation
  du contenu par usage et par commande.
- **À retenir :** présenter clairement la richesse du corpus et ses grandes
  familles, sans transformer la vitrine de Clisati en annuaire de commandes
  ou dupliquer le Wiki.

### Autres références à consulter

| Site | Intérêt |
| --- | --- |
| [Terminal Dojo](https://terminaldojo.dev/) | Scénarios de commande et correction ; intéressant pour l’argumentaire pédagogique. Contenu indexé consulté, page inaccessible lors de l’essai visuel. |
| [WebTerm](https://webterm.app/en) | Parcours progressif Terminal/Linux, Vim et Git dans le navigateur. |
| [VIM Adventures](https://vim-adventures.com/) | Acquisition de commandes par la pratique ludique et l’apprentissage des gestes. |

## 3. Références de design CLI/TUI

| Site | Observation | Application possible à Clisati |
| --- | --- | --- |
| [Atuin](https://atuin.sh/) | Hero en deux colonnes, typographie massive et chaleureuse, fond bleu pétrole, aperçu terminal très identifiable, commande d’installation copiable ; fonctions présentées par usages. | **Référence graphique principale.** Mettre le produit et l’installation au premier plan tout en conservant une identité indépendante. Ne pas reprendre la sync, les comptes ni les fonctionnalités IA/MCP d’Atuin. |
| [Ghostty](https://ghostty.org/) | Accueil minimaliste sur fond noir : fenêtre de terminal avec illustration ASCII, une description, deux boutons. | Montrer le vrai terminal, réduire le texte et renforcer le caractère de la marque. Ne pas adopter un minimalisme qui masquerait le corpus et la pédagogie. |
| [Starship](https://starship.rs/) | Logo central, thème clair, accent coloré, trois blocs de bénéfices, accès direct à l’installation, choix de langue et de thème. | Navigation, présentation des plateformes, installation et gestion bilingue. |
| [Charm](https://charm.land/) | Direction artistique expressive, grands titres, fond violet saturé, identité de marque forte ; bibliothèque de produits terminal. | Assumer la palette chromatique Clisati et la nature TUI du logiciel, sans copier ses effets graphiques ni les produits promus. |
| [Yazi](https://yazi-rs.github.io/) | Vitrine open source classique, hero vert, accès direct à la documentation, grille de fonctionnalités illustrées. | Organisation nette des fonctionnalités et de la navigation ; éviter les illustrations génériques lorsque de vraies captures suffisent. |
| [Zed](https://zed.dev/) | Positionnement premium d’un outil de développement, bénéfices détaillés et accès direct au téléchargement et aux versions. Contenu indexé consulté, rendu visuel non vérifié. | Hiérarchiser les fonctionnalités autour des usages et viser un niveau de finition professionnel. |

## 4. Classement éditorial des références

Notes subjectives sur 10 : intérêt du design, pertinence du contenu et
proximité avec Clisati comme source d’inspiration. Ces notes ne sont ni
une mesure objective de qualité, ni un classement des logiciels. La note
de design de Zed est indicative, faute d’examen visuel direct.

| Site | Design | Contenu | Pertinence |
| --- | ---: | ---: | ---: |
| Atuin | 10 | 9 | 9 |
| Learn Terminal | 9 | 9 | 10 |
| shortcutFoo | 8 | 10 | 9 |
| Clidrill | 8 | 9 | 10 |
| ShellTrainer | 8 | 9 | 9 |
| Ghostty | 9 | 6 | 8 |
| Starship | 8 | 8 | 8 |
| Charm | 9 | 7 | 8 |
| Turtle | 6 | 8 | 10 |
| Zed | 9 | 8 | 6 |
| Yazi | 6 | 7 | 7 |

Les cinq références à retenir en priorité : Atuin pour la composition,
Learn Terminal pour la culture Unix, shortcutFoo pour la pédagogie,
Clidrill pour le positionnement concurrentiel et Ghostty pour le minimalisme.

## 5. Directions artistiques envisagées

| Direction | Caractéristiques | Références | Avis |
| --- | --- | --- | --- |
| A — Terminal premium | Fond sombre et variante claire, typographie affirmée, capture du produit dans une composition généreuse, accents colorés maîtrisés. | Atuin, Ghostty | **Recommandée comme direction générale.** |
| B — Manuel Unix contemporain | Titres de section inspirés des conventions Unix, labels courts monospace, grilles éditoriales et blocs de commande. | Learn Terminal | Utiliser ponctuellement les détails typographiques, sans reproduire la page de manuel entière. |
| C — Plateforme d’apprentissage | Progression visuelle, présentation des compétences, étapes et illustrations de raccourcis. | shortcutFoo, ShellTrainer | Utiliser pour structurer le contenu pédagogique, sans transformer le site en SaaS. |

### Synthèse recommandée

Combiner A pour l’esthétique générale, B pour les détails techniques et C
pour l’explication de la méthode. La vitrine doit évoquer une application
open source aboutie, non un tableau de bord SaaS ou un site de documentation
standard. La direction reste à valider avec le mainteneur avant réalisation.

## 6. Structure proposée pour la landing page

### 6.1. Navigation

Signature web Clisati, liens vers fonctionnalités, programme, installation,
Wiki, GitHub ; sélection EN/FR et thème clair/sombre. Garder la navigation
courte et permettre l’accès à l’installation depuis le début de page.

### 6.2. Hero

Proposition de texte original, à valider et à adapter dans les deux langues :

> **Make your terminal second nature.**
>
> Learn Unix commands, shell shortcuts, Git and modern CLI tools through
> hands-on practice — directly in your terminal.

- Slogan secondaire existant : **Learn the terminal by doing.**
- Bouton principal : `Install Clisati` / `Installer Clisati`.
- Bouton secondaire : `Watch demo` / `Voir la démonstration`.
- Placer une vraie capture de Clisati à côté de la proposition de valeur,
  avec ouverture volontaire de la démonstration vidéo/GIF.
- Si une commande d’installation copiable apparaît dès le hero, elle doit
  correspondre au canal réellement publié au moment de la mise en ligne.
- Sur mobile, empiler texte, actions puis aperçu et proposer le média en
  taille native pour conserver la lisibilité du terminal.

Repères tirés du corpus RC2 présenté dans le README et l’état du projet :

| Exercices | Chapitres | Niveaux | Langues |
| ---: | ---: | ---: | --- |
| 446 | 13 | 3 | EN / FR |

Vérifier ces chiffres sur la version présentée avant toute publication.

### 6.3. How it works / Comment ça marche

1. **Practice / Pratiquer** : saisir une commande dans un scénario ou
   utiliser un raccourci compatible.
2. **Understand / Comprendre** : recevoir le résultat de la correction et
   son explication, comprendre l’erreur éventuelle.
3. **Master / Maîtriser** : revoir les exercices et suivre ses acquis à son
   rythme ; présenter les modes Learn et Review avec leurs règles réelles.

Utiliser une progression visuelle simple, sans promesse de résultat garanti
ni de répétition espacée algorithmique.

### 6.4. Features / Fonctionnalités

Trois preuves visuelles principales, à associer aux ressources P6.1 :

| Fonction | Affiche fixe | Démonstration à ouvrir à la demande |
| --- | --- | --- |
| Command practice | [Exercice corrigé](assets/demo/clisati-corrected-exercise.png) | [Première séance](assets/demo/clisati-demo.gif) |
| Live keyboard shortcut capture | [Raccourci capturé](assets/demo/clisati-shortcut.png) | [Capture réelle](assets/demo/clisati-keyboard-shortcuts.gif) |
| Local progress tracking | [Progression](assets/demo/clisati-progress.png) | [Progression](assets/demo/clisati-learning-progress-short.gif) |

Compléter si nécessaire par le [QCM](assets/demo/clisati-quiz.png), la
[liste des chapitres](assets/demo/clisati-chapters.png) et les
[préférences](assets/demo/clisati-preferences.png). Expliquer clairement que
la capture dépend des touches transmises par le terminal compatible.
Voir la [fiche médias](DEMONSTRATIONS.md) pour les durées, poids, provenance
et règles de réutilisation.

### 6.5. Curriculum / Programme

Présenter les trois familles pédagogiques en langage accessible :

- Unix & Shell Fundamentals : fichiers, navigation, permissions, recherche,
  processus, pipes, redirections et traitement de texte.
- Keyboard Shortcuts : édition de ligne, déplacements, historique et
  raccourcis Bash/Zsh compatibles.
- Git & Modern CLI Tools : fondamentaux Git et modules tiers sélectionnables,
  par exemple `fzf`, `fd`, `zoxide`, `rg`, `bat`, `lazygit` et `yazi`.

Montrer les 13 chapitres sous une forme synthétique, renvoyer vers le
[programme](CURRICULUM.md) ou le Wiki pour le détail ; les outils tiers ne
sont pas requis pour suivre les leçons correspondantes. Ne pas réintroduire
le scanner, la détection des outils installés ou un catalogue utilisateur.

### 6.6. Privacy & Safety / Confidentialité et sécurité

Mettre en avant quatre bénéfices différenciants :

- **Offline-first** : aucun accès Internet nécessaire pour s’entraîner.
- **Safe practice** : les réponses aux exercices de commande sont comparées
  en tant que texte, jamais exécutées.
- **Private by design** : sans compte, sans télémétrie ; préférences et
  progression conservées localement.
- **Open source** : licence MIT, code et corpus disponibles dans le dépôt.

Ce ne sont pas des slogans abstraits : ce sont des garanties du produit
à présenter précisément, selon le [README](../README.md) et la
[spécification](SPEC.md).

### 6.7. Installation, FAQ et communauté

- Présenter macOS et Linux, ARM64 et AMD64 ; Homebrew, archives, Debian et Go
  selon les canaux effectivement disponibles. Consulter la
  [compatibilité](COMPATIBILITY.md) et la [distribution](RELEASE.md).
- Renvoyer vers [GitHub Releases](https://github.com/benabot/clisati/releases)
  pour les téléchargements, les manifestes et les notes de version.
- Ne pas présenter le PKG stable ni le tap stable comme publiés avant leur
  publication autorisée. En phase RC2, distinguer la candidate publique,
  le tap RC et le PKG de qualification privé.
- FAQ courte : faut-il une connexion, un compte, Go ou installer les outils
  enseignés ? Les commandes sont-elles exécutées ? Quels terminaux/systèmes
  sont compatibles ? Où est stockée la progression ? Renvoyer vers le Wiki
  pour les détails techniques.
- Documentation : [Wiki EN](https://github.com/benabot/clisati/wiki/Home)
  et [Wiki FR](https://github.com/benabot/clisati/wiki/Accueil).
- Communauté : [dépôt](https://github.com/benabot/clisati),
  [issues](https://github.com/benabot/clisati/issues), contributions,
  Discussions après activation/validation du lien, et feuille de route.
- Un second appel à l’installation en fin de page, sans compte utilisateur,
  formulaire marketing ou télémétrie.

## 7. Recommandations graphiques spécifiques

Conserver intégralement la [charte intégrée](BRAND.md), ses tracés et ses
proportions. Les couleurs ci-dessous proviennent de cette charte ; ne pas
recréer le logo, importer les marques concurrentes ou reproduire leur UI.

| Variante | Cyan | Menthe | Fuchsia | Texte | Fond |
| --- | --- | --- | --- | --- | --- |
| Sombre | `#67E8F9` | `#6EE7B7` | `#E879F9` | `#F1F5F9` | `#15171E` |
| Claire | `#08788B` | `#087A58` | `#A21CAF` | `#20242C` | `#FFFFFF` |

- Logo : [signature web](assets/brand/clisati-web-dark.svg),
  [lockup clair](assets/brand/clisati-lockup-light.svg),
  [lockup sombre](assets/brand/clisati-lockup-dark.svg) et
  [favicon](assets/brand/favicon.ico), utilisés sur les fonds adaptés.
- Typographie : sans-serif pour les titres et les textes, monospace pour
  les commandes, les raccourcis et les détails du terminal. Préférer les
  polices système ou locales ; vérifier leur lisibilité dans les deux langues.
- Composition : espaces généreux, hiérarchie nette, grandes captures ;
  limiter les petites cartes, les effets de halo et les éléments décoratifs.
- Illustration : privilégier les captures réelles de la TUI et la marque
  existante plutôt que des visuels génériques ou des simulations trompeuses.
- Animations : aucune dépendance lourde ou animation permanente nécessaire.
  Affiches fixes et déclenchement des GIF à la demande ; respecter
  `prefers-reduced-motion` et fournir un équivalent textuel des démonstrations.
- Écoconception : CSS natif, SVG locaux, chargement différé des ressources
  sous la ligne de flottaison, pas de police ou tracker externe ; servir
  seulement les médias demandés, limiter le JavaScript client.
- Accessibilité : tester les contrastes réels dans les deux thèmes, navigation
  clavier, focus visible, textes alternatifs, titres sémantiques, zoom et
  lisibilité des captures sur petit écran.

## 8. Prochaine étape et critères de vérification proposés

À l’ouverture de P6.5, valider d’abord la direction artistique et la
hiérarchie du contenu, puis réaliser une maquette originale à partir des
ressources existantes. Ne pas créer de site ni modifier le logiciel avant
l’ouverture de ce jalon.

Proposition de recette du futur site :

- Vérifier les deux langues, les deux thèmes et la disposition à 320, 390
  et 1 280 px, sans débordement horizontal.
- Contrôler les chiffres, les promesses, les commandes d’installation et
  les liens GitHub/Wiki sur la version effectivement présentée.
- Vérifier le chargement à la demande des trois démonstrations et leur
  accessibilité textuelle ; contrôler les poids transférés et les requêtes
  réseau pour confirmer l’absence de dépendances tierces inutiles.
- Vérifier le parcours installation → première séance → documentation et
  les liens après déploiement statique sur GitHub Pages.

Ces validations sont **proposées, non réalisées** : le présent benchmark
ne valide aucune implémentation web. Les sources externes peuvent évoluer ;
consulter à nouveau les références retenues lors de la conception.

## Ressources internes de référence

- [Backlog P6.5](../TODO.md#p65-site-officiel) et [décisions](DECISIONS.md).
- [État du projet](../PROJECT_STATE.md), [README EN](../README.md) et
  [README FR](../README.fr.md).
- [Spécification](SPEC.md), [charte graphique](BRAND.md),
  [curriculum](CURRICULUM.md) et [démonstrations](DEMONSTRATIONS.md).
