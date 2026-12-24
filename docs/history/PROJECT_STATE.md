> **Archive au commit 9b5fb7c, avant clôture de P6.6a.** Les statuts, consignes et cases reflètent leur époque. Voir [le document actif](../../PROJECT_STATE.md) et [la séquence validée](../DECISIONS.md#ordre-publication).

# État du projet — Clisati

## P6.6a — Médias GitHub Signature, 24 décembre 2026

Travail local en cours sur `docs/p66a-github-media`, créée depuis
`dev` à `254645e`.

Dix médias ont été préparés dans
`docs/assets/demo/signature/` : sept captures WebP sans perte
et trois GIF optimisés. Ils reprennent les médias définitifs
du site Nuxt avec le cadre graphique Clisati Signature intégré.

Les sept captures mesurent 1148 × 802 pixels et ont été
examinées sur fonds clair et sombre.

Les trois animations mesurent 1148 × 802 pixels, pour des durées
respectives de 25 s, 13,27 s et 16,67 s. Leur poids cumulé
est d'environ 4,1 Mo selon `du -sh`, celui des dix médias
d'environ 4,5 Mo selon la même mesure.

Le studio local conserve les scripts Playwright, FFmpeg et
Gifsicle 1.100. Les originaux ne sont pas remplacés.

Les médias historiques de P6.1, leurs références épinglées
et les pages du Wiki publié restent inchangés.

État : production et validation locale terminées.
Les dix copies sont identiques aux exports du studio (`cmp`).
La comparaison `framemd5` à 15 i/s du GIF principal avant et
après Gifsicle confirme leur équivalence.
Restent les contrôles CI et l'intégration protégée dans `dev`.

La mise à jour des README et du Wiki relève de P6.6b.
La qualification finale Go et Homebrew précède la release
stable v1.0.0.

## P6.1 et P6.2 — Médias RC2 et révision éditoriale des README

Le lot réunit les README [anglais](../../README.md) et [français](../../README.fr.md),
les démonstrations de la véritable RC2 et la
[fiche de réutilisation des médias](../DEMONSTRATIONS.md). Le mainteneur
a validé visuellement les trois GIF originaux. Les cinq PNG extraits
préservent les pixels des images sources et les deux PNG fournis ont
été copiés à l’identique. La version courte du parcours de progression
dure 27,93 s, contre 54,53 s pour l’original préservé. Ses 290 images
décodées sont identiques à celles du GIF source.

La révision éditoriale finale sur `codex/p6-media-readme` centre la bannière,
les badges MIT et RC2, le titre, l’accroche, les chiffres et les liens
d’accès direct dans les deux langues. Le GIF principal de 961 702 octets
est visible directement. Le PNG du QCM s’affiche au centre à 640 px au
maximum, avec un accès à sa taille d’origine. Le Wiki et le site officiel
pourront reprendre les médias depuis un SHA qui contient le lot.

Les commandes et liens d’installation de la première version du lot sont
conservés. Le corpus au tag RC2 compte 446 exercices bilingues et 13
chapitres répartis sur trois niveaux de difficulté. Un exercice textuel,
la liste des chapitres et l’affichage de la progression ont été rejoués
hors réseau avec le binaire public macOS ARM64 et des données isolées.
Les recettes des autres canaux restent celles de
[la qualification P5](../RELEASE.md#qualification-publique-rc2).
Les liens et ancres ont été contrôlés. Les douze aperçus Chrome locaux
(GFM, clair et sombre, 320, 390 et 1 280 px, dans les deux langues)
confirment le titre H1 accessible, l’en-tête centré, le GIF affiché
directement et l’absence de débordement horizontal. Le QCM mesure
640 px sur ordinateur et s’adapte à la largeur mobile. À 320 et 390 px,
son texte gagne à être lu via le lien vers la capture en taille réelle.

Sur le premier lot `5bb0b59592f3740749f6fc9942388a05e4dbdf74`,
le [Snapshot](https://github.com/benabot/clisati/actions/runs/49856249980)
a réussi et le job CI macOS ARM64 a été annulé avant la première étape.
[Contrôles CI](https://github.com/benabot/clisati/actions/runs/49856249822).

P6.1 et P6.2 sont intégrées dans `dev` au SHA
`ec74ba48b5cb5bd99b607452a622bb556a6cfc38`. Sur la branche temporaire,
les quatre jobs [CI](https://github.com/benabot/clisati/actions/runs/49871505302)
et les cinq jobs [Snapshot](https://github.com/benabot/clisati/actions/runs/49871504909)
requis ont réussi sur ce SHA. Le
[Snapshot #55 de dev](https://github.com/benabot/clisati/actions/runs/49875740219)
a ensuite réussi ses six jobs, dont celui qui a produit
l’[attestation des quatre archives](https://github.com/benabot/clisati/attestations/82423561).
Le rendu GitHub des deux README publiés à ce SHA a été contrôlé dans
Chrome, en clair et sombre, avec des largeurs d’écran émulées de 390 et
1 280 px. Les huit configurations ont confirmé la variante de bannière,
la présence du GIF dans le lecteur GitHub, le chargement du QCM et le
lien de changement de langue. Le lot de clôture actualise la destination
du lien Wiki dans chaque README.

## P6.3 — Wiki bilingue publié

Le dépôt Wiki public comprend neuf pages EN et neuf pages FR. Les pages couvrent l’installation, la
première séance, les 13 chapitres, l’entraînement, la CLI, la progression,
la compatibilité et la contribution. Les procédures publiques ciblent
la RC2 et distinguent le PKG privé et les canaux prévus pour la stable.
Les trois GIF et les sept PNG sont référencés au SHA public
`ec74ba48b5cb5bd99b607452a622bb556a6cfc38` qui contient les fichiers.

La validation locale a contrôlé les 82 liens entre pages, les ancres,
les sept fichiers publics RC2 référencés et les dix URL de médias.
Le binaire RC2 macOS ARM64, vérifié par SHA-256, a confirmé les aides CLI,
les 13 titres et les 446 exercices dans chaque langue. Une séance
textuelle, les changements de préférences, la conservation de la
progression entre langues et la réinitialisation d’un fichier reconnu
ont été vérifiés avec des données isolées.

Le dépôt Git distinct du Wiki publie le SHA
`c27b761b09d8519cfebc13215b889698b20626d3` sur `master`. Les 18
pages publiques, les cibles et ancres des 82 renvois internes, les
liens de changement de langue et les dix URL de médias épinglés ont été
contrôlés après publication. Le mainteneur indique que le rendu et la
navigation du Wiki lui semblent corrects. Les deux README renvoient
désormais vers l’accueil de leur langue.
[Home](https://github.com/benabot/clisati/wiki/Home) ·
[Accueil](https://github.com/benabot/clisati/wiki/Accueil) ·
[Suivi P6.3](TODO.md#p63-wiki).

## Intégration de P6.1 à P6.3 — 16 décembre 2026

Le lot de clôture est intégré dans `dev` au SHA
`fc8c9ed51141feecab94e6004429abb258babaad`. Les neuf contrôles requis ont
réussi sur `docs/p63-wiki` à ce SHA, avec quatre jobs
[CI](https://github.com/benabot/clisati/actions/runs/49918343435) et cinq
jobs [Snapshot](https://github.com/benabot/clisati/actions/runs/49918343443).
Le [Snapshot #57 de dev](https://github.com/benabot/clisati/actions/runs/49919161995)
a réussi ses six jobs au même SHA, dont celui qui a produit
l’[attestation des quatre archives](https://github.com/benabot/clisati/attestations/82514359).

## P6.4 — Présence GitHub et communauté

Le [plan de communication](../COMMUNICATION.md) documente la vitrine
publique, les recommandations GitHub, les règles de diffusion, les textes
pour la stable et le suivi à partir des chiffres GitHub et des retours
volontaires. Le lot documentaire P6.4 est intégré dans `dev` au SHA
`6675d5d6c368d1affaeacac9453797093ccd27de`. Le
[Snapshot #59](https://github.com/benabot/clisati/actions/runs/49923584460)
a réussi ses six jobs à ce SHA, dont le
[job d’attestation des quatre archives](https://github.com/benabot/clisati/actions/runs/49923584460/job/153872723131).

Au contrôle du 17 décembre 2026, `v1.0.0-rc.2` est la seule release
publique et Pages et Discussions sont désactivés. About, Topics, Social
Preview et Discussions restent des réglages proposés au mainteneur.
Website dépend de la recette publique P6.5.6. La diffusion et le suivi
du lancement relèvent de [P6.6](TODO.md#p66-publication-officielle).

## Distribution de v1.0.0-rc.2 — 15 décembre 2026

La première candidate publiée est `v1.0.0-rc.2`, au SHA
`6139de00920f6e5a03ba39ddb8b5d50b281993c3`. Les sept fichiers publics
sont identiques au lot qualifié du run Release (12/12 jobs) et couverts
par une attestation commune. Les recettes publiques reprises sur
macOS et Debian ARM64 complètent les preuves natives du run. Le Cask RC
est publié sur autorisation `homebrew-rc`. Les quatre téléchargements
et les cycles d’installation et de retrait depuis le tap public sont
validés sur les quatre cibles. Le mainteneur a aussi lancé l’archive
macOS ARM64 téléchargée puis extraite avec Keka, avec la quarantaine
présente et la version et le SHA attendus. La mise à niveau du Cask
attend une nouvelle version du canal.
Le véritable PKG RC2 a passé le cycle Installer CLI sur le démarrage
propre de la VM UTM macOS 27.3 ARM64 du Mac M2. Safari a posé la
quarantaine et Installer graphique a ouvert le paquet. Le reçu
`1.0.2`, le lancement hors réseau, la réinstallation, la coexistence
Homebrew, les deux refus ciblés et les retraits avec préservation des
données ont été vérifiés. Le mainteneur a confirmé l’installation
graphique du véritable RC2 dans cette VM et transmis une capture du
lancement dans Terminal.app.
[Résultats et procédure PKG](../RECETTE-PKG.md#resultats-utm-rc2).
[Résultats et limites](../RELEASE.md#qualification-publique-rc2) ·
[Suites](TODO.md#p51-premiere-candidate).

## P5 — Clôture définitive le 16 décembre 2026

P5 est clôturée sur le SHA technique
`cd90738e4b583caff3bf1a001c55953f9a5ac36a`, intégré dans `dev`.
Les 16 jobs attendus ont réussi sur ce SHA. Le Snapshot #49 de `dev`,
tentative 3, a attesté ses quatre archives. Le mainteneur a confirmé
le retrait de la règle temporaire RC2 de l’environnement `apple-signing`.
[Runs de clôture](../RELEASE.md#cloture-p5) ·
[Attestation 82098405](https://github.com/benabot/clisati/attestations/82098405).

Le XML généré reçoit le titre
`Clisati` pour les stables et les jobs natifs le contrôlent. Une fixture
non signée a conservé le garde, le BOM et les fichiers attendus.
Le lot stable comprend huit fichiers publics et les attestations
doivent correspondre à la tentative du job d’attestation.
Les 93 tests Python, actionlint, ShellCheck, le contrôle du diff et
le transfert local du ZIP RC2 avec son attestation ont réussi.
[Qualification du lot](../RELEASE.md#p5-final-intel) ·
[Approbation du véritable PKG stable](../RELEASE.md#verification-pkg-stable).

Le run Intel `49609962281` a validé provenance, installation, reçu,
lancement natif et retrait du RC2 sur APFS isolé. Le seul échec de ce
job est le détachement, avec `Resource busy`. Le correctif prolonge la
reprise du détachement normal et conserve les contrôles d’identité.
Le nettoyage a réussi sur une image APFS jetable réellement occupée
sur le Mac ARM64 sans privilèges. Les 97 tests Python ont réussi.
Sur le SHA intégré, le run `49614855051` a confirmé le cycle complet et
le détachement APFS, avec volume de démarrage préservé.
[Preuves Intel](../RELEASE.md#p5-rc2-intel-49609962281).

Le mainteneur a explicitement accepté les limites de couverture du
démarrage propre sur Intel, de la coexistence Homebrew au préfixe
Intel ou Rosetta, de l’exécution traduite et de macOS Ventura.
[Décision de clôture](../DECISIONS.md#decision-cloture-p5).

Les [démonstrations P6.1](TODO.md#p61-demonstrations) utilisent la RC2
qualifiée.
La vérification des octets du véritable PKG `v1.0.0` et de son installation
dans la VM reste un préalable à l’approbation de publication en P6.6.
[Procédure d’approbation](../RELEASE.md#verification-pkg-stable).

## P3 — Clôture fonctionnelle

**État constaté le 12 décembre 2026. P3 est clôturée.** Le mainteneur a
accepté le corpus bilingue P3.3, la validation automatisée P3.4 et leurs
limites. Il a intégré P3.4 par fast-forward dans `dev` et l’a publié à
`93e5760`. Après intégration, il a confirmé la réussite de `go test ./...`,
`go vet ./...` et `git diff --check origin/dev..HEAD`.
[Décision de clôture](../DECISIONS.md#cloture-p3) ·
[Rapport P3.4](../P34_BILINGUAL_VALIDATION.md).

Le corpus publié comporte 13 chapitres, 446 exercices bilingues, 99 QCM,
trois exercices à réponse naturelle localisée et 18 captures. Les deux
langues partagent la progression JSON v1. Le correctif éditorial P3.3
(`07edd91`) a porté sur 26 exercices. La campagne physique Ghostty de P3
est partielle. Les suites d’intégration et les essais PTY complètent cette
couverture dans les limites acceptées par le mainteneur.
[Rapport P3.3](../P33_EDITORIAL_FIXES.md).

## P4.1 — Nettoyage des références V1, intégré et publié

Le mainteneur a accepté P4.1, l’a committée et intégrée par fast-forward,
puis a publié `dev` à `d366138`. Les références locales `dev` et
`origin/dev` concordent à ce commit. Le lot actualise les descriptifs de
Git essentiel et le diagnostic d’activation des modules avec conservation
des identifiants. [Rapport P4.1](../P41_LEGACY_REFERENCES.md).

## P4.2 — Cohérence de la version candidate, intégrée et publiée

Le mainteneur a accepté le lot documentaire et les résultats de la revue.
Il l’a intégré par fast-forward et publié sur `dev` à `af762ba`. La
branche `docs/p42-release-consistency` partait de `d366138`. Le lot
documentaire aligne les deux sections du README sur la CLI, la TUI et la
capture, précise les formats de visite, les données locales et les preuves
par plateforme, et actualise les références de suivi et d’architecture.

Sur macOS arm64 et Go 1.27.5, le build temporaire, les aides EN/FR,
les exemples depuis les sources, les générations de complétion, les
contrôles de préférences, de progression et du corpus, les tests Go
ciblés et les contrôles de documentation et de diff ont réussi. Les
parcours interactifs et la restauration reposent sur les preuves P2.6
et P3.4. Linux et BSD restaient sans recette native, et le module déclarait
alors Go 1.23.0. Aucune page Wiki du projet n’a été
accessible pour cette revue.

Le navigateur TUI offre une liste de chapitres avec recherche. La
sélection par famille prévue dans la spécification reste un écart mineur.
La revue a confirmé que `reset --yes --progress` pouvait supprimer un
fichier étranger à la progression ou un répertoire vide.
[Rapport P4.2](../P42_RELEASE_CONSISTENCY.md).

## S1 — Correctif reset intégré et publié

Sur `fix/progress-reset-safety`, à partir de `af762ba`, le correctif
remplace l’appel direct à `os.Remove` par une validation propre à reset.
Un fichier régulier à lien unique doit être reconnu comme progression
JSON v1 avant suppression. La CLI protège les préférences et leurs
alias, exige `--yes` et localise les refus en EN/FR. Une cible absente
reste idempotente et la lecture générale du JSON v1 garde sa
compatibilité. Le contrôle utilise le répertoire parent ouvert et
revérifie l’identité et les métadonnées de l’entrée avant la suppression.

Les tests ciblés, les suites Go et race, vet, le build et les essais
du binaire EN/FR sur données synthétiques ont été exécutés sur macOS
arm64. Go 1.23.0 a servi au build et aux tests ciblés de compatibilité.
Le rapport précise les compilations croisées et la fenêtre résiduelle
entre la dernière vérification et la suppression. Le contrat local
reste celui d’un seul écrivain. Le mainteneur a accepté le correctif
après audit indépendant, avec les réserves RST-01 et RST-02 sur la
reconnaissance du format et les substitutions concurrentes. Il a intégré
S1 par fast-forward et publié `dev` à `317d1db`.
[Rapport du correctif](../PROGRESS_RESET_SAFETY.md).

L’audit indépendant a confirmé les résultats de reset sur macOS arm64.
Les suites Go et race, les essais PTY et le fuzzing ciblé ont réussi.
Le scan sur la chaîne récente n’a signalé aucun symbole vulnérable
dans les cibles analysées. Le logiciel reste en préparation avant
diffusion publique. APP-01 était le défaut d’intégrité prioritaire relevé. Les
autres risques concernent notamment la concurrence du stockage, le
presse-papiers, les entrées et diagnostics et les chemins XDG.

## S2 — Sécurisation des écritures et du stockage, intégrée et publiée

Sur `fix/storage-write-safety` depuis `317d1db`, l’écriture et le reset
exigent le format v1 émis par les sérialiseurs historiques. Les statistiques
gardent la lecture compatible des formes partielles. Progression et
préférences partagent les lectures bornées, les contrôles d’identité et la
publication relative au parent ouvert. Les nouveaux fichiers sont privés.
Les préférences utilisent l’observation chargée pour éditer le brouillon.

Les contrôles Go natifs, les essais du binaire CLI et TUI sous PTY EN/FR,
le fuzzing ciblé, le build et les tests ciblés Go 1.23.0, et les compilations
croisées sont détaillés avec les alertes résiduelles et les limites dans le
[rapport S2](../STORAGE_WRITE_SAFETY.md). Le complément après revue
indépendante exige sur NetBSD des confirmations sur descripteur avant
écriture. La TUI bloque les nouvelles soumissions quand une publication
est incertaine et applique immédiatement la langue après une publication
confirmée avec avertissement. Les contrôles ciblés sont détaillés dans le
[complément S2](../STORAGE_WRITE_SAFETY.md#complément-après-revue-indépendante).
Le 10 décembre 2026, le mainteneur a accepté S2 et l’architecture
`internal/storage` après la relecture finale ciblée. APP-04 et RST-02
restent réduits et leurs risques résiduels sont acceptés dans le modèle
local à un seul écrivain. Le mainteneur accepte l’absence du RED de bout
en bout d’APP-01. La validation native NetBSD et S2-PORT-01 ont été
différés à P5. [Évaluation et suites de P5.1](../COMPATIBILITY.md#portabilité-du-stockage-sécurisé).
Le mainteneur a intégré S2 et publié `dev` à `c4f0135`, puis
supprimé sa branche de travail.
[Décision d’acceptation](../DECISIONS.md#2026-12-10--acceptation-définitive-de-s2) ·
[Bilan de l’audit](../SECURITY_AUDIT.md) ·
[Backlog de remédiation](TODO.md#remédiation-de-sécurité).

## S3 — Collage du terminal, intégré dans dev

Sur `fix/clipboard-safety` depuis `c4f0135`, les deux chemins d’accès au
presse-papiers (réponse et filtre TUI) sont fermés localement. La TUI
reçoit les collages encadrés du terminal, contrôle l’insertion entière
et conserve les raccourcis de capture réelle. La capture écarte les
collages encadrés même quand le contenu ou la fin arrive en plusieurs fois.

Le mainteneur a accepté S3 et l’a intégré dans `dev` à `e03e9e2`.
APP-02 est corrigé.
Les preuves RED → GREEN et le collage natif sous PTY macOS ARM64 sont
validés. La dépendance transitive `atotto/clipboard` est acceptée.
La recette physique Ghostty est facultative et n’a pas été réalisée.
[Rapport S3](../CLIPBOARD_SAFETY.md).

## S4 — Robustesse des entrées et diagnostics, intégré et publié

Sur `fix/input-diagnostics-safety` depuis `e03e9e2`, le correctif local
borne les lignes de la CLI, la saisie des champs TUI et la réception des
collages encadrés sur Unix. Le lecteur TUI protège le cadrage avant
Bubble Tea. Un collage hors délai reste isolé jusqu’à sa fermeture.
Les diagnostics CLI et TUI échappent les contrôles des valeurs dynamiques.
[Contrat, preuves et limites S4](../INPUT_DIAGNOSTICS_SAFETY.md).

Le mainteneur a accepté S4. APP-03 est corrigé
dans le périmètre retenu et APP-05 sur les parcours examinés. Les
validations automatisées et les limites résiduelles du collage terminal
sont acceptées. La validation native est limitée à macOS ARM64.

S4 a été intégré et publié sur `dev` à `dc8a9c7`, ce qui clôt les lots
S1 à S4. Le [rapport différentiel final](../FINAL_DIFFERENTIAL_AUDIT.md)
distingue ces corrections des constats ultérieurs et des réserves de
portabilité.
[Décision d’acceptation](../DECISIONS.md#acceptation-s4).

## P4.3 — Transition vers Clisati

Le mainteneur a renommé le [dépôt GitHub](https://github.com/benabot/clisati)
et changé le remote SSH. La configuration locale
`git@github.com:benabot/clisati.git` est vérifiée. Le fetch réussi a été
confirmé par le mainteneur. Les chemins locaux
`/Users/benoitabot/Sites/cli-drill` et
`/Users/benoitabot/Sites/cli-drill-shellreflex-docs` sont conservés avec
leurs worktrees, leurs configurations de développement et l’historique Git.

Le mainteneur a accepté P4.3.1, l’a intégrée et publiée sur `dev` à
`d2e9ca74d5bfe2f951a0038a77bd9e9140d48918`. APP-06 est corrigé sur les
chemins historiques `cli-drill/`. Les emplacements par défaut
exigent une base absolue, et les parents manquants et nouveaux fichiers
ordinaires utilisent respectivement les modes `0700` et `0600`. La recette
TDD et les contrôles Go ont réussi sur macOS ARM64. La recherche de nom
reste préliminaire, avec une réserve sur DATA INPI et la recherche en
similarité avant diffusion publique.

Compatibilité de la base `d2e9ca7` vérifiée avant le renommage, avec
Go 1.23.0 sur macOS ARM64. Les tests sans cache et le build `-mod=readonly`
ont réussi. [Validation P4.3.1](../CLISATI_TRANSITION.md#validation-p431).

Le 11 décembre 2026, le mainteneur a accepté P4.3.2. Le commit `a445967`
figure dans l’historique de `dev` et de la référence locale `origin/dev`.
La régularisation documentaire de P4.3.1 est terminée. Le module est
`github.com/benabot/clisati`, le point d’entrée `cmd/clisati/` et la
commande `clisati`. Les surfaces EN/FR et les quatre complétions utilisent
le nouveau nom. Les deux fichiers JSON v1 partagent le dossier XDG sélectionné
au démarrage. `clisati/` est prioritaire. `cli-drill/` reste utilisé sur
place s’il est seul. Les identifiants pédagogiques sont conservés.

Le mainteneur a accepté les validations automatisées et leurs limites.
Go 1.23.0 a été vérifié avant et après le renommage, avec une validation
native limitée à macOS ARM64. Les complétions Fish et PowerShell ont été
vérifiées à la génération.
[Acceptation P4.3.2](../DECISIONS.md#acceptation-p432) ·
[Étapes P4.3](TODO.md#p43--renommage-et-identité-clisati).

<a id="p433--identité-visuelle-acceptée-intégration-git-en-attente"></a>

### P4.3.3 — Identité visuelle acceptée, intégrée et publiée

P4.3.3 intègre le dessin Slant Spectrum
validé par le mainteneur dans Ghostty, sa signature anglaise commune aux deux
langues, un format compact et un accueil sans logo lorsque la place manque.
Le README sélectionne les bannières SVG claire et sombre. La [charte graphique](../BRAND.md)
référence les fichiers de marque et la recette physique de l’intégration.

Le 11 décembre 2026, le mainteneur a confirmé lors de la recette la fidélité du
dessin et de la signature, le respect du fond et `NO_COLOR` sur thèmes clair
et sombre. À la suite du contraste insuffisant observé sur blanc, le correctif
ajoute une variante True Color claire et assombrit les titres,
descriptions et marqueurs du menu d’accueil sur fond clair.

Après correction, sur macOS ARM64, les suites Go, `vet` et les builds
`-mod=readonly` ont réussi avec Go 1.27.5 et Go 1.23.0. Les huit rejeux PTY
vérifient les profils, les couleurs des menus, les redimensionnements et un
parcours d’entraînement en EN sur fond sombre simulé et en FR sur fond clair
simulé. Les sept teintes True Color claires ont un contraste mesuré de
4,73:1 à 6,32:1 sur blanc. Un essai PTY a aussi enregistré une réponse dans
`data/clisati/` avec le binaire dans `bin/`.

Le 11 décembre 2026, le mainteneur a accepté définitivement le lot local
après la recette physique dans Terminal macOS sur fond blanc, Ghostty sur
fonds colorés et iTerm sur fond noir. Les captures avant et après correction
confirment le contraste sur blanc, la lisibilité du menu et de la sélection,
la palette sombre d’origine, le fond et sa transparence, le redimensionnement,
la pagination et `NO_COLOR` sur les deux thèmes. Le pied de page légèrement
pâle sur blanc est accepté comme réserve non bloquante. Les limites de la
détection du fond au lancement restent décrites dans la charte.
[Décision d’acceptation](../DECISIONS.md#acceptation-p433).

Le mainteneur a intégré et publié P4.3.3 sur `dev` à `2cfec30`, puis
supprimé sa branche de travail `feat/p433-clisati-branding`. Le mainteneur
a confirmé le rendu de la bannière claire du README sur GitHub. Le
balisage et la ressource sombre ont été contrôlés en P4.3.4. Sa validation
visuelle humaine reste ouverte. [Charte](../BRAND.md#bannières-du-readme-sur-github).

### P4.3.4 — Harmonisation documentaire intégrée et publiée

Le README courant, l’état, le backlog et les références actives ont été
confrontés aux commandes, au corpus, à l’identité visuelle et au stockage
XDG de la base `2cfec30`. Les documents datés et les exemples historiques
gardent leur contexte. Les notes de refonte du README public sont suivies
en P6.2.

Le 11 décembre 2026, le build ciblé de `./cmd/clisati` avec
`-mod=readonly` et le cache Go local a permis de vérifier en EN/FR les
aides, les chapitres, les préférences, les statistiques et les exemples
de `train` jusqu’à l’EOF sur données isolées. Le relevé du corpus,
le contrôle du balisage et des SVG du README, ainsi que le contrôle des
liens, des ancres et du diff documentaire ont réussi. Un lien historique
du [rapport P3.1](../P31_I18N_ARCHITECTURE_AUDIT.md) pointe encore vers
l’ancien point d’entrée. P4.3.5 a repris les suites complètes et les preuves
physiques déjà acceptées en P4.3.3.

Le 11 décembre 2026, le mainteneur a accepté localement P4.3.4 et son
complément sur la politique de release. Trois réserves restent non
bloquantes : le lien historique cassé dans le rapport P3.1, l’absence
de sélection par famille dans le navigateur TUI et la validation
visuelle humaine de la bannière sombre sur GitHub.
[Décision d’acceptation](../DECISIONS.md#acceptation-p434).

Le mainteneur a intégré et publié le lot sur `dev` à `d32f68b`. La
référence locale `origin/dev` et la branche distante `dev` concordaient
avec ce commit au début de la validation P4.3.5.

### P4.3.5 — Validation acceptée, intégrée et publiée

Le 11 décembre 2026, tous les contrôles bloquants ont réussi sur macOS
ARM64 à partir de `d32f68b`. La campagne couvre les suites Go 1.27.5 et le
minimum Go 1.23.0, les interfaces EN/FR, huit rejeux de rendu et la capture
sous PTY, les invariants du corpus et la compatibilité des données JSON v1
sur fixtures isolées. Les preuves physiques P4.3.3 et les trois réserves
P4.3.4 restent applicables.
[Résultats et limites](../CLISATI_TRANSITION.md#validation-p435).

Le 11 décembre 2026, le mainteneur a accepté P4.3.5 et l’ensemble des
résultats de validation de la transition Clisati, avec leurs limites.
Il a intégré et publié P4.3.5 sur `dev` à `7a95d2a` et supprimé la branche
de travail. P4 et la transition Clisati sont clôturées.
[Acceptation](../DECISIONS.md#acceptation-p435) ·
[Clôture](../DECISIONS.md#cloture-p4).

## P5.0 — Acceptée, intégrée et publiée

Le mainteneur a validé SemVer et `v1.0.0` pour la première stable. Le module reste
`github.com/benabot/clisati`. La politique réserve `main` aux releases
validées et conserve les intégrations fast-forward sur `dev`.
[Décision de versionnement et politique Git](../DECISIONS.md#decision-p50-versionnement).

L’inventaire initial du 11 décembre 2026 a confirmé que `main` (`c66f329`)
est ancêtre de `dev` (`7a95d2a`), avec 54 commits d’écart et sans commit de
merge dans cet intervalle. Les listes de tags locaux, distants et de
releases GitHub étaient vides.

Le mainteneur a accepté définitivement P5.0 le 11 décembre 2026. Il a activé
les trois rulesets protégeant `main`, `dev` et les tags `v*`, puis vérifié
leur configuration via l’API GitHub. Les règles préservent les intégrations
directes et permettent la réintégration exceptionnelle d’un correctif urgent.
[Acceptation et configuration effective](../DECISIONS.md#acceptation-p50).

La mise à jour documentaire a été contrôlée avec `git diff --check HEAD`.
Le mainteneur a intégré et publié P5.0 sur `dev` à `4ba82ab` le
11 décembre 2026. Les contrôles CI obligatoires et les contrôles
exécutables de publication restent planifiés en P5.2.

## P5.1 — Acceptée, intégrée et publiée

Clisati est en développement prérelease. P5.1 ajoute la licence MIT
(© 2026 Benoît Abot), les notices tierces et un badge relié à la licence.
Le module déclare Go 1.26.0. Avec Go 1.26.12 et 1.27.5, les tests Go,
les builds en lecture seule et les suites CLI/TUI et de capture sous PTY
ont réussi sur macOS ARM64. Race, vet et vérification des modules ont
réussi avec 1.27.5. Les quatre cibles envisagées ont été compilées et
inspectées avec les deux versions. La campagne locale couvre nativement
macOS ARM64 et conserve l’architecture du stockage après examen des ACL
et d’`os.Root`. La qualification native des autres cibles, des planchers
système et des artefacts reste à faire.
[Matrice et limites](../COMPATIBILITY.md) ·
[Notices tierces](../../THIRD_PARTY_NOTICES.md).

Le 11 décembre 2026, le mainteneur a accepté la licence MIT, les notices,
le minimum Go 1.26.0, les validations avec Go 1.26.12 et 1.27.5 et la
conservation du stockage actuel. S2-PORT-01 reste ouvert. Les validations
natives macOS AMD64 et Linux ARM64/AMD64 restent obligatoires avant leur
annonce comme cibles officiellement prises en charge. Elles seront
mutualisées en P5.2/P5.3. Le mainteneur a intégré et publié P5.1 sur
`dev` à `e6334c4` (licence MIT, Go et plateformes), puis à `13a1019`
(provenance graphique). P5.1 est clôturée.
[Acceptation](../DECISIONS.md#acceptation-p51).

## P5.1.1 — Acceptée, intégrée et publiée

Sur `audit/shell-compatibility` à partir de `13a1019`, le binaire macOS
ARM64 construit avec Go 1.27.5 et CGO désactivé a réussi le parcours
CLI en lancement direct et depuis Bash 3.2/5, Zsh, POSIX `sh` et Dash.
Les essais vérifient le corpus embarqué, la réponse textuelle et le QCM,
les préférences EN/FR et la progression. La TUI et la capture ont réussi
sous PTY, et la TUI a été vérifiée dans tmux 3.8a. Le confinement macOS
avec témoins de refus réseau et processus a confirmé l’autonomie de ces
parcours locaux. Les tests Go ciblés sur le corpus et le terminal ont
réussi. Le mainteneur accepte ces preuves d’autonomie, de fonctionnement
hors ligne, d’indépendance du shell, de non-exécution des outils enseignés
et de compatibilité terminal. Aucun écart bloquant sur le binaire local.
[Matrice, inventaire et limites](../COMPATIBILITY.md#p511-execution).

Le mainteneur a intégré et publié P5.1.1 sur `dev` à `cae098d` le
11 décembre 2026. P5.2 et P5.3 mutualiseront
l’exécution native des quatre artefacts candidats, dont macOS AMD64 et
Linux ARM64/AMD64, la recherche éventuelle d’utilitaires à l’initialisation
sous Linux, les essais Fish, SSH et des terminaux disponibles, le
fonctionnement hors ligne et les parcours d’installation. S2-PORT-01
reste ouverte. La qualification définitive de l’autonomie des artefacts
est obligatoire avant la diffusion de `v1.0.0-rc.1`.
[Cycle de la première release](../DECISIONS.md#cycle-v1).

## P5.2.1 — Acceptée, intégrée et publiée

Sur `build/p521-goreleaser` à partir de `cae098d`, GoReleaser OSS 2.20.6
et Go 1.27.5 ont produit sans tag les quatre archives macOS et Linux
ARM64/AMD64. Les checksums SHA-256, l’inventaire des archives, les
architectures, les options CPU, la liaison et les 23 modules des notices
ont été vérifiés. Le binaire macOS ARM64 extrait a réussi l’aide, le
listage des chapitres, un premier exercice avec sauvegarde JSON et une
capture sous PTY avec restauration du terminal. Ces essais se sont
déroulés sous confinement macOS avec témoins de refus. Le snapshot
porte le SHA de base et le suffixe `-dirty`.

Le mainteneur a accepté et publié P5.2.1 sur `dev` à
`c018b74a086ff84d04bbb592c933f0164617246f` le 11 décembre 2026.
Les archives binaires et les deux archives de sources GitHub de ce commit
excluent l’ancienne bannière WebP. La provenance et les droits de la
ressource restent à confirmer. [Acceptation](../DECISIONS.md#acceptation-p521) ·
[Contrôles des archives](../RELEASE.md#archives-de-sources-et-bannière-webp).

## P5.2.2 — Acceptée techniquement, intégrée et publiée sur dev

`clisati --version` affiche l’identifiant du build et le SHA Go sans accéder
aux données utilisateur. Deux workflows préparent les tests Go, la qualité,
la production snapshot et la qualification des quatre archives transférées
entre jobs. Le garde-fou de publication est testé sur des dépôts de
fixture et reste indépendant des workflows. Le job d’attestation est
réservé aux snapshots qualifiés de `dev`. Le mainteneur a activé le
signalement privé GitHub le 11 décembre 2026.
[Procédure de signalement](../../SECURITY.md).

Sur macOS ARM64 27.2.1, la suite Go a réussi avec les deux correctifs
maintenus. Le snapshot local `-dirty` a passé l’inspection des quatre
archives et la qualification native macOS ARM64 avec confinement vérifié.
Les versions GoReleaser de candidate et de stable ont été éprouvées
sur des tags synthétiques. Les scanners, actionlint et les refus du
garde-fou ont réussi dans leur périmètre documenté.

Le mainteneur a accepté P5.2.2 le 11 décembre 2026 et l’a intégrée
dans `dev` à `676415055c39cc1af39d53761b2b4d8fe47d66f6`. Les neuf
jobs du troisième run sur `build/p522-github-actions` ont réussi.
Le même SHA publié dans `dev` a obtenu dix jobs réussis, avec
l’attestation des quatre archives. Les qualifications natives des
snapshots couvrent macOS et Linux ARM64/AMD64.
[Preuves distantes](../RELEASE.md#qualification-p522) ·
[Matrice et périmètre](../COMPATIBILITY.md#p522-native).

La clôture définitive est publiée sur `dev` à
`8fb7371dacb89cf855fb61cc3d5e0fbbef4e7fc5`. Les dix jobs ont réussi.
Les deux premières tentatives du Snapshot ont été annulées faute de
runner macOS ARM64 disponible. La troisième a réussi et attesté les
quatre archives.
[Clôture et preuves](../RELEASE.md#cloture-p522) ·
[Protections et réserves](../DECISIONS.md#protections-p522).

## P5.2.3a — Acceptée, intégrée et publiée le 12 décembre 2026

Sur macOS ARM64 27.2.1, le snapshot `0.0.0-snapshot.8fb7371dacb89cf855fb61cc3d5e0fbbef4e7fc5-dirty`
a produit deux archives macOS signées et un PKG universel signé. Apple a
accepté le ZIP contenant les deux Mach-O et le PKG final. Le ticket du
PKG est joint et validé. Gatekeeper accepte le PKG en mode installation.
Le parcours version, aide, corpus, séance et persistance sur l’exécutable
ARM64 extrait a réussi avec réseau bloqué, `PATH` vide et données de test.
Le PKG a été inspecté et son binaire lancé après extraction.
Le mainteneur accepte le lot local sans réserve bloquante, y compris les
choix de construction et d’installation du PKG.
[Acceptation et réserves](../DECISIONS.md#acceptation-p523a) ·
[Preuves locales](../RELEASE.md#preuves-p523a) ·
[Limites par cible](../COMPATIBILITY.md#snapshot-signe-p523a).

Le mainteneur confirme neuf checks sur la branche de travail puis dix
jobs réussis sur `dev` à `6b64060de2bfbf1d7939874272f45f8f72517c8e`.
[CI](https://github.com/benabot/clisati/actions/runs/48972852264) ·
[Snapshot](https://github.com/benabot/clisati/actions/runs/48972852257) ·
[Attestation des quatre archives ordinaires](https://github.com/benabot/clisati/attestations/80254829).

## P5.2.3b — Qualification Apple distante définitivement acceptée

La revue indépendante du 12 décembre a conclu **ACCEPTABLE SOUS CONDITIONS**.
Le mainteneur a accepté les corrections SEC-01 à SEC-07 et intégré le lot
sur `dev` par fast-forward à `3f5e0ad`. Les neuf checks de la branche temporaire
et les dix jobs ordinaires de `dev` ont réussi.
[Preuves CI et Snapshot](../RELEASE.md#p523b-premiere-prevalidation).

Le build sans clé vérifie GoReleaser, le SHA et le workflow avant de transmettre
les entrées à un seul job protégé selon le mode. `prevalidate` s'arrête après
les gardes. `sign` précède deux qualifications natives sans clés et une
attestation de trois fichiers. Les neuf checks obligatoires et le Snapshot
ordinaire restent indépendants. Les cinq secrets sont temporaires.

Le premier job `prevalidate` a attendu l’approbation de `apple-signing` et
reçu le SHA de confirmation renseigné pendant l’attente. Il s’est arrêté
avec le code 127, car Go était absent du `PATH` de `xcode-27`. La correction
intégrée à `2e191be` prépare Go 1.27.5 dans `prevalidate`, `sign` et la
matrice `qualify`. Le 12 décembre, le mainteneur a accepté la
[prévalidation distante sans secrets](../RELEASE.md#p523b-prevalidation-acceptee)
et clôturé SEC-03 avec les réserves sur les refus testés localement.

Le 12 décembre, le mainteneur a accepté définitivement la qualification
technique sur `1552d65f9cd85cdccf62277415f5f93e013fa970`. Les deux
soumissions Apple ont été acceptées, le PKG a été staplé et validé, les
qualifications natives ARM64 et Intel ont réussi et les trois fichiers
finaux ont été attestés. Leurs SHA-256 téléchargés concordent avec le manifeste.
Le mainteneur confirme la fin de la campagne privée et la suppression des
cinq secrets et des trois variables temporaires.
[Preuves, sommes et nettoyage](../RELEASE.md#cloture-p523b).

La clôture documentaire est publiée sur `dev` à
`37f5df935d9933782947f6777b1302a21f6a1306`. Les dix jobs ordinaires
ont réussi et tous les jobs Apple ont été ignorés au repos. La branche
temporaire a été supprimée localement et à distance.
[Preuves finales](../RELEASE.md#cloture-p523b).

## P5.3a — Installation et recette locale, intégrée le 13 décembre 2026

Le générateur Homebrew rend un Cask à partir des quatre archives finales
vérifiées individuellement. Les deux archives macOS viennent de la chaîne
Apple et les deux ELF du Snapshot ordinaire. Le Cask de test porte son
propre nom. Le lien dans le préfixe est créé sans écrasement et le retrait
vise uniquement le lien de la recette installée.

L’installation Go distante du SHA historique réussissait et affichait
`dev (SHA unknown)`. Le correctif intégré récupère la version du module
téléchargé à partir des informations de compilation.
Un build depuis le checkout conserve `dev` et les métadonnées injectées
par GoReleaser restent prioritaires.

Le PKG de recette vérifie les collisions et la séquence numérique
Installer. La recette locale inspecte le PKG, exerce le garde sur des
fixtures et exécute le binaire extrait. La [matrice](../COMPATIBILITY.md#p53-installation)
distingue ces résultats des essais sur une machine propre.
[Procédure et validations](../RELEASE.md#p53a-installation).
Les qualifications réalisées après P5.3a et les validations de la
candidate sont suivies dans la [clôture de préparation](#p53--préparation-intégrée-et-tap-homebrew-stable-créé).

Sur la branche `build/p53-installation`, les neuf checks obligatoires
ont réussi sur `14f54b456f9fd02c9d305bfcb07cda03607c6bc2`.
[CI](https://github.com/benabot/clisati/actions/runs/49113227311) ·
[Snapshot](https://github.com/benabot/clisati/actions/runs/49113227224).
La revue de ce SHA a relevé une fenêtre entre le contrôle des chemins
et l’écriture privilégiée par Installer. Le correctif intégré exige
maintenant une chaîne protégée jusqu’au payload et au reçu. La recette
sans privilèges a vérifié les refus avec les droits Unix et les ACL
réels d’une arborescence synthétique. Le cycle privilégié avec reçu
reste à qualifier en P5.3b.
[Politique et limites du garde](../RELEASE.md#p53-pkg-trust).

P5.3a est acceptée et intégrée sur `dev` à
`1ef437e1254a51bfc021424072bb1a5571a76234`. La CI (4/4) et Snapshot
(6/6) ont réussi sur ce SHA. Apple snapshot qualification a été ignorée.
[CI](https://github.com/benabot/clisati/actions/runs/49120075956) ·
[Snapshot](https://github.com/benabot/clisati/actions/runs/49120075933) ·
[Apple snapshot qualification](https://github.com/benabot/clisati/actions/runs/49120075940).

## P5.3b.1 — Canaux natifs Debian ARM64, intégrée le 13 décembre 2026

Recette locale réussie sur une VM Debian 13.8 ARM64 dédiée et joignable
par SSH. Homebrew 7.0.21 a installé l’ELF statique du snapshot attesté
de `1ef437e` au préfixe standard. Le Cask de recette a passé le cycle
installation, réinstallation, révisions 1 → 2 et retrait, ainsi que les
collisions et la conservation d’un lien tiers. Go 1.27.5 a installé
le même SHA dans un `GOBIN` dédié et le binaire affiche la pseudo-version
du module. Les deux canaux ont passé la recette fonctionnelle dans un
espace réseau isolé et conservé les deux JSON synthétiques à l’octet près.

Le complément local du générateur cible une seule archive Linux pour
`clisati-test`. Il vérifie son attestation et son contenu. Les Casks
candidat et stable exigent les quatre archives finales. Le mainteneur a
accepté le lot, intégré le complément et le relevé, puis publié `dev`
à `1fa05f11b065970bac89fb9311f55b4ffec51055`. CI et Snapshot ont réussi
avec 4/4 et 6/6 jobs. Le workflow Apple a été ignoré conformément à
la politique d’autorisation.
[Preuves GitHub de l’intégration](../RELEASE.md#p53b1-integration).
La VM est démarrée et accessible par SSH avec élévation non interactive.
Le binaire Go de recette a été retiré après vérification de sa provenance.
Le tap de recette a été retiré et l’absence de confiance associée a été
confirmée. Les emplacements testés sont exempts d’installation Clisati.
Homebrew, Go, les JSON synthétiques et les preuves restent disponibles.
La qualification Linux AMD64 est consignée dans P5.3b.2. Homebrew et
PKG sur macOS propre et les canaux par tag restent à qualifier.
[Procédure et résultats](../RELEASE.md#p53b1-linux-arm64) ·
[Matrice](../COMPATIBILITY.md#p53b1-native).

## P5.3b.2 — Qualification native Linux AMD64 acceptée le 13 décembre 2026

Le workflow ponctuel cible un runner GitHub hébergé `ubuntu-24.04` X64.
Le dépôt, la branche et le SHA du push doivent correspondre à
l’autorisation `P53_QUALIFICATION_SHA`. Le snapshot à installer provient
du SHA source publié de P5.3b.1. Le ZIP et l’attestation de l’archive
AMD64 ont été vérifiés localement. Les deux révisions du Cask local ont
été générées depuis cette archive et les documents du checkout source.
Sur `d025f6f`, le premier run a vérifié la provenance et produit le
binaire Go natif. Il s’est arrêté sur une valeur vide omise dans les
métadonnées Go, avant la recette hors ligne et le cycle Homebrew.
Sur `0927a9c`, le deuxième run a validé le correctif Go, l’installation
native et la recette hors ligne. Homebrew 7.0.17 a refusé le Cask sans
confiance, puis le checksum volontairement incorrect après l’octroi
de la confiance ciblée. Le script a rejeté le libellé du second refus.
Le troisième run, sur `5b065f541ac1a27ae282d4c9ce3cf4f2c03e9f37`,
a réussi les 20 scénarios sur Ubuntu 24.04.5 LTS AMD64 natif avec
Homebrew 7.0.17 au préfixe standard et Go 1.27.5. Il valide les deux
correctifs, les collisions, les parcours hors ligne IPv4/IPv6 et TUI
sous PTY, la préservation des données synthétiques et le nettoyage.
Le mainteneur a accepté P5.3b.2 et l’a intégrée et publiée sur `dev`
à `850aa08` le 13 décembre 2026. La recette porte sur le Cask local `clisati-test` et
`go install` par SHA. Les canaux publics par tag seront qualifiés
lors des campagnes de distribution.
[Première tentative](https://github.com/benabot/clisati/actions/runs/49141920100) ·
[Deuxième tentative](https://github.com/benabot/clisati/actions/runs/49143940510) ·
[Qualification réussie](https://github.com/benabot/clisati/actions/runs/49146306248/job/151182675224) ·
[Bilan et limites](../RELEASE.md#p53b2-linux-amd64).

## P5.3b.3 — Qualification native macOS définitivement acceptée

La première campagne macOS a validé 20/20 scénarios sur chacun des deux
runners natifs au commit `6fa8a5c9b5258d62e7d32cdd997421d160e7b18d`.
Les deux jobs utilisaient macOS 15.8.3 (24H241), Homebrew 7.0.19 et
Go 1.27.5. Le Cask local `clisati-test` a été qualifié au préfixe
`/opt/homebrew` sur ARM64 et `/usr/local` sur Intel, avec les archives
Apple de `1552d65`. Le canal `go install` a été qualifié par SHA à
`850aa08`. Le job Linux AMD64 a été ignoré conformément à la sélection.
[Run 49154410145](https://github.com/benabot/clisati/actions/runs/49154410145) ·
[Résultats et limites](../RELEASE.md#p53b3-macos).

La clôture de P5.3b.3 est intégrée et publiée sur `dev` à `c832a94`.
Les binaires installés par Homebrew se sont exécutés avec l’attribut
`com.apple.quarantine` présent sur les runners. Restent à qualifier le PKG et les reçus Installer, les
collisions PKG/Homebrew, Gatekeeper après un téléchargement utilisateur
normal sur un macOS propre, la compatibilité effective avec macOS 13,
les canaux publics par tag et la release candidate.
[Matrice de compatibilité](../COMPATIBILITY.md#p53b3-native).

## P5.3b.4 — Qualification native du PKG sur APFS isolé

Le [workflow ponctuel](../../.github/workflows/installation-qualification.yml)
propose une campagne `pkg` sur macOS 15 ARM64 et Intel. Les deux ZIP et
les attestations des entrées ont été vérifiés localement. Le PKG signé
de `1552d65` est antérieur au garde. Les cinq PKG non signés de recette
embarquent le garde courant et le même universel issu des deux archives
Darwin de `c832a94`. Sur macOS 27.2.1 ARM64, les deux universels extraits
ont passé la recette hors ligne et les cinq gardes ont passé les fixtures.

### Premier run et préparation APFS du 14 décembre 2026

Sur `cf1873d`, les deux jobs du [run 49257576546](https://github.com/benabot/clisati/actions/runs/49257576546)
ont échoué après un refus vérifié du vrai Installer sur le volume de
démarrage. Le garde refuse `/usr/local/bin` en mode 0775 sur les deux
runners macOS 15.8.3. Le Cask Intel installé en premier a été préservé.
Les installations positives n’ont pas été atteintes.

### Deuxième campagne et correctif local du 14 décembre 2026

Sur `e576c27`, les deux jobs du [run 49264081312](https://github.com/benabot/clisati/actions/runs/49264081312)
ont vérifié les références et construit les cinq recettes. La commande
`hdiutil create` a rejeté `-format UDRW` pour une image vierge. Aucun
montage, aucune interrogation d’Installer sur l’admissibilité de l’image.

### Troisième campagne, 14 décembre 2026

Sur `1805750`, les deux jobs du [run 49272947254](https://github.com/benabot/clisati/actions/runs/49272947254)
ont créé, monté, identifié puis nettoyé leur image APFS. La racine,
initialement `501:20 0755`, a été vérifiée `root:wheel 0755` après
initialisation. La première liste de reçus de l’image (`--pkgs`) a renvoyé
1 avant la consultation des destinations Installer. Le code seul ne
permet pas d’établir la cause.

### Quatrième campagne et clôture technique, 14 décembre 2026

Sur `c91b309`, Installer a admis les six PKG et `--pkgs-plist` a confirmé
l’inventaire initial vide. Les deux jobs natifs macOS 15.8.3 (24H241)
ont réussi **27/27 scénarios chacun**, dont l’installation du PKG
historique signé, le cycle des cinq recettes avec garde, la vérification
des reçus et BOM réels, les refus ciblés et les retraits. Le volume de
démarrage a été préservé et les images ont été supprimées.
[Preuves GitHub et protocole](../RELEASE.md#p53b4-cloture-apfs).

La qualification APFS isolée est clôturée et intégrée sur `dev` à
`8e379fc`. La CI et Snapshot ont réussi, avec attestation des quatre
archives. Les jobs Apple ont été ignorés conformément à la politique.
[Preuves d’intégration](../RELEASE.md#p53b4-integration).
La recette essentielle sur un volume de
démarrage macOS récent et propre relève de la qualification du PKG de
la candidate. Les essais complémentaires peuvent suivre P5.3b.5 et P5.4.
La publication du canal PKG dépend de la qualification du véritable
produit candidat signé et notarisé.
[Décision de périmètre](../DECISIONS.md#decision-p53b4-apfs) ·
[Couverture et limites](../COMPATIBILITY.md#p53b4-native).

## P5.3 — Préparation intégrée et tap Homebrew stable créé

La préparation P5.3 est intégrée à `1f313182bcef60f8744b387d2271d1810e31e091`
sur `dev`. Le 14 décembre 2026, la CI a réussi (4/4 après relance du runner
macOS ARM64) et Snapshot a réussi (6/6 avec attestation). Le workflow Apple
a été ignoré conformément à sa politique. La branche de travail distante
`build/p53-installation` a été supprimée.
[Preuves d’intégration](../RELEASE.md#p53-cloture-preparation).

Le [tap stable public](https://github.com/benabot/homebrew-tap) est initialisé
et protégé sur `main`, au commit `d52ff4f12fbf54918de2b8d0a303d9564f831f9f`.
Il attend son premier Cask. `benabot/tap/clisati` reçoit le Cask stable.
La candidate RC2 est distribuée par le tap distinct
`benabot/clisati-rc/clisati-rc`. `benabot/clisati-test`
sert aux recettes locales versionnées. La procédure manuelle vérifie
le canal autorisé, puis génère le Cask à partir des quatre fichiers
publics aux SHA-256 et provenances liés au tag et au commit.

Les contrôles locaux couvrent le générateur, le garde, la syntaxe Ruby
et les quatre URL par canal public sur données synthétiques.
La [qualification du tap public RC2](../RELEASE.md#publication-homebrew-rc2)
couvre macOS et Linux sur ARM64 et AMD64. La publication stable relève de P6.6.
[Procédure et reprise](../RELEASE.md#p53b5-tap) ·
[Résultats et limites](../COMPATIBILITY.md#p53b5-checks).

## P5.4 — Préparation qualifiée en natif et intégrée dans dev

Sur `build/p54-debian`, nFPM 2.49.2 encapsule les binaires Linux attestés du
snapshot `1f31318` en paquets `clisati` ARM64 et AMD64. L’inspection Debian
compare tous les fichiers aux octets vérifiés du snapshot. Les versions
`~p54` servent aux recettes dpkg et APT. Le binaire conserve son identité
de snapshot complète. Le seul script mainteneur protège les destinations
du paquet avant déballage.

La recette Debian 13.8 ARM64 a réussi avec dpkg et APT. Le binaire installé
a passé les contrôles hors ligne et PTY. La coexistence avec le Cask de
test et `go install` a préservé les données synthétiques. Les trois
installations de recette ont été retirées. La VM conserve ses outils et
les relevés de P5.3b.1 et P5.4.

Le 14 décembre 2026, la campagne ponctuelle `deb` a réussi dès sa
première tentative sur Ubuntu 24.04.5 LTS AMD64, au commit
`8888829aa182f93ec88b09aa5e9a23d22d09727d`. Les preuves ARM64 et AMD64
clôturent le périmètre de préparation. Le lot est publié dans `dev` à
`6f40eb5`. Les paquets qualifiés servent à la recette
à partir du snapshot. L’étape de finalisation P5.2 intègre le
constructeur. Les paquets du tag candidat devront être construits,
attestés et qualifiés avant publication définitive.
[Clôture et preuves](../RELEASE.md#p54-cloture-native) ·
[Résultats par cible](../COMPATIBILITY.md#p54-debian-native).

## Optimisation CI — intégrée et qualifiée

Le 14 décembre 2026, les neuf contrôles obligatoires ont réussi
sur `347843209c6314548ec59cd1e277addecf1e53dc` avant sa promotion
fast-forward dans `dev`. Les six jobs Snapshot de `dev` ont réussi en
2 min 08 s et les quatre archives ont été attestées. Le push de `dev`
n’a pas relancé les quatre jobs CI. Apple a été ignoré conformément à
sa politique. La suite Python locale du lot a réussi 83 tests sur 83.
[Runs et attestation](../RELEASE.md#ci-qualification-optimization).

## P5.2 — Chaîne de release intégrée dans dev

Le workflow de tag protégé issu de `release/pipeline-finalization`
construit quatre archives, reprend la chaîne Apple pour les exécutables
macOS et le PKG, puis construit les deux paquets Debian à partir des
exécutables Linux déjà qualifiés. Les qualifications natives, les IDs
d’artefacts et les SHA-256 sont vérifiés avant l’attestation. Le job
GitHub Releases est protégé séparément. Il contrôle l’accord pour le
tag, le SHA et le canal, la provenance du lot et l’inventaire complet
du brouillon avant publication.

La candidate a publié quatre archives, deux `.deb` directs
et `checksums.txt`, avec un PKG produit pour sa qualification distincte
sur macOS propre. Les releases stables ajoutent le PKG à ces sept
fichiers. Les taps restent sur la procédure manuelle et Go utilise le
module public. Les vérifications locales initiales ont réussi avec les
tags de fixture candidat et stable, 92 tests Python des scripts GitHub et
15 tests Cask, des paquets de fixture et des doublures sans identités Apple.

Le 14 décembre 2026, les neuf contrôles requis ont réussi sur
`7eda496e7048b69b67373b7351ce736c38ced155` avant promotion dans `dev`.
Snapshot 44 a réussi ses six jobs sur ce SHA. L’attestation des quatre
archives a été vérifiée. Le workflow privilégié a ensuite réussi sur
le tag RC2 autorisé.
[Preuves ordinaires](../FINAL_DIFFERENTIAL_AUDIT.md#preuves).

L’[audit différentiel final](../FINAL_DIFFERENTIAL_AUDIT.md) conclut
**NO GO avant tag** sur `7eda496`. Le lot de remédiation FD-01 à FD-04
a été intégré sur le SHA de la candidate `6139de0`. La recette du PKG
candidat et l’adaptation de l’inventaire stable figurent dans la
clôture du 16 décembre.
[Remédiation](../FINAL_AUDIT_REMEDIATION.md) ·
[Qualification de la RC2](../RELEASE.md#qualification-publique-rc2) ·
[Clôture P5](../RELEASE.md#cloture-p5).

## Historique des jalons P0 à P2

P2.6 est terminée, validée sur macOS avec Ghostty et publiée sur `dev` à
`91efab0`. [Rapport de recette et réserves](../P26_FINAL_ACCEPTANCE.md)

P2.4 est publiée à `f096eec` après huit tests manuels
réussis dans Terminal.app.
P1.1 comprend le stockage initial (`25c344b`) et les corrections de
`fix/progress-storage-hardening`, acceptées après revue. La migration V2
complète reste à réaliser. P1.2 comprend l'implémentation `e7b4170` et les tests
complémentaires `a60c819`, sur `fix/training-recording`, depuis `dev` à `1f61cb9`.
Son intégration et sa publication sont réalisées dans `dev` à `be2bf2b`.
P1.3 est terminée et validée sur `fix/exercise-correction` depuis cette base.
Son intégration et sa publication sont réalisées dans `dev` à `db40d00`.
P1.4 est intégrée et publiée à `ef9b0a5`, après validation humaine et recette
réelle dans Terminal.app sous macOS. Le cadrage P2.0 décrit ci-dessous est
approuvé le 8 novembre 2026 pour commit, intégration par fast-forward dans `dev`
et publication de `origin/dev`. Cette finalisation est réalisée à `91f13c6`.
P2.1 part de cette base sur `feat/pedagogical-metadata`. La validation humaine
du 8 novembre 2026 autorise son commit, son intégration par fast-forward dans
`dev` et sa publication sur `origin/dev`, en conservant la branche de travail.
P2.1 est intégrée et publiée à `ab2096c`. P2.2 est intégrée et publiée à
`3ecdf9c`, après recette manuelle du 9 novembre 2026. P2.3 part de cette base
sur `feat/cli-preferences`. Après six tests manuels validés le 9 novembre
2026, elle est intégrée et publiée sur `dev` à `1e0c396`.

## Implémentation actuelle

L’interface présente Clisati comme un outil d’entraînement local au terminal.

- Module `github.com/benabot/clisati` à la racine et point d’entrée `cmd/clisati/`.
- Le corpus publié depuis `ef5d6ba` compte
  446 exercices dans 13 chapitres, avec 149 Beginner, 169 Intermediate et
  128 Advanced. [Rapports par jalon](../CURRICULUM.md#enrichissement-par-lots)
- La base publiée à `d8b383a` inclut les neuf exercices de navigation et
  flux et porte le corpus à 262 exercices.
  [Rapport du lot](../CORPUS_P25_UNIX_BASICS_FLOWS.md)
- La base publiée `dev` à `c9ad59c` compte 253 exercices. Elle inclut
  les 13 ajouts en fichiers, permissions, processus et environnement.
  [Rapport du lot](../CORPUS_P25_UNIX_SAFETY_PROCESSES.md)
- La base publiée `dev` à `0178ab9` compte 240 exercices dans 13 chapitres.
  Elle inclut les 48 exercices sans module tiers du chapitre 14.
  [Rapport du chapitre 14](../CORPUS_P25_UNIX_TEXT.md)
- La base `dev` à `b3f2556` compte 192 exercices dans 12 chapitres. Elle inclut
  les 31 exercices de `01` intégrés à `a6af7b4`.
  [Rapport de la vague 3](../CORPUS_P25_WAVE3.md)
- La vague 2 publiée à `fd37fe4` comptait 169
  exercices. La vague 1 en comptait 121 à `f97718a` et le lot 2 en comptait
  75 à `4320650`. [Rapport de la vague 2](../CORPUS_P25_WAVE2.md)
  Les rapports des [lots 1](../CORPUS_P25_LOT1.md) et
  [2](../CORPUS_P25_LOT2.md) recensent les ajouts et validations.
  Les dix chapitres du corpus de référence P2.1 restent des fixtures de test.
- Le démarrage direct CLI et TUI choisit le premier chapitre textuel éligible.
  Avec les préférences initiales, `00-premiers-pas` propose un premier lot
  de six parmi ses douze exercices Unix textuels de niveau Beginner.
- Les choix QCM sont désormais affichés aussi en CLI texte ; la saisie reste un
  libellé ou une variante acceptée, sans nouveau système de correction.
- Corpus exclusivement intégré depuis P0.1 ; aucun chargement automatique des
  anciens YAML utilisateur, même lorsqu'ils sont invalides.
- Commandes publiques `chapters`, `train [chapter-id]`, `stats`, `reset --yes`
  et `prefs`, avec `--progress`, l'aide et la complétion standard Cobra.
  `train` accepte les choix ponctuels `--difficulty`, `--mode` et `--all`.
- Anciennes commandes `init`, `scan`, `generate`, `directory`, `search`, `show`
  et option `--config` retirées ; elles produisent désormais une erreur.
- Accueil TUI : Start training, Browse chapters, Keyboard shortcuts, My progress,
  Preferences et Quit.
- Accueil adaptatif Slant Spectrum avec palettes claire et sombre, version
  compacte et menu seul selon l’espace disponible. [Charte](../BRAND.md).
- Deux moteurs d'entraînement conservés : texte dans la CLI/TUI et capture réelle
  dédiée. La TUI revient automatiquement à l'accueil après le mode de capture.
- Chaque réponse soumise est enregistrée en JSON v1. Le stockage renforcé
  en S1 et S2 distingue lecture compatible et autorisation de mutation.
  Le dossier XDG sélectionné contient par défaut la progression et les
  préférences. `cli-drill/` reste utilisé sur place s’il est seul. [Compatibilité](../CLISATI_TRANSITION.md#compatibilite-p432).

### P0.1 — Corpus intégré exclusif, intégrée dans `dev`

Le chargeur partagé `loadChapters` lit uniquement le système de fichiers
embarqué transmis par `data.Chapters()`. Les anciens YAML ne remplacent ni ne
complètent le corpus et ne sont ni déplacés, ni convertis, ni supprimés.
Un chapitre présent seulement dans le dossier utilisateur est indisponible.

### P0.2 — Surface dotfiles retirée, intégrée dans `dev`

Le câblage Cobra, les aides et l'interface TUI ne lisent plus de configuration
TOML, n'exposent plus d'annuaire, de scan ou de génération et ne présentent plus
les messages d'installation des dotfiles. Les diagnostics et chemins associés
ont été retirés de l'interface, sans supprimer les fichiers utilisateur.

Lors de P0.2, Start training choisissait le premier chapitre textuel non vide,
soit `02-navigation-shell`, et ouvrait directement l'exercice. Si aucun chapitre
textuel n'est disponible, il ouvre le navigateur sans forcer la capture brute.
Le chapitre sélectionné reste cohérent avec la liste lors des retours arrière.
`train` sans identifiant choisissait le premier chapitre intégré, alors celui
des raccourcis. Depuis P2.2, ces deux accès ouvrent le nouveau
premier chapitre `00-premiers-pas`, sans changer leur code de sélection.

Depuis P1.4, Keyboard shortcuts donne accès au moteur existant. Dans le
corpus actuel, un seul chapitre contient des exercices de capture. Avec la
sélection P2, le lancement direct suppose des captures éligibles, des
exercices à proposer et un terminal compatible. Si plusieurs chapitres sont
éligibles, le navigateur les liste. Sans chapitre éligible, il affiche
un diagnostic. La sélection conserve les indices du corpus complet.
À l'époque de P0.2/P1.4, les familles pédagogiques n'étaient pas encore
annotées ; P2.1 a depuis ajouté ces métadonnées. Les raccourcis uniquement
textuels des chapitres mixtes, comme Micro, ne sont pas ajoutés à cette vue
de capture. Browse chapters restaure la liste complète.

Les filtres reçoivent leurs lettres et le retour arrière avant les raccourcis
globaux. Entrée applique le filtre, puis permet de choisir ; Échap annule la
saisie ou efface le filtre appliqué avant de quitter le navigateur. Les pieds
de page reflètent ces contextes. Les dimensions de liste réservent l'espace du
titre, du pied de page et du padding pour éviter un écran tronqué.

My progress réutilise les statistiques existantes, sans compteur d'annuaire.
Aucun schéma, clé, compteur ou mécanisme de sauvegarde de progression n'est modifié.

### P0.3 — Internes hérités retirés, intégrée dans `dev`

À l’issue de P0.3, l’architecture conservait six packages internes
(`app`, `chapter`, `exercise`, `progress`, `tui` et `xdg`).
Voir l’[architecture](../ARCHITECTURE.md) pour les packages actuels.
Les cinq packages `detect`, `catalog`, `config`, `markdown` et `shell/zsh`,
leurs tests et leurs fixtures exclusivement internes ont été supprimés.
Aucun composant actif ne dépend plus du scanner, du parseur utilisateur ou du catalogue.

`chapter` conserve le chargement YAML (`Load`, `LoadFS`) et sa validation.
La génération, la conversion vers le catalogue et les lecteurs/écrivains de
répertoires externes ont été retirés. `Item.Type` est une chaîne conservant
les valeurs pédagogiques existantes ; la provenance `Source`, absente du corpus
intégré et utilisée seulement par le catalogue, a été retirée du modèle Go.
Aucun YAML intégré ni identifiant n'est modifié.

`xdg` ne résout plus que le chemin de progression, toujours
`$XDG_DATA_HOME/cli-drill/progress.json` ou, par défaut,
`~/.local/share/cli-drill/progress.json`. Les anciens chemins TOML/YAML ne sont
plus résolus par la production. Les tests construisent seuls leurs fixtures héritées.
La dépendance `BurntSushi/toml` a été retirée ; aucune version conservée ne change.

Dans `app` et `tui`, seuls des helpers et une option interne sans consommateur
réel ont été retirés ; un helper réservé aux tests a été déplacé dans les tests.
Le rendu, les parcours actifs, les moteurs, les contrôles techniques du terminal
et le stockage JSON restent inchangés. Aucun fichier utilisateur n'est lu,
déplacé, converti ou supprimé par cette refactorisation.

### P1.1 — Stockage de progression terminé, intégré localement dans `dev`

Sur la base P0.3, `Save` tronquait directement le fichier cible ; `Load`
acceptait `null` et des versions non prises en charge. Ces défauts sont corrigés.
Le stockage sérialise le même JSON version 1, indenté et terminé par un saut de
ligne, puis écrit un fichier temporaire dans le répertoire de destination.
Les permissions POSIX, la synchronisation du fichier (`Sync`) et sa fermeture
sont traitées avant le remplacement par `Rename`, atomique sur les Unix ciblés.
Un échec avant ce remplacement laisse le dernier fichier valide intact ; les
temporaires sont nettoyés sur les sorties d'erreur traitées. Si le système
refuse aussi leur suppression, cette erreur est retournée avec l'erreur initiale.

Un fichier absent produit l'état vide historique sans écriture. Les champs
optionnels absents gardent les valeurs par défaut existantes, dont la version 1
si elle est omise et une table de scores vide si elle est absente ou `null`.
Un JSON invalide, un objet racine `null`, une version autre que 1 ou une erreur de
lecture produisent une erreur contextualisée. `Save` refuse aussi de remplacer
un fichier existant illisible, invalide ou non pris en charge, même si l'appelant
lui fournit un état vide. Les identifiants et résultats des exercices retirés
restent présents après sauvegarde et rechargement.

La revue de `25c344b` a exposé des `null` structurels acceptés silencieusement,
le remplacement des fichiers en lecture seule et une couverture insuffisante
de `Sync`/`Close`. P1.1b rejette une version explicitement `null`, les scores
`null`, leurs compteurs `null`, un `streak` `null` et les acquisitions `null`
dans une liste. Les champs omis, les scores partiels et les conteneurs v1
`completed_exercises`/`chapter_scores` à `null` restent admis ; `last_session`
reste nullable. La validation typée existante continue à refuser les mauvais
types. Aucun schéma ni état historique valide n'est converti par migration.

Les nouveaux JSON ont le mode `0600` ; les bits POSIX d'un fichier existant sont
conservés. Avant remplacement, P1.1b ouvre la cible existante en écriture sans
troncature ni création, puis la referme ; un refus ou une erreur de fermeture
arrête la sauvegarde. Les destinations non régulières, notamment les liens
symboliques, sont refusées explicitement pour éviter de remplacer le lien à la place de sa
cible. Aucun schéma, chemin, score ou déclenchement de sauvegarde CLI/TUI ne
change. `reset --yes` conserve sa suppression explicitement demandée.

Garanties limitées aux fichiers locaux sous macOS et Linux, avec un seul
écrivain. Le remplacement change l'inode : les ACL, attributs étendus et autres
métadonnées spécifiques ne sont pas recopiés. Pas de verrouillage concurrent,
de synchronisation du répertoire ou de garantie contre une coupure électrique.
Un arrêt brutal empêchant les nettoyages peut laisser un temporaire voisin,
qui n'est jamais chargé comme progression ni purgé automatiquement.

L'injection de `Sync` et `Close` est privée et passée par appel au helper de
remplacement, sans état global mutable ni abstraction générale de fichiers.
Le nettoyage ferme toujours le vrai descripteur, même après une erreur injectée.

### P1.2 — Enregistrement des entraînements terminé et validé

L'audit sur `1f61cb9` a reproduit trois défauts : `tui.answerOrAdvance`
évaluait les réponses et le bilan sans mettre à jour la progression ;
`app.runTraining` sauvegardait seulement à la fin et perdait les réponses déjà
validées en cas d'erreur de lecture ; un EOF textuel vide créait une tentative
incorrecte. Les parcours clavier de Browse chapters et Keyboard shortcuts
délèguent au moteur CLI et héritaient de sa sauvegarde tardive.

`progress.RecordAnswer` partage uniquement l'enregistrement : charger l'état
v1 courant, appeler `MarkCompleted`, puis `Save`. Cette fonction concrète est
commune aux moteurs texte et clavier CLI et au texte Bubble Tea. Elle ne renvoie
un état utilisable qu'après sauvegarde réussie. Le stockage P1.1, ses protections,
ses chemins et son contrat à un seul écrivain sont conservés.

Règles conservées : une soumission correcte ou incorrecte ajoute une tentative,
une réponse correcte ajoute un succès et l'acquis `chapter-id/item-id` reste
unique. Les retries et nouvelles séances ajoutent des tentatives légitimes ;
les scores et identifiants retirés restent stockés. Le bilan de séance en mémoire
reste distinct des compteurs cumulés. Aide, solution, feedback et navigation ne
sont pas enregistrés. Un texte non vide suivi d'EOF est soumis une fois ; un
EOF vide abandonne sans écriture.

Choix explicité pour les validations vides : Entrée seule, espaces et fins de
ligne ne soumettent pas de réponse, dans les deux interfaces. Cela évite les
tentatives fictives sur la question suivante lors d'Entrées répétées. Les octets
de contrôle historiquement acceptés comme réponses textuelles, dont `Ctrl+L`,
ne sont pas effacés par ce filtre. P1.2 n'a pas modifié la normalisation
ni les réponses admises ; la correction est traitée séparément par P1.3.

La sauvegarde a lieu avant le feedback et avant la lecture suivante. Esc et
Ctrl+C abandonnent la saisie courante ; les réponses déjà sauvegardées restent
disponibles après retour au chapitre, menu, sortie et redémarrage. La CLI
textuelle conserve sa lecture par ligne : Esc peut nécessiter Entrée avant
d'être traité ; Ctrl+C natif peut interrompre le processus. Aucun passage
supplémentaire en mode brut ni gestionnaire de signal n'est ajouté.

La CLI remonte toute erreur de lecture ou sauvegarde. La TUI affiche le
diagnostic dans les vues existantes ; en cas d'échec, elle garde la réponse
éditable et n'avance ni le bilan ni la progression affichée. Entrée permet
de réessayer après correction de la cause, sans double comptage. Quitter à ce
stade ne sauvegarde pas la réponse en échec : aucun journal ni rejeu implicite
n'est ajouté. Une consultation ou un abandon sans réponse ne crée pas de JSON.

### P1.3 — Correction terminée et validée

L'audit sur `be2bf2b` a reproduit des faux positifs dans le comparateur commun :
`bat readme.md` pour `bat README.md`, `ls -a` pour `ls -A`, motifs de recherche
ou commandes de casse différente, espaces comprimés dans les guillemets,
pipes cités/échappés et séparateurs Unicode ou sauts de ligne confondus.
Les réponses principales, variantes YAML et bonnes/mauvaises options des QCM
étaient déjà reconnues ; aucun faux négatif du corpus n'a été confirmé.

`chapter.Item.MatchAnswer` sélectionne la règle pure de `exercise` pour les
deux moteurs CLI et la TUI, à partir des métadonnées existantes :

- `simple-shell-sim` conserve la casse. Seuls les espaces ASCII/tabulations
  entre mots simples et autour de pipes simples sont normalisés. Les mots
  de cette tolérance se limitent aux lettres/chiffres ASCII et `_-./:=`.
  Guillemets, échappements, expansions, redirections, `||` et autres syntaxes
  sortent de cette tolérance et sont comparés littéralement.
- `key-sequence` et les réponses textuelles de type `shortcut` conservent les
  octets de contrôle et les notations `Ctrl+A`, `^A`, `control-a`, `ctrl a`.
  Les lettres seules restent distinctes de Ctrl et respectent leur casse ;
  les séparateurs malformés tels que `ctrl++a` ne sont plus admis implicitement.
- Les noms pédagogiques `tool`/`concept` gardent une tolérance de casse limitée
  aux noms nus ASCII (lettres, chiffres, tiret, souligné). Les phrases, chemins
  et commandes ne bénéficient pas de cette tolérance. Une variante de contrôle
  explicitement admise, comme `Ctrl+R` pour Atuin, conserve ses notations clavier.
- Les autres réponses, dont les alias, fonctions et workflows textuels,
  sont littérales. Aucune équivalence supplémentaire n'est inventée ;
  les variantes déclarées, dont `MarkEdit`, restent acceptées.

Les espaces, tabulations de bord et fins de ligne de saisie restent tolérés,
sans supprimer un caractère final échappé. Le traitement des octets et notations
clavier conserve ses règles antérieures, notamment pour `Ctrl+I`.
Une réponse vide ne peut pas correspondre à une
variante vide. Les 68 exercices et toutes leurs variantes sont testés sans
modifier le YAML, les identifiants ou le contenu pédagogique. Des variantes
sémantiquement équivalentes mais non déclarées peuvent rester refusées,
notamment les changements de présentation des commandes complexes ou de
casse des libellés de workflow (`Marked 2` reste une formulation littérale).
Le cas `marked 2` refusé pour le nom d'application `Marked 2` est reporté
explicitement à P2 ; aucune réponse YAML n'est ajoutée dans P1.3.

Les tests ciblent casse, espaces significatifs, opérateurs, redirections,
guillemets, échappements, options, raccourcis et les parcours réels CLI/TUI.
Ils vérifient les scores et acquis exacts sur une progression v1 synthétique
avec historique, le rechargement et l'absence de double compte du feedback.
Sept mutations ciblées ont été détectées avec des overlays temporaires Go.
Le stockage et `progress.RecordAnswer`, la capture, la navigation, le schéma
JSON v1 et les dix YAML intégrés ne sont pas modifiés ; aucune dépendance
ni version supplémentaire n'est introduite.

Après revue, les deux anomalies importantes sont corrigées : les collages
multilignes sont refusés avant leur conversion en espaces par Bubbles ;
un diagnostic apparaît dans le champ, la saisie existante est conservée et
Entrée ne soumet rien tant qu'elle n'est pas corrigée. Les collages du terminal
et de `Ctrl+V` suivent ce contrôle, avec un message Bubble Tea privé pour le
presse-papiers. La bibliothèque `atotto/clipboard`, déjà présente, devient
une dépendance directe sans changement de version ni ajout de bibliothèque.
Les tabulations de bord non échappées sont acceptées dans les réponses
textuelles, y compris les variantes shell citées. Les tests ciblés couvrent
le refus sans écriture du JSON initial, la reprise après édition, les deux
interfaces et la préservation des tabulations significatives et de `Ctrl+I`.

Validation exécutée : `go test -count=1 ./...`, `go vet ./...`, `-race -count=1`
sur `app`, `tui`, `progress`, `chapter` et `exercise`, formatage Go et diff.
Un essai du binaire en CLI puis en TUI sous pseudo-terminal sur le chapitre
`07-lecture-preview` donne les mêmes six tentatives, cinq succès et acquis
exacts ; `bat readme.md` est refusé, la sortie TUI normale fonctionne.
Après corrections de revue, un nouvel essai sous pseudo-terminal confirme
l'acceptation d'une tabulation de bord, le refus multiligne avec diagnostic
et JSON inchangé, puis la reprise avec une seule sauvegarde et la sortie normale.
Ces essais utilisent exclusivement des progressions temporaires synthétiques ;
ils ne constituent pas une validation de tous les terminaux physiques.

### P1.4 — QCM TUI et accès direct aux raccourcis, terminée et validée

Les cinq exercices `multiple-choice` intégrés affichent tous leurs choix dans
l'écran d'entraînement existant. Le premier est sélectionné à l'ouverture ;
le marqueur `>` reste visible sans couleur. Flèches haut/bas et j/k déplacent
la sélection, bornée aux extrémités. Entrée soumet le libellé choisi à
`chapter.Item.MatchAnswer`, puis `progress.RecordAnswer`, sans modifier ces
mécanismes P1.1–P1.3. Le feedback affiche la correction et l'explication ;
Entrée poursuit normalement. Échap revient à la fiche et Ctrl+C quitte, sans
enregistrer le choix non soumis. La sélection repart du premier choix à chaque
exercice ou relance. Les collages ne déplacent pas la sélection.

Keyboard shortcuts évite le sélecteur et la fiche intermédiaires lorsqu'un
seul chapitre de capture existe, en réutilisant la délégation déjà employée
par la fiche chapitre. Start training garde le démarrage textuel existant ;
Browse chapters conserve l'exploration et les fiches. Le moteur de capture et
le retour automatique à l'accueil sont conservés.

Tests ajoutés : chaque proposition des cinq QCM, bonne/mauvaise réponse,
explication, navigation, bornes, feedback sans double compte, interruptions
avant/après réponse, erreur de sauvegarde et nouvelle tentative, transitions
vers les autres types textuels et relance. Les parcours clavier avec zéro,
un ou plusieurs chapitres restent couverts. Toutes les progressions sont temporaires.
`go test -count=1 ./...`, `go vet ./...`, contrôle du formatage Go et
`git diff --check` réussissent.

Essais du binaire sous pseudo-terminal à 100×35, avec et sans couleur : QCM
correct/incorrect, flèches et j/k, explication, continuation, Ctrl+C sans tentative
fictive, scores relus, lancement direct de la capture, Ctrl+A réellement reçu et
Échap vers l'accueil. Les attributs terminal sont restaurés hors du bit d'état
macOS `PENDIN` déjà documenté ci-dessous. Ces essais ne valident pas Terminal.app.

La recette Terminal.app rapportée par l'utilisateur avant P1.4 a validé bannière,
palette, navigation, aide complète, footer compact aux dimensions testées,
redimensionnement, thèmes, progression et capture. Aucun travail de layout n'est
engagé ici.

La recette réelle des nouveaux comportements dans Terminal.app sous macOS est
validée par l'utilisateur le 8 novembre 2026 : les huit tests manuels ont réussi,
couvrant l'affichage des QCM, la navigation entre propositions, les bonnes et
mauvaises réponses, l'enregistrement unique, l'interruption sans comptage,
l'accès direct à Keyboard shortcuts, la capture des touches et la restauration
du terminal. Aucun défaut bloquant ou important n'a été constaté. Cette validation
clôture P1.4 et la phase P1 (stockage, enregistrement, correction et TUI).

À la clôture de P1.4, le corpus YAML, les dépendances, le README et les
mécanismes de correction et de stockage étaient inchangés. L'affichage des
choix en CLI texte a ensuite été livré en P2.2.

## Limites encore présentes

Le corpus actif de P2.2 retire alias/fonctions personnels, scan/génération,
applications graphiques et questions redondantes. Les anciennes leçons conservées
comme fixtures ne sont jamais chargées en production. La recette manuelle valide la lisibilité et la qualité pédagogique de ce lot.
La recette P2.6 fournit deux mesures de durée. La durée sur d'autres
parcours reste à mesurer en usage. Le README actuel a déjà été simplifié
et présente l'entraînement de `dev`. La refonte publique EN/FR relève de P6.

Avant P2.1 (base `91f13c6`), `chapter.Item` n'avait pas de difficulté ni de liste
de modules et les chapitres n'avaient pas de famille ou d'ordre déclaré.
P2.1 ajoute ces métadonnées, P2.3 enregistre les préférences et P2.4 utilise
les deux pour préparer les séances.

Défauts connus encore au backlog :

- `streak` non mis à jour, `last_session` sans curseur de reprise.
- Les diagnostics et les contrôles de capacités du terminal gardent des cas
  différés au backlog. La capture dépend des touches transmises par l'émulateur
  et le système.

## Vision décidée et travaux suivants

**Clisati — Make your terminal second nature.** La [spécification](../SPEC.md)
organise un corpus vérifié en Unix & Shell Fundamentals, Keyboard Shortcuts,
Modern CLI & macOS, avec contexte portable/BSD/macOS/GNU/Linux/tiers explicite.
Les sessions visent cinq à dix minutes, sans détection d'outils installés.
Le périmètre P2 enseigne les commandes Unix, shells, raccourcis du terminal et
outils CLI ; la famille macOS ne justifie pas de leçons sur les logiciels graphiques.

La [décision V2](../DECISIONS.md#2026-11-07--cli-drill-v2--corpus-integre-et-retrait-des-dotfiles)
conserve intégralement les anciennes données JSON/YAML/TOML. Leur abandon
fonctionnel n'autorise aucune purge, réécriture ou migration automatique.
Les vérifications techniques du terminal restent requises ; les deux moteurs
et le fonctionnement local et hors ligne restent centraux.

P1 est terminée et validée, P1.4 comprise après recette réelle dans Terminal.app.
Les compléments différés restent ouverts dans le backlog ; ils ne sont pas
déclarés réalisés par la clôture de P1.

### P2.0 — Évolution de la feuille de route, terminée et validée

La demande du 8 novembre 2026 indique la validation de l'audit pédagogique des
68 exercices. Cette mission en formalise les nouvelles décisions produit, sans
refaire cet audit ni une revue exhaustive de P1. Les 10 YAML/68 exercices
restent inchangés ; aucune nouvelle qualité pédagogique ou capture n'est validée.

La [décision P2.0](../DECISIONS.md#2026-11-08--p20--evolution-pedagogique)
complète la décision V2 : sélection manuelle des modules CLI tiers, socle Unix
toujours disponible, difficulté Beginner/Intermediate/Advanced par exercice,
séances mélangées avec apprentissage guidé lorsque nécessaire, et enrichissement
progressif. Sa cible initiale de 100 à 120 exercices est remplacée par le
[nouvel objectif de P2.5](../CURRICULUM.md).
Le choix ne dépend pas d'une installation réelle, d'un scan ou des dotfiles.

La [spécification](../SPEC.md) définit les métadonnées additives et leur
compatibilité historique, les préférences minimales séparées du JSON v1, les
filtres et l'ordre stable pendant une séance. L'[architecture](../ARCHITECTURE.md)
les répartit dans les packages existants ; aucun nouveau moteur ou framework
n'est prévu. Les identifiants pertinents et les garanties d'enregistrement,
de correction et de stockage P1 sont maintenus.

Le [backlog P2](TODO.md#p2--feuille-de-route-pedagogique) ordonne métadonnées,
premier corpus révisé, préférences, séances, enrichissement et recette/documentation,
avec critères d'acceptation par sous-phase. Ce cadrage P2.0 ne réalisait aucune
des fonctions P2.1 à P2.6. P2.1 et P2.2 sont depuis validées et décrites
ci-dessous. P2.0 ne modifie ni Go, ni YAML, ni
dépendance, ni README et ne crée aucun fichier de configuration. La validation
de finalisation autorise uniquement le commit et la publication du cadrage P2.0,
sans commencer P2.1.

### P2.1 — Métadonnées pédagogiques, terminée et validée

Sur `feat/pedagogical-metadata`, depuis `dev` à `91f13c6`, `chapter.Chapter`
expose `Family` et `LearningOrder`, et `chapter.Item` expose `Difficulty` et
`Tools`. Les types chaîne et constantes `Difficulty`, `Family`, `LearningOrder`
restent dans `internal/chapter`. Aucun nouveau package ni dépendance n'est ajouté.
Le contrat et ses valeurs restent ceux de la [spécification](../SPEC.md#5-formats-dexercices).

Au chargement YAML, une difficulté absente devient `beginner` et un ordre absent
`guided`, uniquement en mémoire. Une famille absente reste vide, sans inférence ;
une liste d'outils absente ou vide n'ajoute aucun module requis. Les valeurs
de difficulté, famille et ordre explicitement vides, nulles, inconnues ou de
mauvais type sont refusées, de même que les listes d'outils mal typées et les
identifiants d'outils vides ou dupliqués. Les alias et fusions YAML sont résolus
avant les contrôles de type, sans assouplissement des valeurs. Les champs hérités
non reconnus restent ignorés, sans imposer de conversion aux anciens YAML.

`Load`/`LoadFS` et `Validate` diagnostiquent les types d'exercice inconnus,
identifiants de chapitre/exercice dupliqués et QCM sans choix cohérents avec une
réponse acceptée. Les erreurs identifient le champ et, selon la couche concernée,
le chapitre, l'exercice et le fichier. Les 10 YAML intégrés et leurs 68 exercices
restent inchangés sur disque, avec leurs identifiants et leur ordre historiques.
Le niveau Beginner chargé par défaut ne constitue pas une réévaluation éditoriale.

Les tests ajoutés couvrent défauts historiques, trois difficultés, trois familles,
deux ordres, outils multiples, champs hérités, valeurs invalides, alias/fusions,
doublons, QCM et la conservation de tous les champs historiques des 68 exercices
intégrés, comparés à un modèle miroir sans les nouveaux hooks de décodage.
Un test CLI compare un chapitre historique à sa version annotée Advanced avec un module fictif non installé :
mêmes sorties et règles de correction, mêmes acquis et compteurs v1, historique
retiré conservé, consultation sans écriture de progression ni configuration créée.
Les autres tests de correction et d'enregistrement CLI/TUI restent inchangés.

Contrôles exécutés sur macOS arm64, Go 1.27.3 : tests ciblés, puis
`go test -count=1 ./...`, `go vet ./...`, contrôle du formatage Go et
`git diff --check`. Les tests de refus des métadonnées invalides ont d'abord
échoué sur le chargeur antérieur, puis réussi après implémentation.
Ces résultats n'établissent pas une nouvelle recette terminal physique,
Linux ou Go 1.23. La validation humaine de P2.1 est accordée le 8 novembre 2026 ;
la finalisation exécute de nouveau les tests complets, vet, formatage et contrôles
de diff avant le commit, puis vérifie les tests après fast-forward.
La validation de P2.2 figure dans la section suivante.

Aucun code de `exercise`, `progress`, `tui`, de capture ou de navigation n'est
modifié. `chapter.Item.MatchAnswer`, `progress.RecordAnswer`, le stockage JSON v1
et ses protections restent inchangés. Les outils sont des références éditoriales,
sans détection d'installation, scan ou lecture des dotfiles. Les contextes de
plateforme/shell restent dans les champs textuels prévus par P2.0. Aucun filtre,
préférence utilisateur, mélange, nouveau contenu, YAML utilisateur importé ou
fichier de configuration n'est ajouté ; ces fonctions restent dans les
sous-phases suivantes.

### P2.2 — Premier corpus V2, terminé et validé

Sur `content/v2-first-corpus`, depuis `dev` à `ab2096c`, le corpus actif passe de
68 à 39 exercices, répartis en 9 chapitres : huit nouveaux fondamentaux et
31 situations historiques révisées, sans quota de remplissage. Les chapitres
personnels `03-alias-zsh` et `04-fonctions-zsh` sont retirés. Le chapitre Git
conserve son identifiant `10-workflows-dotfiles` pour ne pas casser ses acquis.
Les [décisions éditoriales et la table complète des clés](../CORPUS_P2.md)
font référence : 20 clés conservées, 48 retirées du corpus actif, 19 nouvelles.
Aucun résultat historique n'est déplacé, supprimé ou réattribué.

`00-premiers-pas` est le premier chapitre intégré : `Start training` et `train`
sans identifiant y accèdent immédiatement, sans configuration ni mode brut.
Ses huit commandes simulées sont `pwd`, `ls`, `ls -a`, `cd docs`, `cd ..`,
`cd /atelier`, `mkdir essais` et la lecture d'un nom avec espaces par `cat`.
À la livraison de P2.2, le premier prompt précisait l'absence d'exécution.
Chaque exercice fournit son propre contexte. Les variantes utiles sont
déclarées, sans équivalence shell générale.

Les trois familles sont jouables : Unix/Shell 11 exercices, raccourcis 8,
outils CLI 20. Niveaux : 34 Beginner, 4 Intermediate, 1 Advanced.
Formats : 25 commandes simulées, 8 captures, 4 QCM, 2 raccourcis Micro textuels.
Les outils tiers sont tous déclarés ; Git est un module de la famille Unix/Shell.
À la livraison de P2.2, la sélection des outils, les préférences et le mélange
restaient futurs. P2.3 ajoute les préférences, puis P2.4 filtre et ordonne les
séances.
Les consignes et explications comportent des retours à la ligne éditoriaux pour
éviter leur troncature dans la TUI à 80 colonnes, sans changement du rendu Go.
Les mini-leçons Bat et Historique/Git sont volontairement courtes ; une durée
uniforme de cinq à dix minutes n'est pas démontrée et reste à éprouver par l'usage.

Les raccourcis ciblent les bindings ZSH/ZLE Emacs de référence ; Ctrl+U reçoit
une nouvelle clé pour kill-whole-line. La capture reconnaît une touche, sans
exécuter son widget shell. Les wrappers et intégrations Zoxide, Yazi et Atuin
sont explicités, sans supposer leur présence. Le remplacement de `rg-bat`
sélectionne une ligne et ne prétend plus lancer Bat. Les références officielles
et les limites des pipelines figurent dans le document de corpus.

Le seul changement de production Go ajoute les choix YAML avant la saisie QCM
CLI. Il conserve les réponses principales et variantes, `MatchAnswer`,
`progress.RecordAnswer`, l'absence de tentative pour entrée/EOF vide et le
schéma JSON v1. La TUI, la capture et le stockage ne sont pas modifiés.
Les anciennes données utilisateur ne sont ni lues pour ces essais ni migrées.

Tests ajoutés : corpus complet, métadonnées explicites, politique des clés,
parcours par défaut CLI/TUI, soumission de toutes les réponses textuelles du
corpus courant avec historique retiré, non-exécution des commandes, QCM CLI.
Les tests QCM TUI couvrent toutes les propositions des quatre QCM courants.
Les tests historiques P1/P2.1 restent exercés sur les dix fixtures identiques à
la base, en particulier les 68 exercices sans métadonnées.

Sur macOS arm64 / Go 1.27.3 : `go test -count=1 ./...`, `go vet ./...`,
formatage Go et diff contrôlés. Les nouveaux tests du premier corpus et de
l'affichage QCM ont d'abord échoué sur la base puis réussi après modification.
Essais du binaire sous pseudo-terminal à 80 colonnes, sans couleur : parcours
Unix 8/8 avec nom de fichier contenant des espaces, QCM TUI incorrect puis
correct après relance, choix visibles et explication, Ctrl+A réellement capturé,
Échap vers l'accueil puis sortie normale. Les fichiers JSON synthétiques sont
relus pour les scores et identifiants exacts. La troncature initiale des longues
consignes a été constatée, puis corrigée par les retours à la ligne éditoriaux.

Le 9 novembre 2026, l'utilisateur a validé huit essais manuels dans Terminal.app
sans défaut bloquant. La recette couvre le premier lancement du chapitre Unix,
les huit exercices fondamentaux, la correction des commandes, les QCM en CLI,
la capture, les outils modernes dont `z docs`, la persistance après Ctrl+C et
la relecture dans un nouveau processus, ainsi que la lisibilité et la qualité
pédagogique. Les tests automatisés vérifient aussi la conservation des résultats
historiques, y compris ceux des exercices retirés, au format JSON v1.

La recette porte sur Terminal.app sous macOS. La durée d'apprentissage, Linux
et Go 1.23 restent à valider.

### P2.3 — Sélection manuelle et préférences minimales, terminée et validée

Sur `feat/cli-preferences`, depuis `dev` à `3ecdf9c` :

```sh
cli-drill prefs                           # afficher le niveau et les modules
cli-drill prefs --enable fd                # activer fd
cli-drill prefs --disable fd               # désactiver fd
cli-drill prefs --difficulty intermediate  # beginner | intermediate | advanced
```

Une seule option de modification par invocation. Une modification effective
est enregistrée immédiatement en CLI ; une valeur identique ne réécrit rien.
Dans la TUI, ouvrir **Preferences** depuis l'accueil (ou avec `p`). Les flèches
ou `j`/`k` déplacent le curseur, Entrée bascule un module ou fait défiler
les trois niveaux, `s` sauvegarde le brouillon et Échap revient à l'accueil en
abandonnant les changements non sauvegardés. Un échec laisse le brouillon
modifiable et affiche une erreur.

Les modules sont dédupliqués et triés à partir de `Item.Tools` ; aucun outil
n'a besoin d'être installé. Les identifiants retirés sont signalés, conservés
dans le JSON et ignorés pour l'éligibilité. `chapter.Item.EligibleForTools`
vérifie que tous les outils requis sont présents dans le corpus et activés ;
les exercices sans outil sont toujours éligibles selon ce critère.
P2.3 conserve la composition des séances de P2.2. P2.4 applique les
préférences aux séances et aux acquis affichés.

Le [contrat JSON v1](../SPEC.md#préférences-pédagogiques-p2-distinctes-de-la-progression)
est stocké dans `$XDG_DATA_HOME/cli-drill/preferences.json`, avec repli dans
`~/.local/share/cli-drill/preferences.json`. Sans fichier, le défaut est
`beginner` sans module actif, en mémoire uniquement. Un fichier invalide,
illisible ou d'une version inconnue produit un diagnostic ; la consultation
affiche les défauts et la sauvegarde est refusée. L'écriture explicite remplace
le fichier atomiquement avec des permissions privées (`0600` sur Unix
avec un umask standard). La relecture avant sauvegarde refuse un état différent
depuis l'ouverture de l'écran ; le stockage reste prévu pour un seul écrivain.

`--progress` ne déplace pas les préférences et ne peut viser le fichier réservé.
`reset --yes` continue de supprimer uniquement la progression. Les tests sur
fixtures contrôlent les octets de la progression v1 et des anciens YAML/TOML
lors des changements de préférences. Aucun identifiant, exercice, correcteur
ou moteur de capture n'a changé.

Sur macOS arm64 / Go 1.27.3 : `go test -count=1 ./...`, `go vet ./...`,
formatage Go et diff vérifiés. Essais du binaire sous pseudo-terminal, avec des données
temporaires et sans couleur : consultation sans création, accès par le menu
et `p`, brouillon annulé, sauvegarde et relecture CLI/TUI dans des processus
distincts, conservation d'un module retiré et d'une version inconnue, erreur
d'écriture visible, et socle accessible.

Recette réelle du 9 novembre 2026 dans Terminal.app : les six essais manuels
sont réussis, sans anomalie signalée. Ils couvrent les défauts sans création
de fichier, l'activation CLI de `fd` et `fzf`, le niveau `intermediate`, la
relecture après relancement, l'annulation d'un brouillon TUI par Échap, la
sauvegarde TUI par `s`, la désactivation CLI et la navigation. Les préférences
sont vérifiées dans un répertoire `XDG_DATA_HOME` temporaire, indépendant de
la progression habituelle. Après cette recette, P2.3 est publiée sur `dev`
à `1e0c396`.

### P2.4 — Séances filtrées, guidées et mélangées

Implémentée sur `refactor/session-order` depuis `1e0c396`, puis intégrée dans
`dev` et publiée sur `origin/dev` à `f096eec` après huit tests manuels réussis
dans Terminal.app.

`chapter.SessionFilter` applique d'abord les modules requis, tous activés
manuellement, puis le niveau exact. Il fournit les décomptes et prépare la copie
du chapitre consommée par les moteurs existants. Apprendre suit l'ordre éditorial
des exercices éligibles. Réviser et les séances indépendantes mélangent la copie
une fois au lancement. La TUI remet cette copie au moteur de capture. L'ordre
reste stable pendant la séance, y compris en cas de feedback, d'aide, de
redimensionnement ou de nouvelle validation après un échec de sauvegarde en TUI.
Le retry de la TUI réutilise la liste. La révision des erreurs en capture reste
une passe séparée.

```sh
cli-drill train
cli-drill train 00-premiers-pas --mode review
cli-drill train 02-navigation-shell --difficulty intermediate
```

Le niveau par défaut vient de `preferences.json` avec repli sur Beginner.
`--difficulty beginner|intermediate|advanced` remplace ce choix pour la séance.
Les chapitres guidés acceptent `--mode learn|review` et démarrent en Apprendre
par défaut. Dans la TUI, **Browse chapters** ouvre la fiche. `d` change le niveau,
`m` bascule le mode pour un chapitre guidé et Entrée lance la sélection éligible.
La fiche indique les effectifs par niveau et la cause d'une sélection vide.
Les choix ponctuels disparaissent à la sortie de la séance.

**Start training** et `train` sans identifiant cherchent le premier chapitre
textuel éligible. **Keyboard shortcuts** lance directement la capture pour un
seul chapitre éligible, ouvre le navigateur pour plusieurs et indique la raison
si la sélection est vide. Une capture exige une entrée et une sortie TTY. Après
une sortie normale de capture, l'accueil TUI reprend. Une sélection vide
n'enregistre ni réponse, ni préférence. Le socle reste consultable via
**Browse chapters**.

`stats`, **My progress** et les fiches séparent les acquis actifs des compteurs
historiques. La projection joint les clés du corpus éligible et les clés acquises.
Le score historique de la fiche cumule toutes les tentatives du chapitre.
Les réponses de séance conservent leurs clés `chapter-id/item-id` et enrichissent
le JSON v1 avec `progress.RecordAnswer`.

Les tests automatisés couvrent filtres, permutation, lancement, stabilité et
historique. Des essais macOS arm64 sous pseudo-terminal ont exercé le socle
guidé, une séance indépendante avec `fd` et `fzf`, les niveaux Intermediate et
Advanced, une sélection vide, les choix TUI, la capture avec et sans couleur,
la restauration du terminal et la relecture de données JSON v1 synthétiques.
Linux et la version minimale Go 1.23 restent à valider.
Un échec de sauvegarde en CLI ou en capture arrête la séance. La TUI textuelle
conserve la réponse pour une nouvelle validation.

### P2.5 — Fondamentaux Unix/Shell, lot 1 validé

Sur `content/v2-expansion-unix-01`, depuis `f096eec`, trois chapitres ajoutent
18 commandes simulées sans module tiers. Les 39 exercices existants ont été
relus avec conservation de leurs clés et réponses. Le corpus totalise 57
exercices. La recette humaine finale sous Ghostty a validé T01 à T08 le
10 novembre 2026, y compris T07. Le lot est intégré et publié sur `dev` à
`b809151`. Le [rapport du lot](../CORPUS_P25_LOT1.md) détaille ses validations.

### P2.5 — Outils CLI modernes, lot 2 validé et publié

Sur `content/v2-expansion-cli-02`, depuis `b809151`, 18 exercices enrichissent
six chapitres existants. Le corpus atteint 75 exercices dans 12 chapitres.
La recette humaine finale sous Ghostty sur macOS a validé les parcours
fonctionnels et la présentation le 10 novembre 2026. Le lot est intégré et
publié sur `dev` à `4320650`.
[Rapport du lot](../CORPUS_P25_LOT2.md)

Le premier référentiel prévoyait 360 exercices pour douze chapitres. Le
cadrage du 11 novembre 2026 conserve ce repère historique et fait dépendre
le volume et les niveaux de la couverture des compétences.
[Référentiel](../CURRICULUM.md)

### P2.5 — Repères, fichiers et droits, vague 1 publiée

Depuis `d945059`, la branche locale `content/p25-wave1-paths-files` ajoute
46 exercices sans module tiers : 22 dans `00-premiers-pas` (Learn guidé,
Review mélangé) et 24 dans `12-fichiers-permissions` (mélangé). Les 75
exercices historiques et leurs clés sont conservés. Le
[rapport de vague](../CORPUS_P25_WAVE1.md) documente la couverture, les
références, les tests et les essais isolés. La vague 1 est publiée sur `dev`
à `f97718a`.

### P2.5 — Flux, processus et environnement, vague 2 publiée

Depuis `f97718a`, la branche locale `content/p25-wave2-flows-processes` ajoute
24 exercices dans `11-flux-shell` (Learn guidé, Review mélangé) et 24 dans
`13-processus-environnement` (mélangé), sans module tiers. Les 121 exercices
de la base publiée restent identiques. Le
[rapport de vague](../CORPUS_P25_WAVE2.md) relie les 48 ajouts au référentiel
et détaille les tests. La vague 2 est publiée sur `dev` à `fd37fe4`.

### P2.5 — Édition de ligne dans Bash et Zsh, vague 3 révisée

Depuis `fd37fe4`, la branche locale `content/p25-wave3-line-editing` ajoute
23 exercices à `01-raccourcis-terminal`. Les gestes communs suivent la
référence Bash/Readline. Les différences utiles sont précisées pour Zsh/ZLE.
Les huit exercices historiques gardent leur identifiant et leur sens.

Apprendre suit l'ordre éditorial dans le niveau choisi et Réviser mélange
les exercices éligibles. En Intermediate, le navigateur propose une séance
mixte avec six captures et cinq QCM. En Advanced, le navigateur propose
huit diagnostics textuels. La recette physique sur des terminaux
représentatifs relève de P2.6.
[Rapport et limites de capture](../CORPUS_P25_WAVE3.md)

### P2.5 — Recherche et traitement de texte Unix, chapitre 14 intégré

Intégrée à `0178ab9`, la branche `content/p25-unix-text` ajoute 48 exercices
sur `grep`, `find`, `sed`, `awk` et leurs combinaisons. Apprendre suit
l'ordre éditorial du niveau et Réviser mélange la sélection. Les essais
sur fixtures couvrent les réponses de commande, dont les noms atypiques.
La durée de la séance Intermediate, qui contient 22 exercices, reste à
mesurer lors de la recette humaine. [Rapport](../CORPUS_P25_UNIX_TEXT.md)

### P2.5 — Sécurité des fichiers et processus, premier lot intégré

Le lot intégré à `c9ad59c` ajoute les sept indispensables de `12` et les six
de `13` prévus par l'audit. Les deux chapitres restent en ordre mélangé.
Les essais CLI sur une progression synthétique ont conservé les acquis JSON v1.
[Rapport du lot](../CORPUS_P25_UNIX_SAFETY_PROCESSES.md)

### P2.5 — Navigation et flux, deuxième lot intégré

Le lot intégré à `d8b383a` ajoute les trois indispensables de `00` et les six de `11`.
Les deux chapitres proposent un ordre guidé et une révision mélangée.
[Rapport du lot](../CORPUS_P25_UNIX_BASICS_FLOWS.md)

### P2.5 — Finalisation Unix, Git et outils CLI, corpus publié

Les 184 ajouts couvrent les 14 propositions utiles du socle et les sept
chapitres Git et outils CLI. `07`, `08` et `09` proposent des séances guidées
de less, Nano et Markdown, puis les compléments activables Bat, Micro et
Glow. Git suit aussi une progression guidée. La révision mélange les
exercices éligibles. Le corpus de 446 exercices est publié sur `dev`
depuis `ef5d6ba`. [Rapports par jalon](../CURRICULUM.md#enrichissement-par-lots)

### P2.6 — Lot 2, lisibilité et navigation

Le lot 2 a été publié dans `dev` à `0b8bddb`, après le lot 1 à `fb29a22`.
La TUI affiche le contenu à la largeur disponible et garde les
commandes de navigation ainsi que le champ de réponse textuelle accessibles.
`PgUp` et `PgDn` permettent de lire le contenu qui dépasse la hauteur.
Les flèches continuent de sélectionner les choix d'un QCM. La correction
garde la consigne et le redimensionnement conserve l'exercice et sa réponse.
Le navigateur annonce la recherche avec `/`. Les fiches et la CLI nomment
les groupes de modules à activer pour les chapitres bloqués par les filtres.

`chapters` utilise des totaux compacts ou présente l'identifiant et le titre
sur des lignes distinctes selon la largeur mesurée. En redirection, les
trois champs tabulés conservent leur format. Le lancement TUI demande un TTY
en entrée et en sortie et indique `cli-drill train` sans TTY ou avec
`TERM=dumb`. La capture avec `TERM=dumb` affiche ses écrans à la suite
sans séquence d'effacement. Avec `NO_COLOR`, la TUI interactive conserve
les contrôles de positionnement du curseur.

Sur macOS arm64, les tests Go, le détecteur de courses et `go vet` ont
réussi. Sous pseudo-terminal, le binaire de la base `fb29a22` coupe la
solution au milieu du test `awk` à 80×24. Le lot 2 rend sa fin et
l'explication consultables aux trois dimensions de recette, sans ajouter
de tentative au défilement ou au redimensionnement. Les essais couvrent
aussi un démarrage à 40×12, la recherche, le QCM, le mode sans couleur,
`TERM=dumb`, les flux redirigés et les régressions de capture du lot 1.

### P2.6 — Lot 3, séances courtes et progression

Le lot 3 est publié dans `dev` à `1f53b29`. La CLI,
la TUI et le parcours clavier utilisent le même ordre préparé, les mêmes
lots de six et le même décompte. `c` poursuit la visite et `r` reprend les
seules erreurs de la dernière passe. Le lot initial garde son score.
Le parcours intégral s'active avec `--all` ou avec `a` dans la fiche TUI.
Apprendre s'appuie sur les acquis JSON v1. Réviser tire dans tout le filtre.
Le curseur et les erreurs de la visite restent en mémoire.

Git est actif lorsqu'aucun fichier de préférences n'existe. Une préférence
enregistrée garde ses modules, y compris si Git est absent ou désactivé.
`stats` et My progress comptent les chapitres qui ont au moins une tentative.
Le remplacement atomique du JSON v1 suppose un seul écrivain. Des exécutions
simultanées peuvent perdre des mises à jour.

Sur macOS arm64 avec Go 1.27.4, les tests ciblés et complets, le détecteur
de courses et `go vet` ont réussi. Sous pseudo-terminal, la TUI à 40×12
a enchaîné un lot, une reprise et le lot suivant. Le parcours mixte a
enchaîné six captures, la reprise d'une erreur et les QCM. Les scénarios
de restauration du terminal du lot 1 et de lisibilité aux trois dimensions
du lot 2 ont réussi. Les durées et les résultats sur clavier physique
figurent dans le rapport du lot 4.

### P2.6 — Lot 4, recette finale validée sur macOS

P05 a été publié à `3c4d63d`. La clôture de P2.6 est publiée à `91efab0`.
Le mainteneur a terminé H01 à H11 sous macOS
avec Ghostty et confirmé après correction les flèches gauche et droite,
Ctrl+B, Ctrl+F et le séparateur de la CLI textuelle. Les séances Apprendre
et Réviser ont duré 1 min 20 s (6/6) et 1 min 58 s (4/6).

Le compteur TUI `Exercice 1/12` est confirmé sous pseudo-terminal. Son
affichage en recette physique reste non confirmé. Le terminal a été
restauré physiquement après SIGTERM. Le statut `143` a été vérifié sous
pseudo-terminal et n'a pas été relevé dans Ghostty. Linux et BSD ont été
compilés en croisé pendant le lot 4. Leur recette native reste à faire.
[Rapport de recette](../P26_FINAL_ACCEPTANCE.md)

## Préparation du lancement public

Le 7 décembre 2026, `feat/p3-i18n-tui` a été intégrée par avance directe dans
`dev`, puis `dev` a été poussée sur `origin/dev`, à `579f0e4`, sans PR. Les
tests Go complets ont réussi avant et après intégration ; vet et le contrôle
du formatage ont réussi après intégration. `main` et le worktree documentaire
séparé sont restés inchangés.

Cette base affiche les
13 chapitres et 446 exercices en anglais ou en français selon la préférence
enregistrée. La CLI, la TUI et la capture dédiée utilisent la même projection
du corpus, avec progression JSON v1 commune. Le correctif éditorial intégré
est suivi dans le [backlog](TODO.md#p33--corpus-pédagogique)
et le [rapport éditorial](../P33_EDITORIAL_FIXES.md).
Le correctif de rendu du lot 4 a été confirmé par le mainteneur dans Ghostty.
Une recette physique partielle du nouveau corpus a ensuite confirmé le premier
exercice et son feedback en anglais, le passage en français, la conservation
de l'acquis entre langues, la correction française et le défilement après
redimensionnement. L’audit éditorial statique communiqué a conduit au lot
de 26 exercices intégré sur `dev`. Les QCM et les trois réponses naturelles restent hors du
périmètre des preuves physiques de la campagne arrêtée par le mainteneur.
[Compte rendu du rendu Ghostty](../P3_LOT4_RENDERING_FIX.md).

Le retrait fonctionnel du scan et de la génération appartient aux travaux
P0 intégrés. La revue P4.2 décrit l’état du candidat avant distribution.
Le backlog de lancement suit P4.3 et les travaux P5 et P6 sous l’identité
Clisati. [Revue P4.2](../P42_RELEASE_CONSISTENCY.md) ·
[Backlog de lancement](TODO.md#lancement-public-p3-p6).

La décision de prérelease du 13 novembre exclut la garantie de
rétrogradation. La mise à niveau doit préserver les préférences valides
et le schéma JSON v1 de progression.
[Décision de compatibilité](../DECISIONS.md#p30-compatibilite-des-preferences-en-pre-release).

La [licence MIT](../../LICENSE) et les [notices tierces](../../THIRD_PARTY_NOTICES.md)
sont intégrées depuis P5.1, avec un minimum déclaré Go 1.26.0.
P5.2.1 retient Go 1.27.5 pour la production et inclut les notices dans
les quatre archives snapshot. P6.2 reprendra le badge et la section
licence dans les README EN/FR. La [matrice de compatibilité](../COMPATIBILITY.md) consigne
les preuves locales et l’évaluation d’`os.Root`.

La première diffusion vise macOS et Linux ARM64/AMD64. Les BSD restent
expérimentaux et Windows hors du périmètre initial. P5 prévoit des binaires
macOS signés et un `.pkg` universel signé et notarisé, à partir des
identités Apple Developer du mainteneur. La recette couvrira Hardened Runtime
lorsque applicable, le ticket, Gatekeeper, l’installation, la mise à jour et
la désinstallation avec préservation des données. L’intégration GoReleaser
et GitHub Actions devra garder certificats privés, clés et identifiants
de notarisation hors de Git. La forme du tap et les modalités de lancement
restent à instruire.
[Décision de distribution](../DECISIONS.md#2026-12-10--clisati-licence-mit-et-chaîne-de-distribution).

**P5.1.1 — Shell Independence & Runtime Dependencies Audit.** Le lot local
est accepté sur macOS ARM64, intégré et publié sur `dev` à `cae098d`.
La qualification définitive des artefacts
reste obligatoire avant la diffusion de `v1.0.0-rc.1`.
[Périmètre et critères d’acceptation](TODO.md#p511-shell-independence).

Le lancement P6 est planifié autour du dépôt source et de son README bilingue,
du site officiel sur Netlify, du Wiki utilisateur EN/FR,
des installateurs et binaires sur GitHub Releases, et des Issues et
Discussions. Il est prévu sans achat ni réservation de nom de domaine.

Le [cahier des charges P6.5.1](../SPEC_WEBSITE.md) est approuvé
par le mainteneur. Les choix initiaux de dépôt et de routes sont remplacés
par la [décision du 18 décembre](../DECISIONS.md#decision-p65-site-depot-independant). Les autres choix couvrent le thème
système avec choix manuel mémorisé, tous les budgets d’écoconception
et la recette sur Chromium, Firefox, Safari macOS et Safari mobile.
Le site réutilisera les dix médias existants avec des descriptions
localisées. Le comptage des
YAML confirme 446 exercices bilingues, 13 chapitres et trois niveaux.
Git essentiel relève du socle Unix et shell. Le
[benchmark P6.5](../P65_LANDING_PAGE_BENCHMARK.md) reste la référence
de recherche.

La documentation Nuxt 4 a été vérifiée via Context7 et les sources
officielles. Les ressources et la palette ont été contrôlées dans le
dépôt. Les mesures de transfert et la recette d’accessibilité sont
prévues lors de la qualification de la vitrine. Les tests de P6.5.3
devront confirmer le choix de `noScripts`.

<a id="p652-exploration-penpot"></a>

**P6.5.2 — Exploration Penpot livrée pour arbitrage le 17 décembre 2026.**
Le [fichier de travail Clisati — Official Website](https://design.penpot.app/?screen=workspace&team-id=b4ce4fde-fc7c-81a2-8004-36a16bafb1db&project-id=d8b5dc91-8a10-80c6-8009-1c187fb827c9&file-id=6609c272-5279-8153-8009-1c18850bd3d9&page-id=6609c272-5279-8153-8009-1c18850bd3da)
contient quatre pages, deux planches de fondations et de ressources, deux
wireframes du parcours complet et huit explorations haute fidélité EN.
Chaque direction couvre 1 440 et 390 px en clair et sombre avec les mêmes
textes, la capture `pwd` et les trois affiches fixes RC2. Les fondations
incluent un essai de texte français à 320 px dans les deux thèmes.

- **A · Terminal Premium** associe un titre sans-sérif, une ouverture en
  deux colonnes et trois démonstrations de même poids. La capture et
  l’accès à l’installation arrivent plus haut sur ordinateur.
- **B · Creative Terminal** sépare le titre monospace et la bannière ASCII
  du bloc d’exercice. Elle donne à la première séance une grande affiche
  et au raccourci `Ctrl+B` des touches dessinées, dans une grille
  asymétrique sur ordinateur. Son rythme demande davantage de soin pour
  les variantes étroites et les textes longs. Les accents et les touches
  se composent en HTML et CSS statiques, avec les mêmes médias que A.

Le MCP Penpot distant a servi sur ce fichier en lecture et en écriture.
Les objets éditables, les dispositions Flex et Grid, les 52 tokens,
les trois préréglages de thème et les trois composants ont été relus
après enregistrement. L’import distant a utilisé les PNG versionnés
à 1 200 × 799 px et les SVG officiels. Les trois PNG relus depuis Penpot
sont identiques pixel par pixel aux originaux. Les SVG ont été importés
à leur taille d’affichage pour préserver l’épaisseur des traits. Le contrôle
de structure a retrouvé les contenus communs des huit explorations sans
chevauchement des blocs de texte ni débordement de calque détecté.

**P6.5.2 — Direction artistique approuvée le 17 décembre 2026.** Les huit
exports PNG ont été récupérés et examinés individuellement lors de la
reprise. A est plus directe sur ordinateur ; B apporte une identité
terminal plus forte et une représentation utile des raccourcis, mais
réduit les deux affiches secondaires. Les actions sont placées à une hauteur
comparable sur les deux variantes mobiles. Le contraste des textes des
boutons principaux a été mesuré à 12,35:1 en sombre et 5,16:1 en clair ;
les contours des contrôles de langue et de thème de A présentent des
ratios de 2,84:1 en sombre et 2,01:1 en clair, à corriger lorsqu’ils sont
nécessaires à l’identification des contrôles. Ces constats portent sur
les exports, pas sur un site intégré. Les objets Penpot et l’essai FR à
320 px n’ont pas été revérifiés dans cette reprise.

Le mainteneur approuve les dix choix de la
[décision P6.5.2](../DECISIONS.md#decision-p652-direction-artistique) :
Terminal Premium enrichie des éléments identitaires de Creative Terminal,
avec priorité graphique à l’ordinateur et adaptation mobile sobre pour
la consultation et le référencement. Les exigences de recette de P6.5.1
restent inchangées. Le [cahier de finalisation](../SPEC_WEBSITE.md#p652-maquettes-definitives)
précise l’ordre de réalisation, les variantes et les contrôles à effectuer.

<a id="p652-reference-desktop"></a>

**P6.5.2 — Référence desktop sombre EN à valider.** La page Penpot
`04 — Final mockups` accueille le parcours complet à 1 440 px et une
planche d’états des contrôles dans les deux thèmes. La maquette reprend
le hero en deux colonnes et les trois affiches d’égale largeur. Les
touches `Ctrl+B` figurent dans la méthode et l’ASCII officiel en pied de
page. L’installation présente les cinq canaux documentés pour RC2 et
la première séance. Les quatre pages d’exploration sont conservées.
[Maquette de référence](https://design.penpot.app/?screen=workspace&team-id=b4ce4fde-fc7c-81a2-8004-36a16bafb1db&file-id=6609c272-5279-8153-8009-1c18850bd3d9&page-id=21720f31-2d83-8024-8009-1c55fef1b71d&board-id=21720f31-2d83-8024-8009-1c55ff4be638) ·
[États d’interaction](https://design.penpot.app/?screen=workspace&team-id=b4ce4fde-fc7c-81a2-8004-36a16bafb1db&file-id=6609c272-5279-8153-8009-1c18850bd3d9&page-id=21720f31-2d83-8024-8009-1c55fef1b71d&board-id=21720f31-2d83-8024-8009-1c562ae9d162).

Les 52 tokens et les trois composants existants ont été relus et réutilisés,
avec deux tokens de contour de contrôle ajoutés. Leurs contrastes calculés
sur les fonds de référence sont de 4,64:1 en sombre et 3,74:1 en clair.
Les trois affiches et la capture du hero réutilisent les trois ressources
PNG déjà importées dans Penpot.

La relecture MCP a confirmé les onze blocs, les quatre instances de
composant et les références aux trois captures. Les exports PNG ont
révélé une coupure du libellé `Theme · System`. Le contrôle a été élargi
et le texte du hero resserré pour dégager les actions. La relecture et
l’export suivants ont confirmé le libellé entier, sans chevauchement ni
débordement détecté dans les deux planches.

**P6.5.2 — Déclinaisons après acceptation de la référence.** La page
[`04 — Final mockups`](https://design.penpot.app/?screen=workspace&team-id=b4ce4fde-fc7c-81a2-8004-36a16bafb1db&file-id=6609c272-5279-8153-8009-1c18850bd3d9&page-id=21720f31-2d83-8024-8009-1c55fef1b71d)
regroupe la référence révisée, les trois autres planches desktop et les
quatre adaptations mobiles à une colonne. La maquette secondaire de
confidentialité réutilise l’en-tête et le pied de page. Son texte EN/FR
distingue le logiciel et le site et reste à finaliser avant publication.
La planche d’états est conservée.

Le corpus au tag RC2 compte 446 exercices dans 13 chapitres, répartis
entre les trois niveaux documentés. Les quatre cadrages sont des
extraits de trois PNG RC2 existants. Les liens vers les captures entières,
les trois GIF, leurs durées et leurs poids restent présents. Les trois
affiches occupent la même largeur. Les surfaces de la méthode et de
l’installation rythment la lecture, et l’installation distingue les
canaux rapides de la compilation et de Go. La section sur le nom et le
crédit de Benoît Abot sont présents dans les deux langues.

La recette de ce lot a relu les objets enregistrés et examiné les huit
exports de la landing, la politique et les états. Le contrôle automatisé
a confirmé les huit combinaisons, les sources et cibles communes et
l’absence de chevauchement ou de débordement de texte détecté. L’essai
visuel à 320 px a conduit à espacer les liens de navigation et à vérifier
les commandes longues et les actions FR. L’export du mobile FR clair
réappliquait deux libellés de composant incorrects malgré la relecture
MCP. Les deux actions ont été détachées sur cette planche et leurs
libellés natifs corrigés. Le nouvel export confirme les textes français
et les couleurs prévues. Le contraste calculé des liens et actions cyan
sur la surface de référence est de 12,35:1 en sombre et 5,16:1 en clair.
Le bloc de première séance clair utilise du texte foncé sur sa surface
teintée.

**Prochaine étape.** Les maquettes définitives sont approuvées par le
mainteneur et intégrées dans `dev` à `f310206`. Poursuivre P6.5.3
dans le dépôt vitrine indépendant après intégration du lot documentaire. Vérifier sur la vitrine
construite les interactions au clavier, l’accessibilité fonctionnelle et
les budgets de transfert. La recette de publication couvre aussi les
mentions de confidentialité et les traitements observés.

**Validation documentaire de l’arbitrage.** Le 17 décembre 2026, le
contrôle du diff confirme un périmètre limité à quatre documents, les dix
choix consignés, les renvois locaux ajoutés ou modifiés résolus et la
conservation des décisions antérieures. Le parcours, l’architecture, les
budgets, le référencement et les critères de recette de P6.5.1 sont
inchangés. `git diff --check` réussit. Aucune validation Go, navigateur ou
Penpot supplémentaire n’a été effectuée dans ce lot documentaire.
[Backlog P6.5](TODO.md#p65-site-officiel).

Après la publication de `v1.0.0`, [P7](TODO.md#p7-fiche-projet-clisati)
prévoit un article de blog technique et un retour d’expérience personnel
sur beabot.fr, complémentaire au site officiel.
[Décision P7](../DECISIONS.md#decision-p7-article-technique).

## P6.5 — Séparation du site officiel (18 décembre 2026)

La [décision architecturale](../DECISIONS.md#decision-p65-site-depot-independant) prévoit le dépôt
`benabot/clisati-website`, Nuxt 4 statique et Netlify à
`https://clisati.beabot.fr/` (EN `/`, FR `/fr/`). Le dépôt Go et sa
CI restent inchangés. Le dossier local `cli-drill` est conservé.
Les médias sont copiés explicitement et versionnés dans la vitrine.
Le diagnostic DNS est effectué ; aucune modification DNS ni publication
Netlify n’est réalisée. Préserver le portfolio et la messagerie ; attendre
la validation de la migration mail avant toute intervention DNS.
GoatCounter reste désactivé tant que conformité et budget réseau ne sont
pas validés. Aucune télémétrie dans le logiciel.
La création du dépôt vitrine, le build et la recette restent à faire.

## Validation et limites de preuve

### P0.3 — Historique

Les contrôles de référence sur la base P0.2 ont réussi avant modification.
Après suppression : `go test -count=1 ./...`, `go vet ./...`,
`go run ./cmd/cli-drill --help`, `gofmt -w cmd internal data`, `go mod tidy`
et `git diff --check`. La cartographie des imports confirme l'absence des
packages retirés et du code de génération. Le corpus, `exercise`, `progress`
et les fonctions actives de rendu/capture ont été comparés à la base Git.

Deux tests de caractérisation ajoutés passent avant et après le découplage :
chargement des dix chapitres/68 exercices dans le même ordre avec leurs
métadonnées pédagogiques, et chemin JSON historique par défaut, avec surcharge
XDG et sans répertoire personnel disponible. Les tests de préservation des
anciennes données et de la surface V2 restent en place ; leurs chemins de
fixtures ne dépendent plus de helpers de production supprimés. Le test du pied
de page clavier vise désormais la méthode réellement utilisée par le rendu.

Le binaire a aussi été essayé dans un pseudo-terminal isolé à 80×24 : premier
lancement sans configuration, entraînement textuel immédiat, menu paginé,
progression, capture réelle de `Ctrl+A`, sortie `Esc`, retour à l'accueil et
restauration des modes du terminal. Les commandes `chapters`, `train`, `stats`
et `reset --yes` ont été exécutées sur des fichiers temporaires distincts.
L'historique JSON version 1 est chargé et conservé lors de l'ajout de résultats.
Les anciens TOML/YAML synthétiques, même invalides, sont ignorés et leurs octets,
ainsi que ceux du JSON historique de référence, restent identiques après les essais.
Aucune vraie donnée utilisateur n'est lue ou modifiée pour ces validations.

La comparaison des attributs du pseudo-terminal exclut seulement `PENDIN`,
[drapeau d'état macOS](https://github.com/apple-oss-distributions/xnu/blob/main/bsd/sys/termios.h)
lié à l'entrée en attente. Ce même écart est reproduit avec le binaire de la base
`14b12bd` ; tous les autres attributs sont restaurés. La capture n'a pas été
modifiée pour masquer cet écart dans le code applicatif.

Ces validations ne couvrent ni la V2 complète, ni tous les émulateurs et
raccourcis. La compatibilité avec le minimum Go 1.23 n'est pas vérifiée ;
les contrôles de développement utilisent Go 1.27.3 sur macOS arm64.

### P1.1 — Validations initiales, antérieures à la revue

Tests de référence sur P0.3 puis contrôles après modification :
`go test -count=1 ./...`, `go vet ./...`, formatage Go et `git diff --check`.
Les tests ajoutés ont d'abord exposé l'écrasement des JSON invalides, l'acceptation
de versions non prises en charge, la troncature de l'ancien inode et la création
en `0644`, puis réussi après correction.

La suite couvre absence de fichier, création des répertoires, aller-retour du
JSON historique et de ses cinq champs, valeurs par défaut, erreurs de lecture,
sérialisation et écriture, permissions et refus des liens symboliques.
Des erreurs provoquées après une écriture partielle et sur un fichier fermé
vérifient l'intégrité de la destination et le nettoyage du temporaire ; un
renommage réellement refusé vers un répertoire teste aussi ce nettoyage.
Un refus de nettoyage par permissions est signalé avec l'erreur d'écriture.
Les tests de permissions Unix sont exécutés sur macOS avec un utilisateur non
root. Les tests de stockage sont compilés pour Linux amd64, sans exécution Linux.

Le binaire a été essayé avec un HOME et un XDG isolés : aide, `chapters`,
`stats`, six réponses de `train`, conservation des résultats retirés et du mode
`0640`, nouvelle progression en `0600`, refus des JSON invalides et reset avec
confirmation. Le lancement et la sortie de la TUI n'écrasent pas un JSON invalide.
Aucun consommateur, YAML, moteur clavier, règle pédagogique ou dépendance ne
change. Toutes les données de test sont synthétiques et temporaires.

### P1.1b — Corrections après revue, acceptées et intégrées localement

Les tests ajoutés avant correction ont reproduit l'écrasement des `null`
invalides et des fichiers `0400`/`0444`. Les tests applicatifs passent par
`Load`, les commandes `stats`/`train` et le refus direct de `Save`, avec contrôle
des octets d'origine après chaque action. Cinq fixtures positives couvrent les
omissions historiques, conteneurs `null`, scores partiels et un JSON v1
complet enrichi par un entraînement, sans perte des résultats retirés.

Les tests de remplacement atteignent séparément les erreurs injectées de `Sync`
et de `Close`, vérifient l'intégrité de la destination et le nettoyage, ainsi
que l'ordre nominal écriture/synchronisation/fermeture avant renommage.
Des suppressions de temporaires réellement refusées par les permissions
vérifient aussi la remontée conjointe de l'erreur initiale et du nettoyage.
Les injections sont exercées en parallèle sur des fichiers isolés.

Contrôles réussis sur macOS arm64, Go 1.27.3, utilisateur non root (UID 501) :
`go test -count=1 ./...`, `go vet ./...`, formatage et `git diff --check` ;
`go test -race -count=1 ./internal/progress ./internal/app` réussit également.
Les tests de permissions ne sont pas sautés. L'aide CLI et le refus de `reset`
sans confirmation puis `reset --yes` sont vérifiés sur une fixture temporaire.

Cinq mutations par overlays temporaires font échouer les nouveaux tests :
suppression de la validation structurelle, du contrôle d'écriture, de `Sync`,
de `Close`, et fermeture déplacée après renommage. Les sources du checkout ne
sont pas modifiées par ces essais. Aucune donnée utilisateur réelle n'est utilisée.
Ni Linux, ni Go 1.23, ni une nouvelle session terminal interactive ne sont
validés par P1.1b ; les limites de durabilité et de concurrence restent celles
décrites plus haut. La revue des corrections est acceptée et leur intégration
locale est autorisée. La finalisation de P1.1 comprend une dernière exécution
des tests complets, de `go vet ./...` et de `git diff --check`, puis un commit
des corrections et un fast-forward exclusivement vers `dev`. Aucun push ni
travail P1.2 ne fait partie de cette finalisation.

### P1.2 — Validation de l'enregistrement acceptée

Avant modification : arbre propre, deux commits P1.1 présents, fetch de `origin/dev`
et égalité avec `dev` à `1f61cb9`, tests complets sans cache et vet réussis.
L'index QMD ne renvoyait pas les règles de tentative ; les documents originaux
du checkout ont servi de référence. Les défauts ont été reproduits avant correction.

Les nouveaux tests couvrent les quatre types textuels par un même parcours et
le moteur clavier séparément : réponses correctes/incorrectes, enregistrement
avant la lecture suivante, sessions complètes/partielles, EOF vide et non vide,
Esc/Ctrl+C, aides et solutions, retries et révision, feedback et Entrées répétées,
nouvelles séances et rechargement. Ils passent par les commandes Cobra ou les
événements Bubble Tea, avec lecture du JSON réel après soumission. Les résultats
historiques retirés, les cinq champs v1, `stats` et `reset --yes` sont contrôlés.
Les erreurs de stockage sont exercées sur des liens synthétiques refusés par
P1.1, et la TUI est testée après correction de la cause et nouvelle validation.

Les tests échouent avec les sources de `1f61cb9` en overlay temporaire. Deux
mutations supplémentaires sont détectées : suppression de la sauvegarde commune
et suppression de la garde de feedback TUI. Aucun fichier utilisateur réel
n'est utilisé, et aucun code d'exercice n'est exécuté.

Contrôles finaux réussis sur macOS arm64 avec Go 1.27.3 : formatage des seuls
fichiers Go modifiés, `go test -count=1 ./...`, `go vet ./...`, `git diff --check`
et `go test -race -count=1 ./internal/app ./internal/tui ./internal/progress`.

La revue finale n'a identifié aucun défaut bloquant ou important. Les deux
lacunes mineures de tests sont corrigées dans `a60c819` : identifiants acquis
exacts, commande produisant réellement `tea.QuitMsg` et sauvegarde échouée suivie
d'une interruption sans progression artificielle ni modification du JSON.
Trois mutations passaient les anciennes assertions et échouent avec les tests
renforcés : identifiants permutés, commande non nulle ne quittant pas et progression
artificielle après erreur. La validation humaine finale est accordée le
8 novembre 2026 ; les tests complets sans cache, vet, race et contrôles de diff
et formatage ont de nouveau réussi avant le commit complémentaire.

Le binaire est aussi essayé dans un pseudo-terminal macOS isolé : Start training,
Browse chapters textuel, Browse chapters clavier, Keyboard shortcuts et retour
à l'accueil, erreur de sauvegarde TUI visible, interruption CLI par SIGINT et
abandon CLI par Esc suivi d'Entrée. Les sept scénarios vérifient le JSON et la
sortie du processus. Cela ne valide pas un émulateur macOS particulier, les
raccourcis interceptés par le système ni tous les états du terminal.

Les garanties contre coupure électrique, les écritures concurrentes et les
arrêts avant déclenchement de la sauvegarde restent exclues. Aucun curseur de
reprise ni stockage des réponses en échec n'est ajouté. Linux et Go 1.23 ne sont
pas validés par ces essais ; P1.3/P1.4 restent hors périmètre.

Pour une vérification complémentaire dans un terminal natif, depuis la racine
du dépôt (procédure fournie, non exécutée dans un émulateur natif) :

```sh
recording_dir="$(mktemp -d)"
go run ./cmd/cli-drill --progress "$recording_dir/progress.json"
go run ./cmd/cli-drill --progress "$recording_dir/progress.json" stats
```

Dans la TUI : Start training, saisir `zoxide`, Entrée, Esc, `g`, puis `q`.
Les statistiques doivent annoncer un exercice acquis et un chapitre pratiqué.
Relancer avec le même `--progress`, vérifier My progress, puis pratiquer le même
chapitre via Browse chapters : une nouvelle réponse ajoute une tentative,
sans dupliquer l'acquis. Keyboard shortcuts, `Ctrl+A`, puis Esc doit enregistrer
la réponse avant le retour à l'accueil. Tous ces essais restent dans le dossier
temporaire explicite.
