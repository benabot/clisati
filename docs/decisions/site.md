# Site officiel et communication

[Index des décisions](../DECISIONS.md) · [Ordre validé le 24 décembre](../DECISIONS.md#ordre-publication)

> Les calendriers antérieurs sont remplacés. La stable précède la synchronisation du site et sa publication.

<a id="decision-site-officiel-portfolio-clisati"></a>

## 2026-12-16 — Site officiel bilingue en P6.5 et fiche portfolio en P7

P6.5 porte le site officiel de Clisati. Il sera réalisé en Nuxt 4,
TypeScript et CSS natif, généré statiquement, hébergé sur GitHub Pages
et déployé via GitHub Actions. Il réutilisera les logos, GIF et captures
existants et proposera une navigation EN/FR ainsi que des thèmes clair
et sombre. L’accessibilité et l’écoconception font partie du périmètre.
Le site fonctionnera sans backend ni télémétrie. Il renverra vers GitHub
Releases pour les téléchargements et vers le Wiki EN/FR pour la
documentation de référence, sans la dupliquer. Le développement
commencera à l’ouverture de P6.5.

Le projet de seconde vitrine indépendante `benabot/clisati-website`
hébergée sur Netlify est retiré du planning. Après la publication de
`v1.0.0`, P7 consiste à créer une fiche projet Clisati sur beabot.fr,
orientée portfolio professionnel et retour d’expérience technique.

Cette décision actualise le volet web de la
[présence publique du 10 décembre](securite.md#presence-publique-clisati)
et de la [séquence de lancement du 14 décembre](distribution.md#roadmap-clisati-v1).
[Site officiel P6.5](../../TODO.md#p65-site-officiel) ·
[Fiche projet P7](../../TODO.md#p7-fiche-projet-clisati).

<a id="decision-p652-direction-artistique"></a>

## 2026-12-17 — P6.5.2, arbitrage de la direction artistique du site

Le mainteneur valide l’arbitrage à l’issue de l’exploration Penpot :
**Terminal Premium (A), enrichie des éléments identitaires de Creative
Terminal (B)**. L’examen visuel des huit exports PNG a confirmé la
hiérarchie plus directe de A sur ordinateur, la meilleure expression de
la culture terminal dans B et la réduction excessive des affiches de
raccourcis et de progression dans la grille asymétrique de B. Sur mobile,
les deux directions plaçaient les actions principales à une hauteur
comparable. B apporte notamment une représentation graphique des touches
qui mérite d’être conservée.
[Exploration et preuves](../../PROJECT_STATE.md#p652-exploration-penpot).

Le mainteneur valide les dix choix suivants :

1. Retenir la structure de A : hero concentré en deux colonnes sur
   ordinateur, navigation simple, grande capture et actions explicites.
2. Adopter la représentation graphique des raccourcis de B, notamment
   `Ctrl+B`, sans simuler une capture de touches dans le navigateur.
3. Exploiter les accents cyan pour les commandes et actions principales,
   fuchsia pour les raccourcis et menthe pour la progression, avec des
   libellés explicites qui ne reposent pas uniquement sur la couleur.
4. Conserver la sans-serif pour les titres éditoriaux et réserver la
   monospace aux commandes, touches et autres éléments techniques.
5. Employer ponctuellement l’ASCII officiel hors de la zone principale
   du hero, sans concurrencer le slogan ni la preuve produit.
6. Donner aux trois démonstrations une importance visuelle comparable ;
   ne pas reprendre la grille fortement asymétrique de B.
7. Privilégier artistiquement le sombre et décliner le clair de manière
   cohérente. Conserver Système comme thème par défaut et la mémorisation
   du choix explicite approuvées en P6.5.1.
8. Améliorer la lisibilité des captures et de leurs équivalents textuels,
   avec des dérivés fidèles si nécessaire et accès aux originaux.
9. Corriger les contrastes, la densité des écrans étroits et les risques
   de débordement des textes EN/FR identifiés lors de la revue.
10. Finaliser et faire valider les maquettes complètes dans Penpot avant
    toute intégration Nuxt en P6.5.3.

**Priorité ordinateur.** Le mainteneur précise que Clisati est avant tout
un logiciel de terminal. L’effort de direction artistique doit donc
porter sur le desktop. Le mobile est une vitrine de consultation, utile
au référencement et à l’accès au contenu, pas une seconde expérience
graphique à concevoir indépendamment ni un environnement d’entraînement.
Produire une déclinaison responsive simple, avec les mêmes informations,
liens et alternatives textuelles. Cette priorité réduit le travail de
recherche artistique mobile, sans lever les exigences de lisibilité,
d’accessibilité, de parité éditoriale, de référencement ni les budgets et
la matrice de recette déjà approuvés en P6.5.1.

Les explorations A et B restent les références historiques du choix.
L’arbitrage est accepté ; les maquettes définitives et leur recette
visuelle restent à réaliser et à approuver. Le
[cahier des charges du site](../SPEC_WEBSITE.md#p652-maquettes-definitives)
précise le parcours de finalisation. Cette décision complète celle du
[16 décembre](#decision-site-officiel-portfolio-clisati) sans modifier
la technologie, le périmètre produit ni le séquencement de P6.5.

## P6.5.2 — Navigation, identité éditoriale et confidentialité du site

Le mainteneur conserve la base Terminal Premium enrichie de Creative
Terminal. La navigation principale affiche le logo relié à l’accueil,
Installation, Documentation, GitHub, la langue et le thème. Documentation
ouvre le Wiki de la langue active. Les démonstrations et le programme
restent dans la page et gardent leurs ancres. L’action secondaire de
l’accueil mène directement aux démonstrations.

La fin de page explique en deux langues l’origine pālie du nom et la
vocation pédagogique de Clisati. Le crédit open source cite Benoît Abot et
relie son nom à `https://beabot.fr/` dans cette section et dans le pied de
page. Le retour d’expérience technique sur le blog relève de P7.

Une politique bilingue dédiée, reliée depuis le pied de page, distingue
le logiciel local du site hébergé. Elle présente la préférence de thème
du site, le rôle de GitHub Pages et les traitements constatés avant
publication. L’identité légale de l’éditeur, le canal de contact, les
mentions relatives aux droits et les traitements à déclarer doivent être
confirmés avant publication. [Cahier des charges](../SPEC_WEBSITE.md#confidentialite-du-site) ·
[Origine du nom](../BRAND.md#origine-du-nom-clisati).

<a id="decision-p7-article-technique"></a>

## P7 — Article technique et retour d’expérience après v1.0.0

La publication sur beabot.fr prend la forme d’un article de blog
approfondi et d’un retour d’expérience personnel, après la publication
de `v1.0.0`. L’article présente les compétences mobilisées, les choix
d’architecture et leurs motivations, les difficultés et solutions,
la distribution multiplateforme, l’écoconception et l’accessibilité,
la méthode de développement assisté par l’IA et le bilan critique.

Le site officiel reste la référence pour découvrir et installer Clisati.
Le blog apporte un éclairage original sans duplication substantielle du
site, des README ou du Wiki. Les liens croisés seront ajoutés lorsque
l’article aura une URL publiée. Cette décision actualise la forme de P7
décrite le [16 décembre](#decision-site-officiel-portfolio-clisati).

<a id="decision-p65-site-depot-independant"></a>

## 2026-12-18 — P6.5, séparation du site officiel et hébergement Netlify

Le mainteneur décide de développer et publier le site officiel de
Clisati dans un dépôt Git indépendant du logiciel.

Cette décision remplace uniquement les dispositions d'hébergement,
d'emplacement du code et de mesure d'audience de la décision du
16 décembre 2026. Les choix éditoriaux, artistiques, techniques,
d'accessibilité et d'écoconception validés en P6.5.1 et P6.5.2
restent applicables.

### Organisation des dépôts

| Élément | Logiciel | Site officiel |
| --- | --- | --- |
| Dépôt GitHub | `benabot/clisati` | `benabot/clisati-website` |
| Dossier local | `/Users/benoitabot/Sites/cli-drill` | `/Users/benoitabot/Sites/clisati-website` |
| Technologie | Go | Nuxt 4, TypeScript, CSS natif |
| Publication | GitHub Releases | Netlify |
| CI/CD | Chaîne Go existante | Chaîne web indépendante |

Le dossier local historique du logiciel n'est pas renommé.
Aucun submodule, subtree ou lien Git entre les deux dépôts n'est prévu.

Les ressources de marque et les informations produit proviennent
du dépôt logiciel. Le site conserve les copies versionnées nécessaires
à sa génération statique, sans dépendance réseau envers GitHub pendant
le build ni au chargement des pages.

### Hébergement et domaine

Le site officiel est généré statiquement et publié sur Netlify,
dans un projet distinct du portfolio beabot.fr.

L'URL cible est `https://clisati.beabot.fr/`.

L'anglais est servi à `/` et le français à `/fr/`.
La politique de confidentialité est accessible à `/privacy/`
et `/fr/confidentialite/`.

Les URL publiques et les métadonnées sont centralisées afin de
faciliter une éventuelle migration vers un domaine indépendant.

La gestion DNS reste assurée par Netlify DNS ; le registrar reste Gandi.

La mise en place du sous-domaine ne doit modifier ni les serveurs de
noms, ni les enregistrements du portfolio, ni les enregistrements de
messagerie MX, SPF, DKIM et DMARC. La migration de la messagerie vers
iCloud+ constitue une opération distincte.

### Mesure d'audience

Une mesure d'audience minimale avec GoatCounter est autorisée
exclusivement sur le site vitrine.

Elle peut couvrir les pages consultées, les provenances du trafic,
les langues et certains clics vers les ressources du projet.

Aucune télémétrie n'est introduite dans le logiciel Go.
Les exercices, la progression et les préférences du logiciel
restent locaux.

L'intégration de GoatCounter est conditionnée à la vérification
de ses paramètres de confidentialité, des traitements du fournisseur
et des exigences applicables de la CNIL et du RGPD.

En l'absence de validation suffisante, la mesure d'audience reste
désactivée.

### Organisation des phases

> Ordre historique remplacé par la [décision du 24 décembre](../DECISIONS.md#ordre-publication).

- P6.5.1 : cahier des charges validé, actualisé par cette décision.
- P6.5.2 : direction artistique et maquettes Penpot validées.
- P6.5.3 : fondations Nuxt et design system dans le dépôt vitrine.
- P6.5.4 : intégration bilingue et contenus.
- P6.5.5 : audits et remédiations.
- P6.5.6 : publication Netlify et recette de l'URL publique.
- P6.6 : publication stable du logiciel, dans son dépôt Go.
- P7 : article technique sur beabot.fr après v1.0.0.

La chaîne CI/CD Go et les règles de qualification du logiciel
restent inchangées.

Cette décision actualise :
- [Site officiel du 16 décembre](#decision-site-officiel-portfolio-clisati)
- [Cahier des charges P6.5](../SPEC_WEBSITE.md)
- [Direction artistique P6.5.2](#decision-p652-direction-artistique)

<a id="decision-p65-site-depot-independant-synthese"></a>

## 2026-12-18 — P6.5, séparation du site officiel et hébergement Netlify

Cette décision remplace les dispositions d’emplacement, d’hébergement et
de mesure d’audience du [16 décembre](#decision-site-officiel-portfolio-clisati).
Les choix éditoriaux, artistiques, d’accessibilité et d’écoconception
validés en P6.5.1 et P6.5.2 restent applicables.

| Élément | Logiciel | Site officiel |
| --- | --- | --- |
| Dépôt GitHub | `benabot/clisati` | `benabot/clisati-website` |
| Dossier local | `/Users/benoitabot/Sites/cli-drill` | `/Users/benoitabot/Sites/clisati-website` |
| Technologie | Go | Nuxt 4, TypeScript, CSS natif |
| Publication | GitHub Releases | Netlify |
| CI/CD | Chaîne Go existante | Chaîne web indépendante |

Le dossier historique du logiciel reste inchangé. Aucun submodule ni
subtree. Les ressources et informations produit proviennent du dépôt
logiciel ; le site conserve des copies versionnées avec leur provenance,
sans dépendance envers le dépôt Go pendant le build ou la consultation.

Le site est généré statiquement dans un projet Netlify distinct du
portfolio. L’URL cible est `https://clisati.beabot.fr/`, avec l’anglais
à `/`, le français à `/fr/` et les politiques de confidentialité à
`/privacy/` et `/fr/confidentialite/`. Centraliser les URL publiques.
Gandi reste registrar et Netlify assure le DNS. Ne modifier ni les NS,
ni la zone existante par réinitialisation, ni les enregistrements du
portfolio, ni les MX, SPF, DKIM et DMARC. La migration iCloud est distincte.

GoatCounter est autorisé en principe pour le site seul, sous réserve de
validation des traitements, des exigences CNIL et RGPD et des budgets
réseau. Il reste désactivé par défaut. Toute exception au plafond de zéro
requête tierce avant action nécessite une approbation explicite.
Aucune télémétrie dans le logiciel Go ; progression et préférences locales.

P6.5.1 est actualisée par cette décision ; P6.5.2 reste validée au commit
`f310206`. P6.5.3 à P6.5.6 se déroulent dans le dépôt web indépendant.
P6.6 reste la publication stable du logiciel et P7 l’article technique
sur beabot.fr après v1.0.0. La qualification Go reste inchangée.

[Cahier des charges](../SPEC_WEBSITE.md) ·
[Direction artistique](#decision-p652-direction-artistique).
