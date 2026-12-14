# Clisati — Audit différentiel final indépendant

**14 décembre 2026 · NO GO pour le tag `v1.0.0-rc.1` sur le SHA examiné.**

Rapport soumis à la revue du mainteneur. Aucune acceptation nouvelle ni autorisation de diffusion.

## 1. Décision

Deux corrections sont nécessaires **avant de pousser un tag**. Une valeur vide de
`--progress` peut faire effacer la progression par défaut ([FD-01](#fd-01)).
Le ZIP du module Go redistribue l’ancienne bannière WebP dont les droits
restent à établir ([FD-02](#fd-02)).
Les deux résultats ont été reproduits. Différer GitHub Releases ne protège
pas le canal Go une fois le tag public.

| Sévérité | Nombre | Décision |
| --- | ---: | --- |
| P0 | 0 | Aucune publication non autorisée, fuite de clé ou exécution privilégiée incontrôlée démontrée. |
| P1 | 2 | FD-01 et FD-02 à fermer avant le tag. |
| P2 | 4 | FD-03 et FD-04 à arbitrer avant la RC. FD-05 avant une nouvelle signature de snapshot. FD-06 avant diffusion du PKG. |
| P3 | 1 | FD-07, contrôle Homebrew facultatif en complément de la revue manuelle. |

Le décompte porte sur les constats de cette revue. Les corrections historiques,
les limites déjà acceptées et les étapes normales de qualification ne sont pas
comptées une seconde fois. **Maintenir le PKG parmi les objectifs de
`v1.0.0`**. La RC peut produire le paquet pour essai. La stable exige une
adaptation de l’inventaire et une validation du produit final.

[Décision PKG](#pkg) · [Preuves](#preuves) · [Conditions avant le tag](#conditions-rc)

## 2. Périmètre Git

- Dépôt public [benabot/clisati](https://github.com/benabot/clisati), ID `1261857314`.
  Base de l’[audit du 10 décembre](SECURITY_AUDIT.md) à
  `af762ba29089e291f39c1f5e0d1e91e2a3b02749`, avec le correctif reset alors local.
  L’objet de base seul précède ce correctif. S1 est inclus pour le retrouver.
- Sommet [7eda496e7048b69b67373b7351ce736c38ced155](https://github.com/benabot/clisati/commit/7eda496e7048b69b67373b7351ce736c38ced155).
  Même commit pour `audit/final-differential-review`, `dev`, `origin/dev` local et
  `dev` interrogée sur GitHub. Historique non superficiel, base ancêtre,
  43 commits, 202 fichiers, +23 607 / −1 314 lignes. Index et diff suivi
  initialement vides. Configuration locale non suivie et worktree documentaire
  indépendant laissés hors examen.
- Les lignes citées renvoient à ce sommet, avant les renvois documentaires de cet audit.
  Les plages suivantes excluent la borne gauche. Sauf indication contraire,
  les scripts Python de la CI se trouvent dans `.github/scripts/`, les
  workflows dans `.github/workflows/` et les scripts Apple shell dans `scripts/`.

| Plage | Changement examiné |
| --- | --- |
| `af762ba..317d1db`, puis `317d1db..c4f0135` | Reset S1, reconnaissance, ACL, stockage et état TUI S2. |
| `c4f0135..e03e9e2`, puis `e03e9e2..dc8a9c7` | Presse-papiers S3, cadrage des entrées et diagnostics S4. |
| `dc8a9c7..d2e9ca7`, `d2e9ca7..a445967`, puis `a445967..7a95d2a` | XDG, renommage, identité, données historiques et autonomie. |
| `7a95d2a..cae098d` | Gouvernance, MIT, notices, Go maintenu et preuves locales. |
| `cae098d..8fb7371` | Archives, CI, Snapshot, scanners, contrôles et attestations. |
| `8fb7371..37f5df9`, puis `37f5df9..1ef437e` | Apple local et distant, premiers canaux, garde privilégié. |
| `1ef437e..c832a94`, `c832a94..8e379fc`, `8e379fc..1f31318` | Homebrew et Go natifs, Installer et APFS, séparation des taps. |
| `1f31318..6f40eb5`, puis `6f40eb5..3478432` | Debian et optimisation CI déjà intégrées. |
| `3478432..7eda496` | 19 fichiers, +1 532 / −166. Workflow Release, gardes, publication, adaptation des consommateurs et des tests. |

## 3. Méthode et limites

Revue des changements, de leurs appelants et des contrôles de refus.
Investigations distinctes sur l’application, les contrats des actions
épinglées, Apple et les autres canaux. Consolidation par lecture des sources,
vérification des preuves distantes et essais isolés. QMD ne retrouvait pas
les passages récents. Les documents originaux du checkout ont servi de référence,
notamment la [spécification](SPEC.md#7-progression-et-donnees-heritees),
l’[architecture](ARCHITECTURE.md#règles-partagées-et-données), les
[décisions](DECISIONS.md#cycle-v1) et la [procédure](RELEASE.md#release-pipeline).

Le stockage suppose un répertoire local de confiance et un écrivain par fichier.
Les données sont synthétiques. Le modèle de distribution fait confiance au
mainteneur, au code revu du SHA autorisé, aux actions épinglées, aux runners
hébergés et aux services de signature. Les contrôles internes au commit ne
peuvent garantir l’intégrité d’un autre commit qui les aurait supprimés.

Aucun secret ou réglage personnel consulté. Aucune mutation distante, opération
Git d’intégration, signature Apple, notarisation, installation privilégiée ou
publication. Les identités Git des tests unitaires sont des fixtures temporaires.
Aucun essai physique, inventaire de machines personnelles ou campagne exhaustive
de terminaux. Les résultats d’un snapshot ou de doublures ne qualifient pas un tag.

## 4. Suivi historique

| ID | Conclusion et preuve au sommet |
| --- | --- |
| APP-01 | Corrigé dans le périmètre S2. Lecture compatible distincte de l’autorisation. `internal/progress/progress.go:119-178` recalcule sur l’observation reconnue, contrôle les compteurs et valide avant publication. `internal/app/preferences.go:62-120,161-180` sépare les préférences et refuse un objet générique. Tests CLI/TUI dans les deux `recording_test.go`. L’absence du test de bout en bout sur l’ancienne base a été acceptée. |
| RST-01 | Corrigé pour les formes visées. `internal/progress/reset.go:22-61` et `internal/storage` imposent les cinq champs v1, les deux compteurs, les types, les clés uniques et les bornes. Un fichier reproduisant exactement le format reste reconnaissable. FD-01 concerne la sélection en amont. |
| APP-04 et RST-02 | Réduits, résidu accepté en S2. `internal/storage/replace_unix.go:84-175` et `file_unix.go:327-369` revérifient identité, parent, octets et collision. Création exclusive. Pour un nom existant, contrôle et `renameat` ou `unlinkat` restent distincts. Aucune nouvelle hypothèse de verrouillage. |
| S2-ACL-01 | Corrigé par refus prudent. `internal/storage/acl_netbsd.go:17-33` exige FFS et deux réponses explicites sans ACL. Les réponses simulées ne qualifient pas NetBSD en natif. |
| S2-TUI-01 et S2-TUI-02 | Corrigés. Suspension des soumissions et du départ en capture après écriture incertaine, langue appliquée dès publication confirmée avec avertissement. `internal/tui/tui.go:624-655`, `internal/tui/session.go:69`, `internal/tui/preferences.go:123-134,188-193`. |
| APP-02 | Corrigé. Collage externe désactivé sur réponse, filtres et listes, y compris après reconstruction. `internal/tui/tui.go:256-284`, `internal/tui/preferences.go:36`. Sentinelles silencieuses sous PTY. Dépendance indirecte déjà acceptée. |
| APP-03 | Bornes de stockage S2 et limites de saisie S4 maintenues. FD-04 précise une lacune de consommation de deux trames valides. |
| APP-05 | Corrigé sur les flux examinés. Contrôles et séparateurs dynamiques échappés, refus de complétion anticipé et diagnostics de catégorie. `internal/i18n/terminal_text.go:13-38`, `internal/app/cli_localization.go:103-112`, `internal/app/input_diagnostics_test.go:51-99`. |
| APP-06 | Bases absolues, repli HOME, coexistence, droits privés et conservation sur place corrigés dans le périmètre accepté. FD-03 traite un chemin absolu atypique distinct. |
| S2-PORT-01 | Réserve maintenue. Les essais natifs sur les quatre cibles couvrent les volumes testés. Les BSD restent expérimentaux. La primitive Darwin dépréciée refuse en cas d’incertitude. Voir la [matrice](COMPATIBILITY.md#portabilité-du-stockage-sécurisé). |

Sources historiques confrontées aux tests et aux décisions du 10 décembre —
[S1](PROGRESS_RESET_SAFETY.md), [S2](STORAGE_WRITE_SAFETY.md#complément-après-revue-indépendante),
[S3](CLIPBOARD_SAFETY.md), [S4](INPUT_DIAGNOSTICS_SAFETY.md),
[transition Clisati](CLISATI_TRANSITION.md#compatibilite-p432).

## 5. Constats classés

<a id="fd-01"></a>

### FD-01 · P1 · Une valeur vide désigne la progression par défaut

**Hérité, reproduit, ouvert.** `internal/app/root.go:99,268-286,603-609`,
`internal/app/cli_localization.go:179-206`. La valeur initiale et une chaîne
explicitement vide arrivent toutes deux comme `""`. Le sélecteur ne consulte pas
la présence du drapeau. Le comportement préexistait à `af762ba` (`root.go:95,270,605-609`).
La transition permet aussi de sélectionner le seul dossier historique.

Dans un HOME et un XDG temporaires, créer un historique v1 par une première
réponse `pwd` à `train 00-premiers-pas`. Sur des copies indépendantes,
tester `reset --yes --progress=` et `reset --yes --progress ""`, puis
placer le drapeau avant la sous-commande. **Code 0 et disparition de
l’historique actif dans 12 cas sur 12** sur le binaire macOS ARM64 attesté
du Snapshot 44. Deux syntaxes × deux positions × trois configurations
(`clisati/` seul, `cli-drill/` seul, ou les deux avec priorité à `clisati/`).
En coexistence, le fichier historique reste intact. Quatre essais avec
`clisati/` vide et `cli-drill/` peuplé confirment ce choix de dossier.
Un chemin explicite absent laisse la progression par défaut intacte.
Sans `--yes`, refus et conservation.

Un script qui passe une variable vide peut perdre tout l’historique actif
alors qu’il vise un autre fichier. Aucun concurrent ni JSON malformé requis.
Le dommage se limite à la progression accessible au compte, avec confirmation
explicite de la commande. Cette erreur de destination justifie P1.

**Fermeture** — distinguer drapeau absent et drapeau fourni vide avec
`Flags().Changed("progress")` ou l’équivalent avant choix de la cible.
Refuser la valeur vide en EN/FR sur les parcours utilisant cette option,
sans modifier les sémantiques d’absence et de chemin relatif valide.
Tester les deux syntaxes, avant et après la sous-commande, les deux dossiers
et leur coexistence. Exiger code non nul, mêmes octets et inodes pour
progression, préférences et voisin. Conserver les tests de reset valide.

<a id="fd-02"></a>

### FD-02 · P1 · Le ZIP du module Go contient le WebP exclu

**Réserve historique, canal nouvellement démontré, ouvert.**
`.gitattributes:1`, `THIRD_PARTY_NOTICES.md:122-127`,
`.github/scripts/release_ci.py:28-61`, `docs/RELEASE.md:2994-3002`.
L’exigence d’exclusion s’applique aussi aux sources. Le fichier est suivi sous
le module racine. Git et les deux exports GitHub du SHA l’excluent. Le
[code Go de ReadZip et ensureGitAttributes](https://go.dev/src/cmd/go/internal/modfetch/codehost/git.go#L919)
neutralise `export-ignore` dans le cache VCS. Confirmé également dans les
sources locales de Go 1.27.5, `cmd/go/internal/modfetch/codehost/git.go:919,939-947`.

Résolution locale du SHA complet par Go 1.27.5, cache vide, transport Git
limité à une redirection `file://` sur ce dépôt. Le ZIP de
`v0.0.0-20261214214821-7eda496e7048` contient
`docs/assets/cli-drill-hero.webp`, **40 268 octets**, SHA-256
`fc0c9eef0590a7816364089faa86201799a718c79c9d8c7fc61733b56298b5d1`,
identique au fichier suivi. Aucune hypothèse sur le contenu déjà mis en cache
par un proxy public. L’inclusion est démontrée pour la résolution Git directe.
Le push peut rendre la version accessible avant les contrôles de publication.

**Fermeture** — retirer le fichier de l’arbre candidat par commit ordinaire,
préserver l’historique et documenter la décision du mainteneur sur les droits
et l’accès public aux anciennes révisions. Vérifier avant tag l’absence du
chemin dans l’arbre, les deux exports et le ZIP Go régénéré sur le nouveau
SHA. Refaire le contrôle sur le proxy après le push autorisé. Établir des
droits ne modifie pas à lui seul la consigne d’exclusion.

### FD-03 · P2 · Base XDG avec lien suivi de `..`

**Hérité, reproduit, à arbitrer.** `internal/xdg/xdg.go:24-35` et
`internal/app/root.go:199-205,603-609`. Dans une arborescence temporaire,
`base/link` pointe sur `base/real/sub`. Placer une progression v1 sous
`base/clisati` et une autre sous `base/real/clisati`. Le système résout
`XDG_DATA_HOME=…/base/link/..` vers `base/real`, confirmé par identité de fichier.
`filepath.Join` simplifie d’abord le chemin. `reset --yes` a supprimé la
première progression et préservé la seconde. Même résultat sur le binaire
ARM64 du Snapshot 44 avec `HOME=…/base/link/..`, sans XDG_DATA_HOME et avec
les progressions sous `.local/share`. Dans les deux essais témoins, le même
chemin complet passé à `--progress` a bien suivi la résolution du système.

Erreur réelle de destination, possible aussi à l’enregistrement. La base
doit porter littéralement cette composition atypique et une autre cible
reconnue doit exister pour subir la suppression. Aucune course.
Préserver la résolution système jusqu’au
parent avec des suffixes constants ou refuser les bases ambiguës avant tout
accès. Couvrir les deux bases, préférences, coexistence et chemin explicite
témoin (`internal/storage/file_unix_test.go:371-393`). À traiter de préférence
avec FD-01. Toute conservation de cette limite appelle une décision explicite.

### FD-04 · P2 · La seconde trame de collage peut compter comme réponse

**Introduit en S4, reproduit, à arbitrer.** `internal/app/training_input.go:51-69`,
`training_session.go:125-142,173-204`, `internal/app/input_diagnostics_test.go:17-48`.
Par entrée standard synthétique sur le premier exercice, une trame contenant
`alpha\npwd\n` est rejetée. Préfixer cette trame par une trame complète
contenant `a`, sans saut de ligne entre les deux, puis terminer la ligne.
Chaque trame est délimitée par `ESC[200~` et `ESC[201~`.

Le test `!framed` empêche la seconde ouverture. Son premier LF termine le
refus et la ligne interne `pwd` produit **1/1 enregistré**. Résultat confirmé
sur le build local et le binaire ARM64 attesté du Snapshot 44. Une action de bilan
pourrait aussi être reconnue par le lecteur partagé. Seule la réponse a été
reproduite. Aucun shell lancé. Portée limitée à un flux CLI qui fournit deux
trames correctement délimitées, hors des [limites acceptées](INPUT_DIAGNOSTICS_SAFETY.md#limites-et-alternatives).

Séparer le rejet de la ligne du suivi du cadre actif. Reconnaître chaque
nouvelle ouverture et réarmer le délai. Tester cadres adjacents, fragmentés,
incomplets et bilan, zéro tentative, puis saisie suivante intacte.

### FD-05 · P2 · Une nouvelle signature de snapshot produirait encore un PKG sans garde

**Historique, confirmé par lecture, exposition conditionnelle.**
`scripts/apple-package.sh:33-40,63-72`, `scripts/apple-payload.py:34-66,99-102`,
`.github/workflows/apple-distribution.yml:134-144,220-231,276-304`.
Pour un snapshot signé, `guarded=$recipe` vaut faux. L’inspecteur accepte alors
le format historique sans script. Une nouvelle campagne privée sur `dev`
pourrait donc produire et attester un paquet installable avec les mêmes
destinations et identifiant, sans refus Clisati des collisions ou downgrades.
Cela exige une signature expressément activée puis une installation.
Aucun incident démontré. Les tags RC et stable incluent le garde.

Garder la signature des snapshots inactive pendant la campagne. Avant de
la réutiliser, exiger le garde sur tout nouveau paquet signé ou omettre ce
paquet. Réserver la lecture sans garde aux preuves historiques identifiées.
Tester le refus du nouveau format non gardé, même en version `0.0.0`.

### FD-06 · P2 · Le canal PKG reste à qualifier et à ouvrir

**À vérifier sur le produit, exclusion publique confirmée.**
`.github/scripts/release_ci.py:73-75,102-128`, `release_publish.py:56-68,116-121`,
`.github/workflows/release.yml:362-404`. Les deux assemblages synthétiques
produisent sept fichiers publics et huit sujets. Même avec un tag stable,
ajouter le PKG à la main échoue au contrôle local et à l’inventaire distant
simulé. La qualification native actuelle n’installe pas le paquet.
C’est une limite voulue pour la RC, qui empêche aussi une diffusion stable
sans modification. Les critères de levée propres à ce canal figurent en section 10.

### FD-07 · P3 · La cohérence du run Homebrew repose sur la revue manuelle

**Durcissement facultatif, scénario plausible.** `scripts/homebrew-cask.py:39-106`,
`docs/RELEASE.md:2542-2546,2583-2608`. Deux runs du même tag et SHA pourraient
produire des archives signées différentes. Le générateur vérifie chaque preuve
et accepte le nom de workflow fourni. Le découpage par OS intervient avant
sa vérification et il ne compare pas l’invocation commune. Un mélange exigerait
une erreur de sélection des fichiers et des sommes malgré la procédure manuelle.
Aucun mélange observé. Comparer le manifeste attesté et les quatre sujets au
run approuvé avant filtrage. En option, tester le refus de deux invocations
différentes sans automatiser le push du tap.

## 6. Application et dépendances

Le diff `cmd/`, `internal/`, `data/` couvre 112 fichiers. Dernière modification
Go de ce périmètre à `14f54b4`. `cmd/clisati/main.go:15-38` fournit le corpus de
`data/defaults.go:8-17`. Les trois YAML modifiés changent les références au nom
et des exemples, sans changement des identifiants. Les réponses sont comparées
par `internal/exercise/exercise.go:45-67`. Aucun retour du scanner de dotfiles,
des YAML personnels, de la détection des outils enseignés, d’une exécution de
réponse, de télémétrie, de serveur ou de compte identifié. Les modules tiers
restent un choix pédagogique. TTY et capacités du terminal conditionnent la TUI
et la capture. L’entraînement textuel fonctionne avec un PATH vide.

- Limites de 16 Mio pour la progression, 64 Kio pour les préférences,
  1 024 runes et 2 048 octets pour la réponse, 128 et 256 pour le filtre.
  Le garde Unix précède Bubble Tea. La capture ignore les collages et borne
  les séquences. `internal/app/capture_terminal_unix.go:22-99` restaure le mode
  et traite les signaux. `internal/tui/paste_input_unix.go:16-40` arrête la
  lecture avant restitution du descripteur. Un signal non traitable, un terminal
  sans cadrage ou un marqueur littéral restent hors garantie.
- `XDG_DATA_HOME` absolu, sinon `HOME` absolu et `.local/share`. Préférence à
  `clisati/`, maintien de `cli-drill/` s’il est seul, avertissement en coexistence,
  refus de l’alias physique commun. Aucun déplacement de données. Parent créé
  avec demande de mode `0700`, nouveaux fichiers `0600`. Pas de suivi du lien
  final, ni de mutation d’une cible multilien. Contrôle du temporaire, du mode,
  du propriétaire, du groupe et des ACL au remplacement. Les attributs étendus
  ne sont pas généralement recopiés. Le contenu est synchronisé avant renommage,
  sans garantie de persistance du répertoire après panne.
- `go.mod:1-36` change le module, relève le minimum de 1.23.0 à 1.26.0 et
  reclasse `atotto/clipboard` indirect via Bubbles. Aucune version de dépendance
  modifiée, `go.sum` identique. Huit dépendances directes, 40 modules listés
  avec la racine, 23 tiers dans chaque binaire. Les imports transitifs
  `os/exec`, `net`, OSC52 et clipboard existent. Les jobs Linux observent des
  recherches PATH X11/Wayland, sans exécution des auxiliaires. Les tests hors
  ligne et sentinelles complètent la lecture des appelants.
- La [politique Go](https://go.dev/doc/devel/release) et la
  [matrice](COMPATIBILITY.md#go-et-binaires) distinguent plancher, CI
  1.26.12/1.27.5 et production 1.27.5. Recontrôler le correctif maintenu au
  moment de la campagne. Aucun changement de dépendance pendant l’audit.

## 7. Du déclenchement au lot final

| Frontière | Contrôle effectif dans `.github/workflows/release.yml` |
| --- | --- |
| Déclenchement et build, lignes 3–88 | Push de tag `v*` ou lancement manuel. Dépôt, ID, type et protection requis. Checkout complet par SHA sans persistance des identifiants. Garde avant outils puis nouveau contrôle lors de l’export Apple. GoReleaser sans publication. Quatre archives et une copie des deux entrées macOS du même build. |
| Linux, lignes 90–207 | Matrice native ARM64 et AMD64. Contrôle du manifeste et de chaque binaire. Le constructeur Debian attend les deux réussites. Les jobs natifs suivants recontrôlent les deux manifestes et les octets avant dpkg. |
| Apple, lignes 209–334 | La signature dépend du build et peut commencer en parallèle de Linux. Pour limiter le coût d’un échec, attendre les résultats Linux avant approbation si possible. Deux jobs macOS distincts reprennent le lot signé. |
| Assemblage, lignes 336–372 | Toutes les dépendances natives doivent réussir. Nouvel examen du tag et des deux exports GitHub, puis assemblage des seuls octets qualifiés. |
| Attestation et publication, lignes 374–427 | Vérification des huit sommes, attestation puis approbation de publication du lot de sept fichiers. Un échec ou une signature ignorée empêche la publication normale. |

`release_guard.py:27-46,71-121` vérifie le dépôt officiel non forké,
`github-hosted`, l’événement, la ref protégée, le nom, le chemin du workflow
et son SHA. Format strict stable ou `-rc.1` à `-rc.998`. Pour un push, création
seule, aucun déplacement forcé ou effacement. `after` doit correspondre au
commit ou à l’objet tag. Le garde refuse un checkout sale et récupère la ref
depuis l’URL officielle. Objet local et distant, commits résolus, HEAD et SHA
doivent concorder. Pour la stable, le sommet de `main` est relu. Pour la RC,
le choix de `dev` ou de la stabilisation validée et les neuf checks incombent
au mainteneur. Le script ne consulte pas leur statut.

`.goreleaser.yaml:1-52` fixe CGO à zéro, `-trimpath`, VCS, mode readonly,
AMD64 v1 et ARM64 v8.0. `snapshot.py:38-136` exige les quatre noms, les
empreintes, les quatre membres réguliers par tar, leurs modes et les noms
de propriétaire et groupe, ainsi que les documents identiques. Extraction du
seul exécutable vers un nom fixe. Inspection ELF statique ou Mach-O, cible,
Go, paquet, options, révision, `vcs.modified=false`, modules et absence de
remplacement. La version injectée est contrôlée par exécution native
(`qualify.py:41-69,106-147,199-233`). Aucun binaire snapshot n’est sélectionné
par le flux de tag.

### Outils téléchargés

Les six références `uses:` des cinq workflows sont des SHA complets et
correspondent aux tags amont interrogés le 14 décembre. Checkout 7.0.1,
setup-go 7.1.0, upload-artifact 7.0.2, download-artifact 8.0.2, attest 4.2.2
et goreleaser-action 7.3.0. Cette dernière sert au Snapshot ordinaire.
La release contrôle directement GoReleaser OSS 2.20.6 avant extraction
(`apple_ci.py:28-49`) et nFPM 2.49.2 avant lecture du membre `nfpm`
(`release.yml:156-166`). Les empreintes Linux x86-64 correspondent aux
métadonnées des releases [GoReleaser](https://github.com/goreleaser/goreleaser/releases/tag/v2.20.6)
et [nFPM](https://github.com/goreleaser/nfpm/releases/tag/v2.49.2).
Le [contrôle Sigstore antérieur](RELEASE.md#architecture-du-workflow)
de GoReleaser n’a pas été rejoué. Le certificat intermédiaire G2 téléchargé
depuis Apple correspond à `apple_ci.py:20`.

La CI installe ses quatre analyseurs Go à version précise
(`ci.yml:76-99`). Les images, outils système, Python, `gh`, ShellCheck et
les éventuels paquets Ubuntu restent mobiles. Les SHA des actions ne figent
pas ces contenus. Relever leurs versions et conserver les résultats du run.

## 8. Autorisations, permissions et secrets

**État GitHub observé en lecture le 14 décembre.** Les trois règles sont actives.
[Branches](https://github.com/benabot/clisati/rules/29276561) — suppression et
force push interdits sur `dev` et `main`, neuf contextes GitHub Actions requis,
sans exception listée. [Tags](https://github.com/benabot/clisati/rules/29276628)
— mises à jour et suppressions de `refs/tags/v*` interdites sans exception listée.
[Création](https://github.com/benabot/clisati/rules/29276729) — restriction
distincte, exception du rôle administrateur. Les règles sur les tags ne
garantissent pas l’immutabilité des assets.

L’API des environnements liste uniquement `apple-signing`. Un reviewer
requis, auto-approbation possible, contournement administrateur désactivé,
seule règle de déploiement de type branche pour `dev`. **Créer et protéger
`github-release` avant tout tag**, puis ajouter la règle de type tag exact
pour la campagne dans chacun des deux environnements. Garder la branche
`dev` sur Apple uniquement. Les [protections GitHub](https://docs.github.com/en/actions/reference/workflows-and-actions/deployments-and-environments)
permettent ce réglage sur le dépôt public. L’approbation par une autre personne
demande un reviewer disponible distinct de l’initiateur si l’auto-approbation
est interdite. Deux décisions de déploiement sont requises. Elles ne prouvent
pas à elles seules la présence de deux personnes différentes.

- Permissions vides par défaut. Construction, inspection et signature avec
  `contents: read`. Seul `attest` reçoit OIDC et écriture des attestations,
  sans checkout. Seul `publish` reçoit `contents: write` et lecture des
  attestations. Le jeton GitHub et l’accord de publication sont injectés
  dans l’étape finale. Les sous-processus de celle-ci héritent de son
  environnement. Aucun droit d’écriture dans un tap n’est requis.
- Les contrôles SEC-01 à SEC-07 se retrouvent dans le nettoyage, les entrées
  authentifiées, les gardes et l’inspection du produit. Le job de tag exige
  tentative 1, mode `sign`, SHA approuvé au dépôt et confirmé dans
  `apple-signing`. Le job attend l’approbation avant ses étapes.
  `apple_ci.py:71-81,130-155` recontrôle aussi la ref avant les clés et avant
  notarisation. Les approbations Apple ciblent un SHA. Le choix du tag et du
  run précis dépend aussi de la règle de déploiement et du reviewer.
- `apple_runner.py:12-104,107-148` retire les valeurs privées de
  l’environnement avant les outils, crée les fichiers en exclusivité sous
  umask `077`, restreint les imports et vérifie les identités. Deux PKCS#12
  et mots de passe distincts pour signer, p8 à l’étape suivante. Sorties
  sensibles de `security` capturées. Nettoyage indépendant, restauration de
  la liste de trousseaux, `finally`, piège EXIT et étape `always()`.
  Les arguments de `security` peuvent être visibles localement. Un arrêt
  brutal reste possible. L’isolation du runner jetable est essentielle.
  Les répertoires envoyés excluent clés, trousseau et journaux Apple bruts.
  Aucune conclusion sur les valeurs des secrets ni sur des logs futurs.
- Les scripts et actions du SHA tagué appartiennent à la frontière de confiance.
  Un job approuvé peut employer ce qu’il reçoit. Vérifier tout workflow
  demandant ces environnements avant d’autoriser le SHA. Les refs et chemins
  sont transmis par variables et arguments cités, avec validation stricte du
  tag avant ses usages sensibles. Aucun chemin direct de publication par push
  de branche trouvé dans ce code. La portée de la clé Developer a été
  [acceptée pour la campagne historique](RELEASE.md#fermeture-de-la-campagne-et-prochaines-qualifications).
  Retirer un secret GitHub ne révoque pas la clé Apple.

## 9. Provenance et publication

Les consommateurs demandent les ID du même run, avec noms de transfert
suffixés par tentative et `digest-mismatch: error`. Un [ID unique](https://github.com/actions/download-artifact/blob/9000827ccba6bdab643e8b6fd33ac0654aef8333/src/download-artifact.ts#L185-L242)
donne le contenu directement sous le chemin demandé. La comparaison de
transport dépend du digest fourni par GitHub et intervient après extraction.
Les producteurs de ZIP Actions sont donc de confiance. Les contrôles internes
restent nécessaires. Pour les trois entrées, l’assemblage reprend les empreintes
des manifestes GoReleaser et Debian et l’empreinte Apple incluant tickets et
sommes. Il recalcule les digests après copie. La [racine commune du transfert](https://github.com/actions/upload-artifact/blob/cf430e030ddbb5b0abf93d22962f4752f3646cd9/src/shared/search.ts#L125-L157)
conserve les deux dossiers et `subjects.txt`.

| Objet | Contenu exact |
| --- | --- |
| `release-assets/checksums.txt` | Six lignes SHA-256 triées. Deux archives Linux qualifiées, deux archives macOS définitives et deux paquets Debian. |
| `qualification-only/` | Le PKG universel après agrafage, digest comparé au producteur. |
| `subjects.txt` | Les six fichiers, le manifeste public et le PKG. Le job atteste les huit sujets après vérification de ce fichier et des huit digests. Le fichier des sujets n’est pas lui-même un neuvième sujet. |

`release_publish.py:26-53,106-121` vérifie via [gh](https://cli.github.com/manual/gh_attestation_verify)
les **sept** fichiers publics. Dépôt et ID, workflow, tag, SHA source et
signataire, runner hébergé, URI du run, nom unique et SHA-256. La tentative
peut être toute tentative positive de ce run. Les sorties et digests permettent
de reprendre un producteur déjà réussi. La vérification ne requiert ni la
même tentative pour chaque preuve ni une attestation unique commune. Relever
les tentatives contributrices et comparer les huit sujets ensemble, PKG inclus.

Le triplet exact `<tag> <SHA complet> github` lie l’accord à la version et au
canal. Un essai avec résolution Git simulée l’a validé deux fois à l’identique.
Il ne s’agit pas d’un jeton à usage unique. La seconde lecture utilise la valeur
injectée dans le processus. La fixture de révocation simule une erreur du
rappel, sans prouver une révocation à chaud. Conserver le secret au seul niveau
de l’environnement, approuver le run identifié, annuler en cas de retrait
et enlever les autorisations après usage, même en échec. La concurrence est
sérialisée par ref et, pour la signature, par groupe Apple partagé.

`release_publish.py:71-103` pagine, refuse les doublons, crée ou reprend un
brouillon du même tag, statut, nom et corps incluant SHA, run et empreinte.
Il compare nom, unicité, état `uploaded`, taille et digest, puis ajoute
seulement les manquants, sans remplacement. Il revérifie l’accord, le brouillon
et l’inventaire complet avant PATCH et contrôle ensuite réponse et fichiers.
RC en Pre-release avec `make_latest=false`, stable avec `make_latest=true`
([API](https://docs.github.com/en/rest/releases/releases#update-a-release)).
Vérifier effectivement Latest après publication. Aucun verrou atomique ne
couvre le dernier contrôle et le PATCH face à un autre éditeur autorisé.

Après interruption, comparer l’état distant avant toute reprise. Le mainteneur
doit examiner tout fichier divergent ou incomplet du brouillon. Reprendre
seulement les jobs aval utiles avec les mêmes preuves disponibles. Une release
publique ne doit pas être réécrite, y compris si le dernier contrôle échoue.
Le job de signature refuse une tentative suivante. Vérifier la disponibilité
d’un nouveau lancement autorisé sur le même tag. `main` au relevé ne contient
pas `release.yml` et sa résolution via l’API du workflow a renvoyé 404.
Ne pas compter sur [workflow_dispatch](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#workflow_dispatch)
pour la première RC. Si la reprise sûre est impossible, nouvelle candidate
autorisée, sans déplacement du tag.

<a id="pkg"></a>

## 10. Apple et décision PKG

**Conserver l’objectif PKG pour v1.0.0.** Trois états à distinguer.

| État | Condition probante | Situation au 14 décembre |
| --- | --- | --- |
| Produit pour qualification | Octets du tag signés, notarisés, agrafés, transférés et attestés. | Mécanisme présent. Aucun PKG candidat produit. |
| Qualifié | Même empreinte installée sur démarrage propre, contrôles et parcours utilisateur réussis. | Essais historiques partiels. Il manque le produit réel. |
| Autorisé à la diffusion | Inventaire public modifié, SHA revalidé, tag stable autorisé et contrôles sur ses propres octets. | Impossible avec l’inventaire actuel, y compris pour une stable. |

### Produit et installation privilégiée

- `scripts/apple-prepare.sh:23-103`, `apple-verify.sh:7-59` et
  `apple-package.sh:33-88` partent des entrées Go contrôlées. Signature
  Developer ID Application des exécutables arm64 et x86_64, assemblage
  universel par lipo et signature du résultat. Identité, équipe, horodatage,
  runtime renforcé et absence d’entitlements attendus. Signature horodatée
  du PKG avec Developer ID Installer distinct. Contrôle du certificat feuille
  et de la chaîne. Un seul composant, arborescence et BOM contrôlés,
  root:wheel, huit chemins, documentation et exécutable comparés. Le contrôle
  des scripts vérifie le garde et la version pour les tags
  (`scripts/apple-payload.py:34-102`). Exception snapshot en FD-05.
- `scripts/apple-notarize.sh:39-157` soumet un ZIP pour les exécutables
  individuels et le PKG signé. Pour chaque soumission, rapprocher UUID,
  statut Accepted, absence de problèmes, empreinte soumise, chemins et
  CDHash par architecture. Les tar.gz finaux réemballent les exécutables
  contrôlés. Seul le PKG reçoit le ticket agrafé. Son SHA-256 final est
  distinct de celui soumis. Voir les [consignes Apple](https://developer.apple.com/documentation/xcode/packaging-mac-software-for-distribution)
  et le [contrôle de signature Installer](https://developer.apple.com/documentation/security/resolving-common-notarization-issues).
- `.github/scripts/apple_ci.py:158-208` contrôle les identités, les tickets,
  les métadonnées des deux tranches et les exécutables natifs. Il emploie
  `codesign --check-notarization`, `stapler validate` et l’évaluation
  `spctl` de type install sans cache. La preuve porte sur les fichiers et
  l’exécution après extraction. Aucun passage par Installer dans ce job.
- `scripts/apple-preinstall.sh:15-159` contrôle les ancêtres du montage,
  la gestion des propriétaires, le périphérique, les chemins jusqu’aux reçus
  et au payload, les modes, ACL, liens et types. Exception étroite pour
  l’alias système de `/var`. Refus des fichiers sans propriétaire reconnu,
  d’un reçu incomplet ou de mauvaise destination et des versions inférieures.
  Le BOM lie taille et CRC des fichiers installés dans un préfixe de confiance.
  Le CRC sert à détecter une modification locale. L’authenticité vient de
  la signature et de la provenance. Le script ne verrouille pas le volume
  jusqu’à la fin des écritures d’Installer. Conserver le préfixe de confiance.
  Versions numériques attendues pour RC1, stable et RC1 du correctif suivant
  dans cet ordre — `1.0.1`, `1.0.999`, `1.0.1001`.

### Portée des preuves natives

Le [snapshot Apple signé](https://github.com/benabot/clisati/actions/runs/49003911630)
à `1552d65` et son [attestation](https://github.com/benabot/clisati/attestations/80323333)
précèdent le garde. Les [essais sur le volume de démarrage](https://github.com/benabot/clisati/actions/runs/49257576546)
ont correctement refusé `/usr/local/bin` en 0775, propriétaire 501:80.
Les deux [jobs APFS](https://github.com/benabot/clisati/actions/runs/49279931834)
à `c91b309` confirment **27/27 ARM64 et 27/27 Intel** sur macOS 15.8.3
(24H241). Cinq paquets de recette non signés avec garde et le paquet
historique signé, sur volume isolé. Preuve conservée sans rejouer la
campagne. [Décision P5.3b.4](DECISIONS.md#decision-p53b4-apfs) et
`docs/RELEASE.md:2092-2113,2154-2198`.

### Récupération et essai de la RC

1. Dans les sept jours, relever dans le run officiel approuvé le tag, le
   SHA, les tentatives, les ID et les digests des transferts. Télécharger
   par ID avec accès authentifié `qualified-release-<tentative>` et
   `tagged-apple-final-1`. Contrôler dépôt, SHA, job producteur et digest
   SHA-256 du ZIP obtenu avant extraction. Pour le premier, exiger les
   neuf fichiers prévus en section 9. Refuser doublons, liens, chemins
   absolus et traversées. Utiliser un répertoire neuf et privé.
2. Comparer le SHA-256 de `qualification-only/clisati_${tag}_darwin_universal.pkg`
   à la copie Apple, à ses sommes, à `subjects.txt`, au résumé du job et au
   sujet signé. Le manifeste public ne couvre pas ce paquet. Vérification
   prévue pour le tag avec les valeurs du run autorisé, sans exécution ici.

   ```sh
   gh attestation verify "$pkg" --repo benabot/clisati --deny-self-hosted-runners \
     --signer-workflow benabot/clisati/.github/workflows/release.yml \
     --source-ref "refs/tags/$tag" --source-digest "$sha" --signer-digest "$sha" --format json
   ```

   Exiger dans le même résultat vérifié l’ID dépôt `1261857314`, le
   `runInvocationURI` exact du job d’attestation, le nom sans ambiguïté et
   le digest du paquet parmi les huit sujets. Conserver le bundle vérifiable,
   les tickets expurgés, les empreintes, les URL et les octets avant expiration.
   Un artefact de qualification sur un dépôt public n’est pas confidentiel.
3. Réserver après vérification de disponibilité une machine jetable ou VM
   macOS récente appropriée par architecture. Aucun hôte propre confirmé
   pendant cet audit. Vérifier le volume de démarrage, les droits et reçus
   avant l’essai. Ne pas assouplir le garde ou les permissions pour réussir.
   Obtenir le fichier par navigateur, conserver la quarantaine et relever
   sa propagation du ZIP au PKG. Si elle est absente, tracer cette lacune
   et compléter sur un téléchargement normal du même fichier. Distinguer
   toute simulation. Vérifier Gatekeeper et l’ouverture usuelle sans dérogation.
4. Confirmer les deux architectures dans Distribution et `minos 13.0`
   avec les contrôles de `installation_pkg_reference.py:73-101` en complément
   du job natif. Contrôler l’installation positive sur `/`, le reçu
   `io.github.benabot.clisati`, le BOM, les modes, les octets et le premier
   entraînement hors ligne avec données synthétiques. Réinstallation,
   collisions, coexistence Homebrew selon préfixe, mise à niveau vers la
   stable lors de sa qualification, refus du retour arrière et retrait
   ciblé avec données intactes. Couvrir les environnements annoncés ou
   borner les affirmations, notamment macOS 13 et Rosetta. L’absence de
   cible propre limiterait la diffusion du PKG seul.

### Ouverture contrôlée pour une future release

Après qualification et décision explicite, faire évoluer pour la stable
`release_ci.asset_names` et `assemble` afin de placer le PKG final vérifié
dans le public **avant** calcul des sommes. Sept lignes de sommes, huit
assets avec le manifeste et huit sujets uniques. Adapter les chemins envoyés
et la copie de `release.yml:366-369,394`, le texte des notes et les attentes
de `release_publish.py`. Vérifier l’attestation de chaque asset, y compris
le PKG désormais public. Tester les deux inventaires, un paquet manquant,
supplémentaire, substitué ou dupliqué, et le refus d’une release déjà publiée.

Le changement produit un nouveau SHA. Revue ciblée du diff, neuf checks
sur ce SHA, promotion dans `dev`, Snapshot et attestation des quatre archives
à vérifier. Requalifier ce qui change. Utiliser une nouvelle RC si les
modifications exigent une répétition du parcours candidat. Conserver
`rc.1` intacte. En P6.6, seul le mainteneur intègre la révision validée
dans `main` et autorise son tag exact. Qualifier les nouveaux octets stables
avant d’approuver GitHub Releases. Ni ajout manuel, ni réemploi du PKG RC
comme stable. Aucun obstacle établi ne justifie à ce jour de reporter le
canal au-delà de v1.0.0.

## 11. Debian, Homebrew et installation Go

### Deux fichiers Debian directs

`debian_package.py:77-104,128-149` vérifie le manifeste du build, reprend
chaque binaire Linux qualifié, en vérifie cible et métadonnées et le fournit
à nFPM sans compilation. Recette et garde de `packaging/debian/` inchangés
depuis `8888829`. Époque du commit, schéma de version explicite, section
utils, priorité optional, licence MIT. Fichiers
`clisati_1.0.0-rc.1_{arm64,amd64}.deb`, champ Version `1.0.0~rc.1`.
Ordre visé `1.0.0~rc.1 < 1.0.0 < 1.0.1~rc.1`. Le job du tag fait comparer
RC et stable par dpkg. Métadonnées de contrôle et octets vérifiés avant
installation, UID:GID 0:0, répertoires et exécutable 0755, copyright,
LICENSE, notices et README 0644. Deux digests finaux publics et attestés.

Le seul script privilégié, `packaging/debian/preinst:1-36`, refuse
l’installation hors chroot avec DPKG_ROOT renseigné, une diversion, un lien,
un type inattendu et les chemins préexistants étrangers. Il s’appuie sur
la liste de dpkg pour les réinstallations. Un fichier localement modifié
encore enregistré au nom du paquet peut donc être remplacé. Les parents
système relèvent de la confiance accordée à l’administrateur.

Les [preuves P5.4](COMPATIBILITY.md#p54-debian-native) couvrent quatre
recettes par cible issues du snapshot `1f31318`, Debian 13.8 ARM64 et
[Ubuntu 24.04.5 AMD64](https://github.com/benabot/clisati/actions/runs/49333216324)
à `8888829`. Le parcours de tag (`installation_debian.py:49-100,248-344`)
utilise le runner natif jetable, dpkg propre, témoin de collision, installation,
test hors ligne, réinstallation APT, retrait, nouvelle installation et purge
avec comparaison des données XDG. Une seule version par job. Les évolutions
entre versions et la coexistence relèvent des essais historiques puis des
produits réellement disponibles. Vérifier la disponibilité de `strace`
sur les images de qualification (`testdata/install_smoke.py:36-47`). Le job
Debian ne l’installe pas. Les journaux du Snapshot 44 montrent sa présence
sur les deux architectures.

### Deux publications Homebrew manuelles

| Canal | Destination et garde |
| --- | --- |
| `homebrew-rc` | `benabot/homebrew-clisati-rc`, Cask `benabot/clisati-rc/clisati-rc` après la Pre-release. L’API publique des règles a répondu 404. Existence et protections à confirmer avant ouverture. |
| `homebrew-stable` | [benabot/homebrew-tap](https://github.com/benabot/homebrew-tap), Cask `benabot/tap/clisati` après la stable autorisée. Règle active `29484534` sur main, suppression et force push interdits, historique linéaire. |

`release_guard.py:124-143` lie le canal, la catégorie, le tag résolu,
le SHA compilé et le checkout. L’accord `github` ne vaut pour aucun tap.
Le générateur seul ne publie rien. Suivre `docs/RELEASE.md:2529-2678`
depuis le tag revu. Contrôler le statut public et l’invocation, authentifier
le manifeste avant la sélection par OS (FD-07), puis exiger `release.yml`
pour les deux arguments de workflow. Pour Darwin et Linux, arm64 et amd64,
`scripts/homebrew-cask.py:39-139` vérifie sommes, attestations, binaires et
documents. La version sans préfixe restitue
`/releases/download/v#{version}/clisati_v#{version}_<os>_<arch>.tar.gz`.
Les quatre noms coïncident avec ceux de l’assembleur.

Contrôler le rendu, la syntaxe Ruby, le diff du seul Cask attendu et l’état
distant avant le push du mainteneur. Les deux Casks visent la commande
`clisati`. Refuser l’écrasement d’un lien ou fichier étranger, vérifier
l’ordre du PATH, retirer seulement le lien géré et conserver les données.
En cas de publication partielle, comparer commit, URL et digests distants
avant toute reprise. Ne pas promouvoir une RC vers le tap stable.

### Go

`go install github.com/benabot/clisati/cmd/clisati@v1.0.0-rc.1` installe
depuis les sources du module racine. Le tag public peut suffire même si la
release reste en brouillon ou échoue. Avant tag, appliquer FD-02. Après tag,
résoudre la version exacte avec un cache neuf, proxy et base de sommes
publics, rapprocher commit résolu et tag distant, ZIP, sommes h1 et
`go version -m -json`. Exiger chemin de commande et module, version, aucune
substitution et cible correcte. Comparer `--version`. Un SHA `unknown`
est possible en l’absence de `vcs.revision`. Une valeur présente divergente
doit faire refuser la qualification. Cet exécutable local ne bénéficie pas
de la signature Apple ni de l’attestation de l’archive binaire.

La [recette Debian ARM64](COMPATIBILITY.md#p53b1-native), les 20/20 sur
[Ubuntu AMD64](https://github.com/benabot/clisati/actions/runs/49146306248)
et 20/20 par architecture sur [macOS](https://github.com/benabot/clisati/actions/runs/49154410145)
portaient sur des Casks de test et Go par SHA. Pour le tag, adapter les
attentes de la recette à la version publiée et à AArch64 sur Linux ARM64.
`installation_channels.py:88-113` cible une pseudo-version et teste X86-64
dans sa branche Linux.

## 12. Licence, ressources et signalement

La [licence MIT](../LICENSE) et les [notices](../THIRD_PARTY_NOTICES.md)
font partie des archives et des deux formats de paquet. Les 23 noms et
versions des modules liés concordent avec les quatre binaires inspectés.
Comparaison des sommes et des textes disponibles en racine des modules,
espaces normalisés. Aucun écart relevé. Conserver notamment les textes MIT,
BSD et Apache-2.0, le NOTICE YAML, les mentions Go et PATENTS, Unicode et
ncurses. Refaire la comparaison si la liaison, Go ou les composants changent.

Le diff du corpus ne fait apparaître aucune importation d’un autre corpus.
Les neuf SVG inspectés sont autonomes, sans script, texte, image ou référence
externe détectés. La [charte](BRAND.md) et les notices décrivent le slogan
converti en contours, avec licence DejaVu mais version de police inconnue.
L’origine de travail exacte du dessin ASCII reste incertaine. Attribution
et licence FIGlet Slant conservées par précaution. Ces vérifications
documentaires ne constituent pas une certification juridique des droits.

Le WebP est absent des archives binaires inspectées, des inventaires de
paquets, de `git archive` et des deux exports GitHub du commit. **Il reste
suivi, accessible dans les révisions publiques et distribué dans le ZIP
Go testé.** La vérification des exports GitHub dans `release_ci.py:28-61`
porte sur la structure, les trois documents et l’absence du chemin.
Elle ne compare pas tout le contenu des sources et ne traite pas Go.
La provenance reste inconnue. Décision requise en FD-02.

`SECURITY.md:8-22` indique le [signalement privé GitHub](https://github.com/benabot/clisati/security/advisories).
Lecture de l’API `private-vulnerability-reporting` le 14 décembre —
`enabled=true`. Aucune soumission, aucune mesure du délai de réponse.

<a id="preuves"></a>

## 13. Essais et preuves du 14 décembre 2026

### Contrôles sur le SHA exact

| Exécution GitHub | Vérification indépendante |
| --- | --- |
| [CI 42](https://github.com/benabot/clisati/actions/runs/49401272751) | Push `release/pipeline-finalization`, quatre réussites. |
| [Snapshot 43](https://github.com/benabot/clisati/actions/runs/49401272916) | Même branche et SHA, cinq réussites requises. Attestation de dev ignorée. Total avant promotion 9/9. |
| [Snapshot 44](https://github.com/benabot/clisati/actions/runs/49402941439) | Push `dev`, même SHA, tentative 1, 6/6 en 1 min 50 s. Pas de nouveau run des quatre jobs CI. [Apple ignoré](https://github.com/benabot/clisati/actions/runs/49402941714). Aucun run Release observé sur ce SHA. |
| [Attestation 81269297](https://github.com/benabot/clisati/attestations/81269297) | Quatre archives du workflow Snapshot de `dev`. Aucune signature Developer ID, notarisation, qualification du tag, attestation Release ou publication établie par cette preuve. |

Relecture des métadonnées des runs, jobs, de journaux ciblés et téléchargement
de l’artefact `16815120546`. SHA-256 du ZIP vérifié
`9f09859dfe6e0b8fba28323b400f9b2524e956abddb79e6f8a0e2c5dba792885`.
Vérification cryptographique par `gh attestation verify` sur chaque fichier
avec bundle, mêmes contraintes qu’en section 10 adaptées à `snapshot.yml`
et `refs/heads/dev`. Certificat du dépôt, invocation `49402941439/attempts/1`,
SHA source et signataire, inventaire et digests rapprochés. Extraction et
inspection des quatre binaires avec `snapshot.py`. Résultats concordants.

| Archive de `0.0.0-snapshot.7eda496e7048b69b67373b7351ce736c38ced155` | SHA-256 vérifié |
| --- | --- |
| darwin_amd64 | `ce36252d84258b5564c241b39b77255533e55bf2d6779de6a0159b9ab734a80b` |
| darwin_arm64 | `0260a0563bdbe56410d32b503138515d76ef8e78a8006921efdc3d91e774368e` |
| linux_amd64 | `89e50c088b2cc0debabf1da048090bb901cbea0ecab7124f10457508d971e456` |
| linux_arm64 | `cc45080333a8ed6023a3e812f39df42b51a9cfebfe7eb9e5fd62b3e7a668bf4c` |

### Commandes et observations locales

macOS 27.2.1 (26B131) ARM64, Go 1.27.5, Python 3.15.3, gh 2.107.0.
HOME, XDG et sorties temporaires, caches de construction isolés, modules
déjà disponibles pour les tests ordinaires. `GOENV=off`, `GOTOOLCHAIN=local`,
`GOFLAGS=-mod=readonly`. Le test FD-02 emploie son propre cache vide.

| Commande ou contrôle exécuté | Résultat et portée |
| --- | --- |
| `git merge-base --is-ancestor`, `git log`, `git diff --stat`, diffs par chemin, historique des lignes et recherche des appelants | Plages de la section 2. `git diff --check 3478432 HEAD` propre. Depuis `af762ba`, seule alerte de blanc déjà intégrée à la fin de `.github/scripts/installation_channels.py:342`. |
| `go test -count=1 ./...`, `go test -race -count=1 ./...`, `go vet ./...`, `gofmt -l` sur les sources | Réussis, aucune source à reformater. Pas de garantie interprocessus par le détecteur de courses. |
| `go mod verify`, `go list -m all`, `go list -deps ./cmd/clisati`, `go version -m` | Modules vérifiés, résultats des sections 6 et 12. |
| `go build -mod=readonly -trimpath -buildvcs=true -o "$tmp/clisati" ./cmd/clisati`, aide reset et essais synthétiques | Réussis. Build local marqué `vcs.modified=true` dans le checkout avec fichier non suivi. Les preuves du build propre proviennent du Snapshot. |
| `python3 -B -m unittest discover -s .github/scripts -p 'test_*.py'` et `python3 -B testdata/test_homebrew_cask.py` | **92/92 et 15/15**. Exécution locale des suites, y compris les fixtures de tags et les doublures. Ces totaux ne décrivent pas chaque job CI. |
| `actionlint -shellcheck= -pyflakes=`, `shellcheck scripts/apple-*.sh packaging/debian/preinst`, `goreleaser check` | Réussis avec 1.7.12, 0.12.0 et 2.20.6. ShellCheck séparé après correction du motif de fichiers de la commande de contrôle. |
| `python3 -B testdata/test_pkg_collision.py scripts/apple-preinstall.sh` | Réussi en temporaire macOS privé. Sous /private/tmp, le refus sur l’ancêtre inscriptible précédait le diagnostic de propriétaire attendu par le test. Aucune modification du garde ou des permissions système. |
| `python3 -B .github/scripts/quality.py` | Linux et Darwin amd64, CGO désactivé. Aucune alerte supplémentaire par rapport à la sélection revue. Détail ci-dessous. |
| `govulncheck -mode=binary -json` sur les quatre exécutables du Snapshot 44 | Aucun signalement. Analyse de binaires, aucune extrapolation aux futurs binaires signés. |
| `python3 -B testdata/install_smoke.py "$bin" "$version" "$sha" --macos-offline` sur l’arm64 du Snapshot | Réussi. 13 chapitres, 446 exercices, anglais et français, historique, permissions, PATH vide, témoins TCP IPv4/IPv6 autorisés hors confinement puis refusés sous confinement. |
| Sous-ensemble de `testdata/capture_pty.py` sous `qualify.network_sandbox` | Cinq signaux en EN et FR, restauration, sentinelles des auxiliaires, collage en capture, CLI et TUI réussis. Rejeu PTY. FD-04 n’est pas couvert par ces cas. |
| `git archive`, exports ZIP et tar.gz GitHub par SHA, `go mod download -json github.com/benabot/clisati@7eda496e7048b69b67373b7351ce736c38ced155` | Exclusion Git et GitHub, inclusion Go (FD-02). Pour Go, `GOPROXY=direct`, `GIT_ALLOW_PROTOCOL=file`, redirection Git temporaire de l’URL officielle vers le checkout et exception de sumdb limitée à ce module local. Aucun envoi de ces données au proxy. |
| Appels isolés à `debian_package.package_arch` avec nFPM 2.49.2 puis lecture ar et tar | Quatre paquets de fixture, deux architectures × champs Version RC et stable, à partir des octets Linux du Snapshot 44. Binaire identique, métadonnées, modes et documents conformes. Aucun binaire de tag ni dpkg natif local. |

**Analyse des alertes.** govulncheck 1.10.0, base du 11 décembre à 21:51:05
UTC. Seul [GO-2026-5024](https://pkg.go.dev/vuln/GO-2026-5024)
au niveau du module `x/sys` concerne `windows.NewNTUnicodeString`, hors
des cibles. gosec 2.30.0 a signalé huit diagnostics Linux et dix Darwin.
Conversions des descripteurs pour poll (G115), préfixe borné (G602),
chemins XDG intentionnels (G304 et G703, voir aussi FD-03), pointeurs
du contrôle ACL Darwin (G103). staticcheck 0.8.2 a signalé deux ST1005 de
présentation et sur Darwin SA1019 pour l’appel système déprécié déjà suivi.
Aucun motif établi pour changer une dépendance dans ce lot.

**Essais supplémentaires de refus.** Appels Python isolés avec événement
synthétique, résolution Git et API simulées. Cas positifs d’un tag annoté
et de la stable au sommet attendu. Refus du checkout sale, d’un objet
différent, d’un champ `after` divergent, d’un autre SHA distant, d’une autre
pointe de main et d’un accord du mauvais canal. Refus de deux brouillons,
d’un asset étranger et du PKG ajouté aux deux inventaires. Réemploi de
l’accord identique possible comme décrit en section 9. Les fixtures ne
valident pas le comportement réseau de GitHub, l’octroi des secrets ou
la gestion d’une concurrence réelle. Les essais applicatifs supplémentaires
et leurs témoins sont décrits en FD-01, FD-03 et FD-04.

## 14. Risques résiduels et responsabilité

- Conserver les limites acceptées du stockage et du terminal de la section 4.
  Pas de nouvelle acceptation par ce rapport. FD-03 et FD-04 requièrent
  une correction ou une décision explicite et documentée.
- Aucun incident constaté de substitution, d’exfiltration ou de publication
  clandestine. La revue du SHA, la gestion des identités et l’absence
  d’autre éditeur pendant la publication restent déterminantes. Une règle
  GitHub ou une empreinte observée aujourd’hui peut changer.
- Ne pas réactiver une campagne de signature de snapshot sans traiter FD-05.
  FD-06 conditionne le seul canal Installer. Le contrôle manuel de FD-07
  est réalisable sans nouvelle automatisation.
- Les contraintes de disponibilité des machines, des services distants,
  de la base de vulnérabilités et des artefacts à rétention courte imposent
  de dater les preuves. Les recettes sur des versions antérieures ne valent
  pas qualification des nouveaux octets.

<a id="conditions-rc"></a>

## 15. Conditions de passage à la candidate

| Échéance | Condition de passage |
| --- | --- |
| Avant tout tag | Revue humaine du rapport, fermeture prouvée de FD-01 et FD-02, arbitrage FD-03 et FD-04, décision sur les droits et l’historique public. Neuf contrôles sur le nouveau SHA, promotion protégée en dev et vérification de son Snapshot et des quatre sujets. Si une stabilisation modifie le SHA, reprendre les contrôles du diff et du nouveau SHA. |
| Avant le push du tag | Vérifier le code et tous les workflows à ce SHA, les protections des tags et les deux environnements de la section 8, les approbateurs et l’absence de contournement administrateur. Après promotion seulement, préparer les accès Apple temporaires, le mode sign et les deux accords SHA. Aucun push dev de signature concomitant. Autorisation expresse du mainteneur pour le tag annoté unique et son SHA. Go peut alors devenir public. |
| Avant signature et notarisation | Contrôler le run de tag, sa tentative 1, le build et ses entrées, la version de Xcode, les certificats attendus et les restrictions de l’environnement. Approuver Apple séparément. Après ce job, retirer les cinq secrets et autorisations temporaires même sur échec. |
| Avant publication GitHub | Deux cibles Linux, deux Debian, deux macOS réussies, sources vérifiées, assemblage contrôlé et huit sujets attestés. Récupérer la preuve du PKG. Accord exact `v1.0.0-rc.1 <SHA complet> github` dans le seul environnement github-release. Approuver le run identifié, contrôler la Pre-release et retirer l’accord et les règles temporaires. |
| Avant ouverture d’un autre canal | Qualifier les téléchargements et le module du tag. Pour le Cask, confirmer puis protéger le tap candidat et recueillir l’accord distinct `homebrew-rc`. Pour Installer, appliquer la section 10. Tap stable et Latest réservés à la stable autorisée. |

## 16. Lot minimal de correction

1. **FD-01** — refuser la cible explicitement vide, tests de conservation
   et témoins valides selon la section 5. Rejouer le test sur le binaire
   du nouveau Snapshot. Joindre FD-03 au même contrôle des chemins si retenu.
2. **FD-02** — retirer le WebP de l’arbre distribué, contrôler l’historique
   public avec le mainteneur, conserver les exclusions et le contrôle GitHub.
   Vérifier également l’absence du fichier dans le ZIP produit par Go pour
   le nouveau commit avant tout tag.

Revue ciblée de ces corrections et des décisions P2. Documenter les preuves
sur la révision retenue et soumettre la levée du refus au mainteneur.
Aucun nouvel audit complet, changement de dépendances, chantier d’optimisation
ou automatisation des taps n’est requis par ces constats.

## 17. Fiche de validation des véritables artefacts candidats

Pour chaque essai, relever date, OS et CPU, tag, SHA, versions d’outils,
run et tentative, ID d’artefact, empreintes et résultat. Ces cases restent
ouvertes.

- [ ] Rapprocher les deux exports GitHub, le ZIP Go et les fichiers du tag.
  Exiger licence et notices, absence de WebP, chemin du module et sommes.
- [ ] Vérifier les quatre archives finales, six lignes du manifeste public,
  sept assets publiables et huit sujets de l’attestation de tag. Refuser
  toute preuve de snapshot, de SHA ou d’invocation étrangers.
- [ ] Sur les quatre cibles, contrôler architecture, métadonnées, version et
  SHA, droits et documents. Refaire les scans ciblés. Vérifier démarrage,
  aide, première séance EN/FR sans outils enseignés et hors ligne, PATH
  vide, historique synthétique, préférences et témoins de refus de reset.
  Rejouer les PTY pertinents pour la capture, la restauration et le collage.
- [ ] Pour les deux macOS, rapprocher signatures, timestamps, UUID, CDHash,
  tickets, Gatekeeper, quarantaine et premier lancement normal. Archiver
  séparément le PKG, tester le démarrage propre et consigner les limites
  selon la section 10 avant toute décision d’ouverture de ce canal.
- [ ] Vérifier les deux paquets Debian contre les archives, le champ Version,
  le garde, les droits et l’inventaire. Installer, réinstaller et retirer
  nativement avec données synthétiques préservées. Tester la mise à niveau
  dès que les deux versions sont disponibles.
- [ ] Après publication, vérifier depuis les URL publiques statut Pre-release,
  absence de promotion Latest, liste exacte, tailles, sommes, attestations,
  sources et téléchargements. Tester le module Go par tag et le Cask RC
  autorisé sur les quatre cibles, collisions et retrait inclus.
- [ ] Consigner le nettoyage des accès, les écarts et les décisions du
  mainteneur avant d’annoncer un canal qualifié.

**Verdict au SHA audité — NO GO.** Le rapport est livré pour revue humaine.
La qualification privilégiée et l’acceptation finale restent ouvertes.
