# P6.4 — Présence GitHub et lancement de Clisati

Préparation du 16 décembre 2026 pour validation par le mainteneur. La
[RC2](https://github.com/benabot/clisati/releases/tag/v1.0.0-rc.2) est publique.
Le [lancement P7](../TODO.md#p7-fiche-projet-clisati) intervient après la stable,
la requalification du site et la recette publique P6.5.6, sur autorisation.

## Positionnement

**Learn the terminal by doing.** Le public essaie une commande ou un
raccourci dans le terminal, puis reçoit une correction. **Make your
terminal second nature.** Les séances courtes aident à retrouver ces gestes
au moment où ils servent.

Clisati est un outil libre sous licence MIT pour macOS et Linux, avec
446 exercices disponibles en anglais et en français, 13 chapitres et
trois niveaux. Les séances couvrent les commandes Unix, les raccourcis
Bash et Zsh, Git et des outils CLI modernes. Les commandes saisies comme
réponses sont comparées en texte et ne sont jamais exécutées. La capture
de raccourcis dépend des touches transmises par le terminal. Une fois
installé, Clisati fonctionne hors ligne. La progression reste sur
l’appareil, sans compte utilisateur ni télémétrie.
[Spécification](SPEC.md) · [Compatibilité](COMPATIBILITY.md) · [Identité](BRAND.md)

## Présence GitHub

| Élément | État observé le 16 décembre | Proposition au mainteneur |
| --- | --- | --- |
| About | Description, Topics et Website vides. | **Learn the terminal by doing. An offline trainer for Unix commands and Bash and Zsh shortcuts.** |
| Topics | Aucun topic. | `cli`, `tui`, `terminal`, `shell`, `learning`, `golang`. |
| Social Preview | La page publique annonce une carte `opengraph.githubassets.com` générée par GitHub. Le réglage privé n’a pas été inspecté. | Dans **Settings → Social preview**, choisir [clisati-social-dark.png](assets/brand/clisati-social-dark.png). Le PNG fait 1 280 × 640 px et 50 953 octets. L’examen visuel confirme que le logotype et le slogan sont lisibles sur fond sombre avec de la marge. Vérifier la carte rendue sur le lien du dépôt après chargement et rafraîchissement des caches. [Dimensions GitHub](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/customizing-your-repositorys-social-media-preview) |
| Website | Site Netlify indépendant prévu à `https://clisati.beabot.fr/`, non publié. | Garder le champ vide jusqu’au déploiement P6.5.6. Renseigner l’URL effectivement déployée après vérification publique de la navigation EN/FR et des liens Installation, Wiki et Releases. [Cahier des charges](../TODO.md#p65-site-officiel) · [Benchmark](P65_LANDING_PAGE_BENCHMARK.md) |
| Vitrine, badges et licence | `main`, branche par défaut, affiche encore CLI-Drill et ne contient pas la licence du projet actuel. Sur `dev`, les README validés ont deux badges statiques, MIT et RC2, reliés au fichier de licence et à la candidate publique. | Suivre la promotion de `main` en P6.6. Avant toute annonce, contrôler le rendu public des deux badges, la reconnaissance MIT et les liens vers l’installation, la stable, les deux Wiki et les Issues. La mise à jour des références à la RC2 relève de la préparation de la stable. |
| Contribution | Les deux README et le Wiki expliquent comment signaler un problème ou proposer un changement. `SECURITY.md` décrit le canal privé. Aucun guide autonome ni modèle d’issue ou de PR détecté sur `dev`. | Les consignes existantes couvrent l’ouverture. Garder la contribution en EN ou FR. Vérifier à la sortie que la politique de sécurité correspond à la stable et que le signalement privé est accessible. |
| Issues et Discussions | Issues activées, zéro issue ouverte, libellés GitHub standard. Discussions désactivées. | Conserver `bug`, `documentation` et, au besoin, `enhancement`. Activer Discussions avec accord du mainteneur et ouvrir trois catégories **Announcements / Annonces**, **Q&A / Questions** et **Feedback / Retours**. |

[Vitrine](https://github.com/benabot/clisati) ·
[Branche dev](https://github.com/benabot/clisati/tree/dev) ·
[Licence de dev](https://github.com/benabot/clisati/blob/dev/LICENSE) ·
[Issues](https://github.com/benabot/clisati/issues) ·
[Wiki EN](https://github.com/benabot/clisati/wiki/Home) ·
[Wiki FR](https://github.com/benabot/clisati/wiki/Accueil) ·
[Politique de sécurité](../SECURITY.md)

Pour une anomalie reproductible, demander la version (`clisati --version`),
le système, l’architecture, le canal d’installation et les étapes avec
résultat attendu et observé. Pour un raccourci, ajouter le terminal et les
touches pressées. Pour le corpus, demander le chapitre, l’exercice et la
langue. Une question d’usage ou une suggestion encore à préciser reste en
Discussion. Si une anomalie est confirmée, ouvrir une Issue et relier les
deux échanges. Pour une vulnérabilité, utiliser le canal privé documenté.
Demander des exemples expurgés et éviter les journaux complets et fichiers
de progression. Envisager un modèle d’issue si les mêmes informations
manquent régulièrement.

## Ordre de diffusion proposé

**J0** désigne le premier jour où la stable, le site et le parcours de
découverte, d’installation et de première séance sont validés dans les deux
langues. Réserver du temps pour répondre le jour même. Un problème bloquant
en installation ou en première séance suspend la vague suivante jusqu’à la
vérification d’une résolution.

| Fenêtre | Diffusion |
| --- | --- |
| J0 | Mastodon et LinkedIn, puis Charm si un canal de partage est confirmé. Les textes pointent vers la release stable. Le site peut servir d’entrée une fois le téléchargement vérifié. |
| J+1 à J+3 | Show HN si le mainteneur peut rédiger le texte et répondre. Vérifier si Clisati a déjà été montré avant toute nouvelle soumission. |
| J+3 à J+7 | Un fil Reddit à la fois. Priorité à r/commandline si le mainteneur le rédige lui-même. Privilégier le fil **Small Projects** de r/golang. r/tui est une option selon les règles affichées. Publier le journal LinuxFr.org dans cette fenêtre. |
| J+7 à J+14 | Lobsters si le compte et l’historique sont éligibles, avec l’angle technique et du temps pour répondre. |
| Après les premiers retours | Proposer Clisati aux listes éligibles une par une, avec une version dont l’installation publique est vérifiée. |

### Règles des communautés consultées

- **Show HN.** Présenter un projet personnel utilisable et facile à essayer, avec le préfixe requis. Le titre, la soumission et les commentaires sont rédigés de première main. HN proscrit les textes générés et demande d’éviter les sollicitations de votes ou de commentaires. [Show HN](https://news.ycombinator.com/showhn.html) · [Règles HN](https://news.ycombinator.com/newsguidelines.html)
- **r/commandline.** La consigne de modération exclut les titres et textes générés. Elle demande une pertinence directe, un lien sans raccourcisseur, une reconnaissance des règles et, si applicable, la déclaration de la part de code générée et la mention de logiciels proches. [Consignes de modération](https://www.reddit.com/r/commandline/comments/1t8pkj7/please_read_the_rules/)
- **r/golang.** Annoncer son rôle et l’objet du message, rester concis et éviter les emojis et les accroches marketing. Pour un petit projet avec peu d’usage externe démontré, privilégier **Small Projects**. Pour une demande de revue ou de retours techniques, déclarer l’usage d’outils de génération de code. [Guide des projets](https://www.reddit.com/r/golang/wiki/project_requirements/) · [Annonce des modérateurs](https://www.reddit.com/r/golang/comments/1lmvg4s/subreddit_policies_in_response_to_ai/)
- **r/tui.** Le public est pertinent pour la capture réelle. La page publique des règles consultée ne rendait pas leur texte. Vérifier les règles, le format et le flair depuis le compte avant de retenir ce canal. En cas de doute, rester sur Charm ou Show & Tell d’Awesome TUIs. [Règles du subreddit](https://www.reddit.com/r/tui/about/rules/)
- **Lobsters.** Accès sur invitation. Les comptes de moins de 70 jours ne peuvent pas soumettre d’autopromotion. Le site recommande moins d’un quart d’autopromotion sur les soumissions et commentaires de l’année. Pour une démo, choisir `show` et `education`. Pour une annonce de version, choisir `release`. [Règles](https://lobste.rs/about) · [Tags](https://lobste.rs/tags)
- **Charmbracelet.** Le site officiel oriente vers Discord pour discuter de projets en ligne de commande. Les règles du serveur et le canal de partage restent à vérifier une fois dans le serveur. Le dépôt `inspo` est archivé. [Charm](https://charm.land/) · [Discord](https://charm.land/chat/) · [Archive](https://github.com/charmbracelet/inspo)
- **Mastodon.** Vérifier les règles de l’instance effective, la langue du message et les limites des pièces jointes. Ajouter une description du média et rester sobre sur les hashtags. Les instances Mastodon GmbH demandent de signaler le contenu généré. Les deux variantes incluent cette mention pour une reprise telle quelle. [Règles Mastodon.social et Mastodon.online](https://help.joinmastodon.org/article/12-community-standards) · [Publication](https://docs.joinmastodon.org/user/posting/)
- **LinkedIn.** Publier depuis le profil du mainteneur, avec un retour sur l’apprentissage du terminal et un lien direct. Les règles écartent notamment le spam et les invitations promotionnelles non sollicitées. [Règles LinkedIn](https://www.linkedin.com/legal/professional-community-policies)
- **LinuxFr.org.** Préférer un journal de retour d’expérience sur le logiciel libre. Le site écarte les textes purement publicitaires. [Choisir un format](https://linuxfr.org/proposer-un-contenu) · [Modération](https://linuxfr.org/regles_de_moderation)
- **Awesome lists.** `awesome-cli-apps` a une rubrique **Command Line Learning**, demande plus de trois mois, plus de 20 étoiles, un outil sous licence libre facile à installer et documenté, et écarte les PR générées. Clisati comptait zéro étoile le 16 décembre. Après éligibilité, rédiger la PR de première main, avec une entrée à la fin de la rubrique et le modèle amont. Pour `awesome-tuis`, envisager **Miscellaneous**. Le dépôt GitHub a été créé le 7 juin 2026 et dépasse les six mois requis. Reste à vérifier les critères d’interactivité et de singularité face aux entrées proches. Le Show & Tell est aussi disponible. `awesome-go` reste en réserve, avec ses exigences de couverture publiée, d’ancienneté et de pertinence pour la communauté Go. [Awesome CLI Apps](https://github.com/agarrharr/awesome-cli-apps/blob/master/contributing.md) · [Awesome TUIs](https://github.com/rothgar/awesome-tuis/discussions/645) · [Awesome Go](https://github.com/avelino/awesome-go/blob/main/CONTRIBUTING.md)

## Textes pour la sortie

Les URL de release ci-dessous désignent la future stable. Vérifier la page
et ses fichiers publics avant utilisation. Les médias montrent la RC2 et
son interface en anglais. Les descriptions les identifient comme tels.
[Fiche médias](DEMONSTRATIONS.md) · [Commit public des médias](https://github.com/benabot/clisati/tree/ec74ba48b5cb5bd99b607452a622bb556a6cfc38/docs/assets/demo)

### Show HN et r/commandline — fiches pour rédaction personnelle

- **Show HN.** Préfixe `Show HN:`. Lien principal vers la release ou vers le site si son téléchargement est immédiat. Dans le commentaire de lancement, partir d’une difficulté rencontrée personnellement, décrire la correction textuelle et la capture de touches, puis donner une action à essayer. Pointer vers le GIF principal depuis la page liée.
- **r/commandline.** Titre et corps personnels. Situer l’exercice `pwd` ou un raccourci d’édition, puis dire ce que l’entraînement apporte au lecteur. Présenter son rôle et ajouter le lien direct d’installation, un GIF ou la capture du raccourci si le format le permet. Faire les déclarations requises sur le code et citer les outils voisins réellement identifiés.

### r/golang — fil Small Projects

> I maintain Clisati, a Go terminal trainer built with Bubble Tea. v1.0.0 is
> out for macOS and Linux. It ships 446 exercises in English and French.
>
> Command exercises compare the submitted text and explain the answer
> without starting a shell command. A separate mode captures compatible
> Bash and Zsh keystrokes as you press them. Lessons and progress are local,
> so practice works offline.
>
> Release and binaries: https://github.com/benabot/clisati/releases/tag/v1.0.0

### r/tui — sous réserve des règles du subreddit

**Titre** — Clisati v1.0.0 — practice Bash and Zsh shortcuts in the terminal

> I maintain Clisati, a terminal trainer for macOS and Linux. In keyboard
> practice, Clisati reads the shortcut your terminal sends and shows which
> keys it received. The attached recording is from RC2. The trainer also
> has command exercises with text feedback and local progress in English
> and French.
>
> Try the release: https://github.com/benabot/clisati/releases/tag/v1.0.0

Joindre [clisati-keyboard-shortcuts.gif](assets/demo/clisati-keyboard-shortcuts.gif)
ou [clisati-shortcut.png](assets/demo/clisati-shortcut.png). Dans le second
cas, remplacer « recording » par « screenshot ».

### Lobsters — présentation technique

**Titre** — Clisati, an offline trainer for shell commands and shortcuts

> I maintain Clisati, a terminal trainer written in Go. A session can ask
> you to type a command for a scenario or press a supported editing
> shortcut. The command path treats answers as text. The shortcut path
> reads the keys sent by the terminal, which is why terminal support
> matters. The exercises are embedded and progress stays on the device.
>
> v1.0.0, with binaries for macOS and Linux:
> https://github.com/benabot/clisati/releases/tag/v1.0.0

### Charmbracelet — partage Discord

> I built Clisati, an offline terminal trainer for macOS and Linux. Bubble
> Tea and Lip Gloss power the menus, exercises and feedback. There’s also a
> dedicated mode where you press the Bash or Zsh editing shortcut and see
> what the terminal sent.
>
> The attached RC2 clip shows a first session in English. v1.0.0 is out,
> and the lessons are available in English and French.
> https://github.com/benabot/clisati/releases/tag/v1.0.0

Joindre [clisati-demo.gif](assets/demo/clisati-demo.gif).

### Mastodon — EN

> Clisati v1.0.0 is out. Learn the terminal by doing: 446 exercises in
> English and French, across 13 chapters and 3 levels. Practice commands
> and Bash or Zsh shortcuts on macOS and Linux. Offline, no account, no
> telemetry. Answers are never executed.
>
> https://github.com/benabot/clisati/releases/tag/v1.0.0
>
> #OpenSource #Terminal
>
> Post drafted with AI assistance. Image from RC2.

### Mastodon — FR

> Clisati v1.0.0 est disponible. Entraînez-vous dans le terminal avec
> 446 exercices en français et en anglais, 13 chapitres et 3 niveaux.
> Commandes Unix et raccourcis Bash ou Zsh, hors ligne, sans compte ni
> télémétrie. Les commandes saisies en réponse ne sont jamais exécutées.
>
> https://github.com/benabot/clisati/releases/tag/v1.0.0
>
> #LogicielLibre #Terminal
>
> Texte rédigé avec l’aide d’une IA. Capture de la RC2.

Joindre [clisati-corrected-exercise.png](assets/demo/clisati-corrected-exercise.png).
Texte alternatif EN « Clisati terminal exercise showing a typed command,
the correction and its explanation. » FR « Exercice Clisati dans le
terminal. La commande saisie est affichée avec sa correction et son
explication. »

### LinkedIn — FR

> Je publie Clisati v1.0.0, un logiciel libre pour apprendre le terminal
> par la pratique.
>
> Une situation vous demande quelle commande utiliser. Vous tapez votre
> réponse, puis Clisati donne la correction et l’explication sans
> exécuter la commande. Dans une séance de raccourcis, vous appuyez
> directement sur les touches compatibles Bash ou Zsh.
>
> La version 1.0.0 propose 446 exercices en français et en anglais,
> répartis en 13 chapitres et trois niveaux. Elle fonctionne sur macOS
> et Linux, hors ligne après installation, sans compte ni télémétrie.
>
> Si vous formez des personnes au terminal, je serais curieux de savoir
> quelle commande ou quel raccourci vous leur faites pratiquer en premier.
>
> Télécharger Clisati : https://github.com/benabot/clisati/releases/tag/v1.0.0
>
> Capture issue de la RC2.

### LinkedIn — EN

> I’m releasing Clisati v1.0.0, an open-source trainer for learning the
> terminal by doing.
>
> Each exercise gives you a task, lets you type a command, and explains
> the answer without running it. You can also practice compatible Bash
> and Zsh shortcuts by pressing the actual keys.
>
> Clisati includes 446 exercises in English and French across 13 chapters
> and three levels. It runs on macOS and Linux, works offline after
> installation, and requires no account. There’s no telemetry.
>
> If you teach the terminal, what command or shortcut do you have people
> practice first?
>
> Download Clisati: https://github.com/benabot/clisati/releases/tag/v1.0.0
>
> Screenshot from RC2.

Choisir la langue principale du profil. Joindre
[clisati-progress.png](assets/demo/clisati-progress.png) avec pour texte
alternatif « Écran Clisati affichant la progression et l’historique des
séances » ou « Clisati screen showing progress and session history ».
Lier le [GIF de progression](assets/demo/clisati-learning-progress-short.gif)
si le format retenu le permet.

### LinuxFr.org — journal

**Titre** — Clisati 1.0.0, pratiquer les commandes Unix dans un terminal

> Je maintiens Clisati, un logiciel libre sous licence MIT pour macOS et
> Linux. L’idée est de répéter une petite tâche dans le terminal, par
> exemple retrouver la commande qui affiche le répertoire courant, et
> de comprendre sa réponse avant de passer à la suivante.
>
> Dans Clisati, la réponse reste du texte. Le programme la compare à la
> réponse attendue et affiche une explication, sans lancer la commande.
> Pour les raccourcis Bash et Zsh, on appuie sur les touches dans un
> terminal compatible. L’application montre la combinaison qu’elle a reçue.
>
> Les 13 chapitres réunissent 446 exercices en français et en anglais sur
> trois niveaux. Une fois installé, le programme fonctionne hors ligne
> et garde la progression sur la machine, sans compte ni télémétrie.
>
> Pour essayer sous GNU/Linux, choisissez l’archive de votre architecture
> sur [la page de la version 1.0.0](https://github.com/benabot/clisati/releases/tag/v1.0.0),
> puis suivez le [Wiki français](https://github.com/benabot/clisati/wiki/Accueil)
> pour démarrer une séance. Si votre terminal intercepte un raccourci,
> le nom du terminal et la combinaison concernée m’aideront à comprendre
> le retour.

### Awesome TUIs — entrée et description de PR

> - [Clisati](https://github.com/benabot/clisati) - Offline terminal trainer for Unix commands and Bash and Zsh shortcuts, with interactive exercises in English and French.

**Titre de PR** — Add Clisati to Miscellaneous

> Clisati is an interactive terminal application. It has command
> exercises with immediate feedback and a dedicated mode for practicing
> keystrokes. The release page provides macOS and Linux binaries, and the
> repository includes an English and French quick start.

Pour `awesome-cli-apps`, conserver comme matière factuelle l’apprentissage
par exercices, le corpus anglais et français, le hors-ligne et le lien
du dépôt. Rédiger l’entrée et la PR de première main après éligibilité.

## P7 — Retour d’expérience sur beabot.fr

Après `v1.0.0`, le blog accueille un article technique personnel destiné
aux lecteurs qui veulent comprendre la réalisation du projet. Les sujets
couvrent les compétences mobilisées, l’architecture, les difficultés et
solutions, la distribution multiplateforme, l’écoconception et
l’accessibilité, la méthode assistée par l’IA et le bilan critique.
Le site officiel présente le produit et l’installation. Le blog renverra
vers lui et les liens croisés seront posés à publication, avec l’URL réelle.
Le contenu apporte un éclairage complémentaire au site, aux README et au
Wiki. [Décision P7](DECISIONS.md#decision-p7-article-technique).

## Suivi du lancement

Le mainteneur relève les compteurs avant la première annonce, puis à J+1,
J+7, J+14 et J+30. Le tableau de suivi peut rester local, avec la date UTC
et les totaux ou tendances. Les commentaires, Discussions et Issues
fournissent les retours volontaires.

| Signal | Relevé | Action |
| --- | --- | --- |
| Téléchargements GitHub | Différence de `download_count` par fichier d’installation de la stable, par plateforme et architecture. Exclure les sommes de contrôle, signatures et sources automatiques du total. | Comparer les tendances et repérer un artefact peu utilisé. Les compteurs incluent les répétitions et l’automatisation. |
| Trafic du dépôt | Insights → Traffic, vues, visiteurs uniques sur la fenêtre disponible et référents visibles. Fenêtre glissante de 14 jours, accès avec droits de push. | Prélever à J+7 et J+14 pour conserver la fenêtre de lancement. Les vues GitHub mesurent la consultation du dépôt. |
| Installation | Compter les incidents distincts par version, architecture et canal, et marquer les doublons. | Examiner rapidement les blocages, relier les doublons à l’issue de référence et vérifier la résolution. |
| Première séance, satisfaction et retour | Demander si la première séance a été terminée, son utilité sur une échelle facultative de 1 à 5 et si la personne est revenue s’entraîner. | Consigner le nombre de réponses et les thèmes, avec la note médiane si elle apporte de l’information. Les réponses spontanées représentent les personnes qui répondent. |

Les étoiles restent un indicateur secondaire de visibilité. Aucun pixel,
UTM, identifiant utilisateur, collecte de progression ou télémétrie
applicative n’entre dans ce suivi. GoatCounter pourra compléter les
indicateurs par des statistiques agrégées du site uniquement (pages,
provenances, langues et clics utiles), après validation de la conformité
et du budget réseau. Ces statistiques ne mesurent pas les installations
ni les séances réelles. [Décision](DECISIONS.md#decision-p65-site-depot-independant).
[Compteurs des fichiers de release](https://docs.github.com/en/rest/releases/assets) ·
[Trafic GitHub](https://docs.github.com/en/repositories/viewing-activity-and-data-for-your-repository/viewing-traffic-to-a-repository)

## Validation attendue du mainteneur

Valider la description, les six Topics, le Social Preview et les trois
catégories de Discussions. Confirmer les comptes et les canaux retenus,
le temps disponible pour répondre et l’autorisation de communication
après P6.5.6. Relire les règles des communautés retenues au moment de
publier, en particulier celles accessibles après connexion.
