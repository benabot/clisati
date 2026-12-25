# Clisati — Remédiation de l’audit différentiel final

<a id="p66c3"></a>

## P6.6c.3 — Qualification du 25 décembre 2026

**GO conditionnel pour préparer P6.6d** sur le [Snapshot #75](RELEASE.md#p66c3)
de `5cb9c920af17ade13378b319e07a86e8733e8f28`. Les preuves du 14 décembre
ci-dessous restent datées de leur lot. Aucun accord de publication.

| Constat | Preuve et portée | Suite |
| --- | --- | --- |
| FD-01 | Rejeu réussi sur le Mach-O ARM64 extrait de l’archive attestée, macOS 27.3 (26C62). Détails ci-dessous. | Revoir en cas de changement du parcours. |
| FD-02 | Exclusion confirmée dans cinq inventaires. Notice et charte alignées localement sur la décision du mainteneur. | [Contrôles du SHA définitif et de la notice embarquée](../TODO.md#p51-banniere-webp). |
| FD-03 | Résolution physique XDG et HOME, protections et témoins lexicaux de la revue du 14 conservés. | Maintenir les refus S2 et la réserve S2-PORT-01. |
| FD-04 | Rejeu PTY EN/FR et trames successives de la revue du 14 conservés. | Limites S4 sur cadrage et délais. Aucun nouvel essai physique. |
| FD-05 | [Apple #27](https://github.com/benabot/clisati/actions/runs/51818674565) sur ce SHA, cinq jobs ignorés. Aucun nom `APPLE_SIGNING_*` renvoyé par la liste des variables du dépôt. | Garder les snapshots signés inactifs. Le chemin snapshot de `apple-package.sh` peut encore omettre le garde. |
| FD-06 | Inventaire stable, titre et publication contrôlés sur sources et fixtures. [Différentiel](RELEASE.md#p66c3). | [PKG stable exact](RELEASE.md#verification-pkg-stable) en VM propre avant approbation. |
| FD-07 | Attestation commune et manifeste RC2 rapprochés du Cask public. | Contrôle manuel des cinq sujets stables avant génération, puis accord distinct du canal. |

**FD-01.** HOME et XDG synthétiques, PATH vide. Les deux écritures de
`--progress` vide avant et après `reset --yes` donnent 24 refus EN/FR
(dossier courant, historique ou coexistence), huit avec dossier courant
sans progression et historique présent, huit sur base vierge (anglais par
défaut). Code 1, diagnostic localisé, entrées, inodes et octets inchangés.
Huit témoins par langue en coexistence, avec aide, version, chapitres,
refus sans confirmation, cible absente, chemins relatif et absolu puis
reset par défaut. Seule la progression visée disparaît lors des suppressions.

**FD-02.** Les 292 chemins et empreintes des fichiers du checkout propre
concordent avec chacun des quatre exports après retrait du préfixe.
Ni le nom de l’ancienne bannière ni les octets de [son SHA-256 historique](FINAL_DIFFERENTIAL_AUDIT.md#fd-02)
ne sont présents. Les deux ZIP Go pour
`v1.0.0-rc.2.0.20261225162308-5cb9c920af17` sont identiques, origine Git
au SHA complet, caches séparés, Go 1.27.5.

| Source contrôlée | SHA-256 observé |
| --- | --- |
| [ZIP GitHub](https://codeload.github.com/benabot/clisati/zip/5cb9c920af17ade13378b319e07a86e8733e8f28) | `2bf1eb09c987b0e95a8b32d74cb7f60ac114eb4b3e41da420bbc4e745da745a6` |
| [TAR.GZ GitHub](https://codeload.github.com/benabot/clisati/tar.gz/5cb9c920af17ade13378b319e07a86e8733e8f28) | `9730758cbe5ac07c70a3d7de6bde0482b00c55d9e7af2d663542aa4ca99c6c73` |
| Git local via `GOPROXY=direct` et [proxy Go](https://proxy.golang.org/github.com/benabot/clisati/@v/v1.0.0-rc.2.0.20261225162308-5cb9c920af17.zip) | `57cda74dff24ce7fdef314344cbd84bb24cb4c2c53dd55ec8a4c29c2ddd6db12` |

Aucun lien actif vers l’image dans les README. Conserver les gardes Git
et Release, la roadmap historique, la transition P4.3, les audits et archives.
La notice et la charte sont alignées localement sur la [décision du mainteneur](DECISIONS.md#p66c-identite),
en conservant l’exclusion, sans conclure sur les droits ni réécrire Git.
Les contrôles du SHA définitif et de la notice embarquée restent à effectuer.

**FD-03 et FD-04.** Les parcours XDG et de saisie n’ont pas changé depuis
RC2. La [qualification Go](COMPATIBILITY.md#p66c2) à `e71f05f` et la CI #59
couvrent le même code. Seuls sept documents ont changé entre ce SHA et
`5cb9c92`. Aucun motif de rejouer ces campagnes.

## Historique du lot initial

**14 décembre 2026. Lot local prêt pour la revue indépendante ciblée.**
L’[audit indépendant](FINAL_DIFFERENTIAL_AUDIT.md) conserve son verdict
**NO GO** sur `7eda496e7048b69b67373b7351ce736c38ced155`. Le lot est livré
sur `audit/final-differential-review` à partir de `cc19a6b`, dont le code
applicatif correspond à celui du SHA audité. Les résultats ci-dessous
portent sur des données synthétiques et sur les modifications locales.

## Constats et conditions de fermeture

| Constat | Décision, cause et correction | Preuves locales | Fermeture ou échéance |
| --- | --- | --- | --- |
| **FD-01 · P1** | Cobra fournissait la même chaîne vide pour une option omise et une valeur explicitement vide. `Flags().Changed("progress")` permet un refus EN/FR avant la sélection du fichier de progression dans les commandes concernées, dont l’accueil interactif, `train`, `stats`, `reset` et `prefs`. | RED sur le binaire issu de `7eda496` dans les 12 cas. Code 0 et disparition de la progression active. GREEN sur le binaire corrigé, code 1 et conservation des octets et inodes de chaque progression, des préférences et des fichiers voisins. Quatre essais avec `clisati/` sans progression et historique sous `cli-drill/`, ainsi que les témoins sans confirmation, cible absente, chemin relatif, reset par défaut, aide et version. | Revue ciblée puis rejeu des refus et témoins sur le binaire du Snapshot attesté du SHA retenu. |
| **FD-02 · P1** | Go neutralise `export-ignore` lors de la récupération Git. Le WebP est retiré de l’arbre candidat. La règle Git et le contrôle de release restent en place, ainsi que l’identité Clisati. | Sur `7eda496`, Go 1.27.5 a de nouveau produit un ZIP contenant le WebP de 40 268 octets et l’empreinte du rapport indépendant. Absence vérifiée dans l’arbre de fixture, les deux exports Git, le ZIP Go de fixture et les quatre archives GoReleaser. | Après le commit, vérifier sur le SHA réel l’arbre, les deux exports GitHub et le ZIP Go régénéré avant le tag. Contrôler le proxy après le push autorisé. Décision humaine consignée ci-dessous. |
| **FD-03 · P2** | `filepath.Join` simplifiait la base avant la traversée des liens. Les suffixes XDG et les deux noms de fichiers sont ajoutés en préservant les composants que résout le système. Les protections S2 et la priorité de `clisati/` s’appliquent aux chemins ainsi résolus. | RED sur `7eda496` pour XDG et HOME, sélection de la cible lexicale avec le reset par défaut. GREEN sur le fichier physique, cible lexicale intacte. Les tests Go vérifient également lecture, enregistrement des réponses et des préférences, coexistence, liens ordinaires, reset explicite et collision avec les préférences. | Confirmer ces parcours en revue ciblée et examiner les résultats sur le SHA retenu. La création sous un chemin que le système ne peut pas traverser reste soumise aux refus de S2. |
| **FD-04 · P2** | L’état de rejet d’une ligne empêchait de reconnaître le début de la deuxième trame. Le lecteur suit désormais chaque trame et réarme le délai existant à chaque ouverture reconnue. | RED sur `7eda496` en Go pour les trames adjacentes, fragmentées et incomplètes, et pour les actions de bilan `c`, `r`, `q` et Entrée. Sous PTY, deux tentatives ont été enregistrées pour une seule saisie légitime. GREEN en Go et sous PTY EN/FR, aucune tentative collée ni action de bilan consommée, réponse suivante intacte, délai d’arrêt vérifié sur une seconde trame incomplète. | Confirmer en revue ciblée. Les garanties restent celles des trames identifiables et des délais de S4. Le PTY constitue un rejeu automatisé sur macOS ARM64. |
| **FD-05 · P2** | La recette historique de snapshot signé peut produire un PKG sans garde. Garder la signature des snapshots inactive. Le workflow de tag transmet une version de tag qui impose le garde dans la construction et dans le contrôle du payload. | Chemin du tag vérifié dans les sources. Recettes PKG non signées avec les libellés RC et stable inspectées. `preinstall`, sa version Installer et le binaire universel incorporé concordent. | Avant toute nouvelle campagne de signature de snapshot, imposer le garde à tout nouveau PKG signé ou omettre le paquet. Tester le refus d’un nouveau PKG non gardé, même en `0.0.0`. |
| **FD-06 · P2** | L’inventaire public actuel réserve le PKG à la qualification. Maintenir sa distribution comme objectif de `v1.0.0`. | Vérification locale du garde sur deux produits non signés. La preuve porte sur ces recettes, sans passage par Installer. | Qualifier le véritable PKG candidat signé, notarisé et agrafé sur démarrage macOS propre. Adapter et revalider l’inventaire et les contrôles de publication avant diffusion stable. [Critères PKG](FINAL_DIFFERENTIAL_AUDIT.md#pkg). |
| **FD-07 · P3** | Le générateur Homebrew vérifie les artefacts individuellement. La cohérence entre les quatre archives et le manifeste relève du contrôle manuel de la release. | Procédure relue et précision ajoutée avant la répartition des fichiers par OS. | Comparer les digests et les preuves des cinq sujets à la même invocation du run de tag approuvé avant de générer le Cask. |

### Provenance et historique du WebP

Le [mainteneur a tranché le 25 décembre](DECISIONS.md#p66c-identite).
Les révisions publiques sont conservées. Voir les [résultats techniques et le suivi](#p66c3).

Pour la preuve locale, l’arbre de fixture part des fichiers suivis et
inclut le rapport livré, avec les octets du lot local. Il est construit
dans un dépôt temporaire sans commit, index, branche ni tag. Les exports
Git sont contrôlés en ZIP et TAR.GZ. Le ZIP de module est créé avec le code
`golang.org/x/mod/zip` livré dans Go 1.27.5, après neutralisation des
attributs d’export, puis validé avec `CheckZip`. Le téléchargement RED du
SHA audité utilise un cache Go isolé et un transport Git local uniquement.
Les preuves de fixture portent sur l’arbre local. La résolution Go et
les exports GitHub du futur commit restent à vérifier sur son SHA exact.
[Code Go de récupération Git](https://go.dev/src/cmd/go/internal/modfetch/codehost/git.go#L902).

## Validations locales

- Mac ARM64, macOS 27.2.1 (26B131), Go 1.27.5. Tests Go ciblés sur la base
  exacte et sur le lot, `go test -count=1 ./...`,
  `go test -race -count=1 ./...`, `go vet ./...`,
  `go build -mod=readonly ./...` et `go mod verify` réussis sur le lot.
- Scanners du dépôt réussis pour Linux et Darwin AMD64, CGO désactivé.
  La base govulncheck du 11 décembre 2026 signale uniquement
  GO-2026-5024 au niveau du module pour Windows. Les six coordonnées
  d’exceptions déplacées ont été actualisées, avec les mêmes règles et
  instructions sources.
- Binaire CLI exécuté sur données temporaires. Rejeu PTY ciblé FD-04,
  interruption d’un collage S4 et saisie Échap/flèches réussis.
- GoReleaser 2.20.6 a produit les quatre archives du snapshot local.
  Le vérificateur a contrôlé les quatre sommes, inventaires, architectures,
  métadonnées Go et notices. Les recettes locales du PKG attestent la
  présence du garde et des versions Installer `1.0.1` et `1.0.999`.
- Formatage Go, liens locaux modifiés et `git diff --check` contrôlés.

La prochaine étape est une revue indépendante ciblée des quatre
corrections et des trois suivis. Après le commit du mainteneur, obtenir
les neuf contrôles GitHub sur le même SHA, appliquer l’intégration protégée
et vérifier le Snapshot et l’attestation de ses quatre archives. La décision sur le
tag reste au mainteneur après ces preuves et les contrôles de sources.
[Conditions avant le tag](FINAL_DIFFERENTIAL_AUDIT.md#conditions-rc).

## Vérification indépendante ciblée du 15 décembre 2026

**GO POUR COMMIT ET QUALIFICATION GITHUB ORDINAIRE.** Aucune correction
bloquante supplémentaire identifiée dans le lot examiné. **NO GO avant
tag maintenu.** Cette conclusion actualise l’étape de revue annoncée
ci-dessus. Elle ne vaut ni acceptation du mainteneur ni autorisation de
signature ou de publication.

Base de travail `cc19a6b4be9ad8de774ddd1d518d8dbc707e26d7` sur
`audit/final-differential-review`. Le delta depuis `7eda496` jusqu’à cette
base est exclusivement documentaire. Revue des 17 chemins suivis modifiés
ou supprimés et du présent rapport non suivi. Configuration locale et
worktree ShellReflex hors lot. Essais sur macOS 27.2.1 (26B131) ARM64,
Go 1.27.5, HOME et XDG temporaires, données synthétiques.

### Résultats par constat

- **FD-01 · corrigé localement.** L’option persistante est fusionnée par
  Cobra avant le contrôle `Flags().Changed("progress")` dans
  `internal/app/cli_localization.go:101-109`. La lecture initiale des
  préférences permet de localiser le refus. Celui-ci précède les actions
  de l’accueil, de `train`, `stats`, `reset` et `prefs`. Sur le binaire
  de `7eda496`, 12 suppressions reproduites. Sur le binaire du lot, les
  deux syntaxes, les deux positions et les trois configurations de dossiers
  donnent 12/12 refus en anglais et 12/12 en français. Huit autres refus
  avec répertoire courant sans progression et historique présent. Code 1,
  diagnostic attendu, aucun changement des octets, inodes ou entrées des
  dossiers. Aucun fichier créé sur une base vierge. Témoins réussis pour
  aide, version, chapitres, absence de confirmation, chemin absent, chemins
  relatif et absolu valides et reset par défaut. À rejouer sur le Snapshot.
- **FD-02 · retrait local confirmé.** Le téléchargement Go par transport
  Git local de `7eda496` reproduit le WebP de 40 268 octets et le SHA-256
  de [FD-02](FINAL_DIFFERENTIAL_AUDIT.md#fd-02). Sur le lot, ni le chemin
  ni les mêmes octets ne subsistent dans les 257 fichiers candidats.
  Aucun lien de présentation actif trouvé. Les mentions historiques,
  `export-ignore` et le refus de `release_ci.verify_source_archive` sont
  conservés. Deux exports Git de l’arbre temporaire validés. ZIP Go
  régénéré directement depuis les fichiers bruts sans filtrage Git avec
  `x/mod/zip.CreateFromDir` et `CheckZip` de la chaîne installée. Les 257
  contenus concordent octet par octet. Le futur commit, ses exports
  distants et le proxy ne sont pas couverts par cette fixture.
- **FD-03 · corrigé localement.** `internal/xdg/xdg.go:22-52` et les
  deux appels à `DataDirectory.File` préservent les composants jusqu’à
  l’ouverture par le système. Aucune simplification lexicale résiduelle
  trouvée sur ces parcours. S2 utilise `filepath.Split` puis vérifie
  l’identité physique. Mauvaise suppression reproduite sur l’ancienne
  base pour XDG et HOME. Les deux bases corrigées passent chacune cinq
  configurations, y compris création, historique seul et coexistence.
  Lecture, langue, enregistrement, préférences et resets explicite et
  implicite concordent. La cible lexicale reste intacte. Refus confirmés
  pour collision avec les préférences, lien terminal, lien physique,
  dossiers confondus et parent intraversable avant `..`.
- **FD-04 · corrigé localement.** Dans `internal/app/training_input.go:21-81`,
  le rejet persiste jusqu’à la fin de ligne tandis que chaque ouverture
  réarme le cadrage et son délai. L’ancien binaire enregistrait la réponse
  collée. Aucune tentative collée sur le nouveau, réponse suivante comptée
  une fois. Trames adjacentes, fragmentées, incomplètes, troisième trame
  et ligne dépassant la limite vérifiées. Les huit cas de bilan EN/FR
  (`c`, `r`, `q`, Entrée) échouent sur la base et passent sur le lot.
  Sur un tube, deux trames complètes en 3,47 s au total passent le contrôle
  de délai individuel. Une seconde trame laissée ouverte est arrêtée après
  3,00 s sans écriture. Rejeu PTY EN/FR réussi, sans essai physique.
- **FD-05 · restriction opérationnelle suffisante pour la RC.** Le risque
  du snapshot signé subsiste. Laisser la signature inactive pour les pushs
  de `dev`. Activer les accords Apple seulement après promotion contrôlée,
  approuver uniquement le run de tag et retirer les accès après le job.
  Aucun réglage distant vérifié ou modifié ici. Pour les tags, les fixtures
  Installer `1.0.1` et `1.0.999` acceptent le garde exact et refusent son
  absence, sa modification ou une version divergente. Traiter FD-05 avant
  toute nouvelle signature de snapshot.
- **FD-06 · objectif v1.0.0 maintenu, canal en attente.** Deux assemblages
  synthétiques RC et stable confirment sept fichiers publics et huit sujets,
  PKG séparé. Qualifier le vrai paquet signé, notarisé et agrafé sur démarrage
  macOS propre. Adapter ensuite l’inventaire et les contrôles sur un nouveau
  SHA validé, puis vérifier les octets stables avant diffusion. Aucun ajout
  manuel à la RC. [Critères de diffusion](FINAL_DIFFERENTIAL_AUDIT.md#pkg).
- **FD-07 · procédure manuelle suffisante.** Avant répartition par OS,
  rapprocher les noms et SHA-256 des quatre archives et de `checksums.txt`
  des cinq sujets correspondants de la même attestation vérifiée. Exiger
  le dépôt, `release.yml`, le tag, le SHA et l’invocation approuvée, tentative
  comprise. Comparer les quatre sommes au manifeste et au Cask rendu.
  Refuser tout mélange. Le générateur seul ne vérifie pas cette concordance.

### Contrôles et décision avant tag

Les cinq tests Go ciblés échouent sur les sources de `7eda496` avec les
tests du lot fournis par `go test -overlay`, puis passent sur le lot.
`go test -count=1 ./...`, `go test -race -count=1 ./...`, `go vet ./...`,
`go build -mod=readonly ./...` et `go mod verify` réussis. Aucun fichier
signalé par `gofmt -l`. Trois contrôles PTY ciblés et sept tests Python
de contexte, assemblage, exports, attestation et payload réussis.

`python3 -B .github/scripts/quality.py` réussi. Les 13 entrées de
`scanner-baseline.json` ont été comparées à HEAD et aux lignes sources.
Seuls six numéros de ligne changent, quatre de +18 dans `xdg.go` et deux
de −1 dans `root.go`. Règles, cibles, colonnes, messages et instructions
inchangés. Égalité exacte avec les diagnostics observés, doublons compris.
Linux amd64 compte 8 gosec et 2 staticcheck, Darwin amd64 10 et 3.
govulncheck retrouve uniquement le signalement Windows déjà documenté.

Après le commit du mainteneur, contrôler l’arbre et régénérer le ZIP Go
du SHA exact. Après le push autorisé, vérifier les exports GitHub ZIP et
TAR.GZ et le ZIP du proxy pour cette révision. Obtenir les neuf contrôles
avant promotion protégée du même SHA dans `dev`, vérifier le Snapshot et
l’attestation de ses quatre archives puis rejouer les témoins FD-01.
Pour la bannière, voir la [décision du 25 décembre](DECISIONS.md#p66c-identite).
L’acceptation explicite du mainteneur et l’autorisation du tag exact
restent requises avant la campagne privilégiée.
