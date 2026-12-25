# Distribution de Clisati

## Produire un snapshot local

La chaîne utilise **GoReleaser OSS 2.20.6** et **Go 1.27.5**. Le module
déclare Go 1.26.0. `GOTOOLCHAIN=local` sélectionne le Go installé.
Depuis la racine du dépôt, créer une configuration temporaire pour
conserver tout snapshot déjà présent dans `dist/`.

```sh
export GOTOOLCHAIN=local GOWORK=off GOFLAGS=-mod=readonly
go version
goreleaser --version
snapshot_dir=$(mktemp -d)
printf 'dist: "%s/output"\n' "$snapshot_dir" > "$snapshot_dir/goreleaser.yaml"
cat .goreleaser.yaml >> "$snapshot_dir/goreleaser.yaml"
goreleaser check -f "$snapshot_dir/goreleaser.yaml"
goreleaser release --snapshot -f "$snapshot_dir/goreleaser.yaml"
```

Les quatre archives et `checksums.txt` constituent le lot à qualifier.
Les binaires intermédiaires et fichiers JSON/YAML servent à la construction.
GitHub Actions produit dans `dist/` sur un checkout neuf. `--clean`
supprime toute sortie du dossier configuré.

La [configuration](../.goreleaser.yaml) est au format 2 et référence le
schéma `v2.20.6`. Les builds de `./cmd/clisati` sont en mode modules
`-mod=readonly`, avec `-trimpath`, `-buildvcs=true`, CGO désactivé,
`GOAMD64=v1` et `GOARM64=v8.0`. L’horodatage des entrées des archives
vient du commit. Les métadonnées intégrées par Go consignent la
toolchain, le SHA, l’heure du commit et l’état de l’arbre. Une égalité
bit à bit entre hôtes ou entre reconstructions n’a pas été vérifiée.

| Type | Identifiant | Usage |
| --- | --- | --- |
| Local | `dev` | Développement depuis les sources. SHA Git via Go, ou `unknown`. |
| Snapshot | `0.0.0-snapshot.<SHA complet>` suivi de `-dirty` si l’arbre a des changements | Sortie locale de test, possible sans tag. `-dirty` indique que le SHA seul ne suffit pas à reproduire cette sortie. |
| Candidate | `v1.0.0-rc.1` | Première prérelease obligatoire, à la convergence de P5.2 et P5.3, sur le SHA explicitement autorisé. |
| Stable | `v1.0.0` | Publication après validation de la candidate, sur le commit autorisé de `main`. |

`clisati --version` affiche `clisati version <identifiant> (SHA <révision>)`
avec le SHA `vcs.revision` intégré par Go. GoReleaser injecte le même
identifiant que celui du nom de l’archive. Hors snapshot l’identifiant
est le tag complet, avec un seul `v`. L’affichage est commun aux deux
langues, avec l’option décrite dans l’aide EN/FR. Le chemin version
intervient avant l’accès aux préférences, à la progression et à la TUI.

`--snapshot` exclut les étapes de publication. La configuration désactive
aussi GitHub Releases avec `release.disable: true`. La recette ne demande
ni tap Homebrew, ni jeton de publication, ni certificat.
[Cycle de distribution](DECISIONS.md#cycle-v1).

## Vérifier les archives

Les quatre archives `clisati_<version>_<os>_<arch>.tar.gz` contiennent
`clisati` (`0755`), `LICENSE`, `THIRD_PARTY_NOTICES.md` et `README.md`
(chacun `0644` pour les documents). Les quatre fichiers sont à la racine.
Les fichiers
sont archivés avec un propriétaire et un groupe `root`, sans chemin
du poste de compilation. BSD et Windows sont hors de cette matrice.

```sh
# Ajouter --dirty si l’arbre de construction était modifié.
python3 -B .github/scripts/snapshot.py "$snapshot_dir/output" "$(git rev-parse HEAD)" --go 1.27.5
python3 -B .github/scripts/qualify.py "$snapshot_dir/output" darwin_arm64 "$(git rev-parse HEAD)"
```

Le 11 décembre 2026, `goreleaser check` et la production ont réussi sur
macOS ARM64 27.2.1 (26B131), sans tag. Le premier essai hors réseau a
échoué faute de cache de modules complet. La production réussie a
utilisé le proxy et les sommes Go publics pour les versions déclarées,
avec un environnement vidé des variables héritées et un `HOME`
temporaire. Le SHA de base est `cae098d8718a84b7e6f1e5cc2ee29df521abe51c`.
Le nom du snapshot inclut `-dirty` et les quatre binaires portent
`vcs.modified=true`.

Le mainteneur a accepté le résultat de la campagne et l’utilisation du
proxy Go pour compléter le cache de compilation. L’exécution hors ligne
a été vérifiée séparément sur le binaire macOS ARM64 extrait.
[Acceptation locale](DECISIONS.md#acceptation-p521).

| Fichier dans `dist/` (avec `<version>` = `0.0.0-snapshot.cae098d8718a84b7e6f1e5cc2ee29df521abe51c-dirty`) | Octets |
| --- | ---: |
| `clisati_<version>_darwin_arm64.tar.gz` | 2 382 539 |
| `clisati_<version>_darwin_amd64.tar.gz` | 2 555 960 |
| `clisati_<version>_linux_arm64.tar.gz` | 2 302 898 |
| `clisati_<version>_linux_amd64.tar.gz` | 2 527 086 |
| `checksums.txt` | 622 |

Les quatre sommes concordent. Les trois documents de chaque archive
sont identiques aux sources du dépôt. `file`, `go version -m`, `otool`
et `llvm-readelf` ont confirmé le format, la cible, la liaison, le
niveau CPU et les 23 modules documentés dans les notices. Le binaire
macOS ARM64 extrait a lancé l’aide, les chapitres, une première séance
et les statistiques avec progression synthétique. La capture sous
PTY a vérifié la sauvegarde et la restitution de `termios` après
`SIGTERM`. Les témoins de refus réseau, d’exécution externe et de
lecture Homebrew ont réussi. [Résultats et limites par cible](COMPATIBILITY.md#snapshot-p521).

## Archives de sources et bannière WebP

Les distributions binaires GoReleaser excluent l’ancienne bannière WebP
et la génération d’archives de sources GoReleaser est désactivée. GitHub
produit ses propres archives ZIP et TAR.GZ. Le 11 décembre 2026, les
archives ci-dessous ont été téléchargées et ouvertes, chacune avec 231
entrées sous la racine du SHA exact. Le fichier `.gitattributes` est présent
et `docs/assets/cli-drill-hero.webp` est absent dans les deux formats.

| Format à `c018b74a086ff84d04bbb592c933f0164617246f` | SHA-256 observé |
| --- | --- |
| [ZIP](https://codeload.github.com/benabot/clisati/zip/c018b74a086ff84d04bbb592c933f0164617246f) | `dfc6423b47213aa063e1d7c28924deff876bff69209f6a5b2574112ce38f168b` |
| [TAR.GZ](https://codeload.github.com/benabot/clisati/tar.gz/c018b74a086ff84d04bbb592c933f0164617246f) | `7f3fdb4fc07354632a9fc106186f03354172cbb7c0bda0f27c02724f716ecc17` |

Avant le tag, contrôler l’arbre, les deux exports GitHub et le ZIP du
module Go sur le SHA retenu. Go neutralise `export-ignore` et le lot
FD-02 a retiré le fichier de l’arbre candidat. Après le push
autorisé, contrôler le ZIP servi par le proxy Go. [Décision sur la provenance et l’historique](DECISIONS.md#p66c-identite) ·
[Suivi technique](../TODO.md#p51-banniere-webp) ·
[Archives de sources GitHub](https://docs.github.com/en/repositories/working-with-files/using-files/downloading-source-code-archives).

<a id="p522-ci"></a>

## P5.2.2 — CI, snapshots et qualification

| Workflow | Déclencheurs | Périmètre |
| --- | --- | --- |
| [CI](../.github/workflows/ci.yml) | Push de branche sauf `dev`, et `pull_request` | `go test -count=1 ./...` avec Go 1.26.12 et 1.27.5 sur Ubuntu AMD64, et 1.27.5 sur macOS ARM64. Ubuntu AMD64 en Go 1.27.5 ajoute `go test -race -count=1 ./...`, `go vet ./...`, `go build -mod=readonly ./...` et `go mod verify`. Le job qualité centralise les scanners, le formatage, les workflows et les fixtures d’autorisation. |
| [Snapshot](../.github/workflows/snapshot.yml) | Push de branche | Un build sur Ubuntu AMD64 part du SHA exact et exige un arbre propre. Après `goreleaser check`, `goreleaser release --snapshot` produit et vérifie les quatre cibles. Les jobs natifs téléchargent par ID d’artefact et extraient les binaires de ce lot. |

Les deux workflows annulent les exécutions précédentes sur la même ref
et fixent des limites par job. `pull_request` contrôle les contributions
externes sans secret de publication. Les checkouts ne persistent pas
leurs identifiants. Le jeton reçoit `contents: read`. Le lot Actions
contient les quatre `.tar.gz` et leurs sommes SHA-256, avec une
conservation de sept jours. Le binaire Go, ses notices, les permissions
et formats sont vérifiés dans la production, puis le nom de version, le
SHA affiché et les parcours natifs sur chacun des quatre runners.
[Qualifications natives](COMPATIBILITY.md#p522-native) ·
[Recommandations GitHub Actions](https://docs.github.com/en/actions/reference/security/secure-use).

Les versions Go 1.26.12 et 1.27.5 figuraient comme correctifs maintenus le
11 décembre 2026. Go 1.26.0 reste le plancher du module, Go 1.27.5 la
toolchain de production. Les références suivantes ont été résolues dans
les dépôts officiels jusqu’à leur commit. [Versions Go](https://go.dev/dl/) ·
[GoReleaser OSS 2.20.6](https://github.com/goreleaser/goreleaser/releases/tag/v2.20.6).

| Action | Version | SHA épinglé |
| --- | --- | --- |
| `actions/checkout` | v7.0.1 | `3d3c42e5aac5ba805825da76410c181273ba90b1` |
| `actions/setup-go` | v7.1.0 | `d8cbb8045d7f43706b9177cceb36c1f91a6644d5` |
| `goreleaser/goreleaser-action` | v7.3.0 | `a4f02ab5355a589de60d917a659ce617ed19b3de` |
| `actions/upload-artifact` | v7.0.2 | `cf430e030ddbb5b0abf93d22962f4752f3646cd9` |
| `actions/download-artifact` | v8.0.2 | `9000827ccba6bdab643e8b6fd33ac0654aef8333` |
| `actions/attest` | v4.2.2 | `1e69f48acb82d1966a394da916b4c1698aa569d6` |

### Scanners et diagnostics revus

`actionlint` **v1.7.12** vérifie la syntaxe et les expressions Actions.
`govulncheck` **v1.10.0**, `gosec` **v2.30.0** et Staticcheck **2026.2.2**
(module **v0.8.2**) sont installés avec `go install ...@version` par la CI.
[Le script qualité](../.github/scripts/quality.py) analyse Linux et Darwin
AMD64 en mode CGO désactivé et échoue sur les erreurs d’analyse et les
nouveaux diagnostics. Le relevé exact de [la base de scanners](../.github/scripts/scanner-baseline.json)
fixe la cible, la règle, l’emplacement, le diagnostic et la ligne de source.
Toute modification de ce périmètre demande une revue.

| Diagnostic visible | Justification et portée |
| --- | --- |
| `GO-2026-5024` | `x/sys@v0.30.0`, niveau module seulement, plateforme Windows hors diffusion. Toute remontée au niveau paquet ou symbole fait échouer le contrôle. Le catalogue OSV reste actualisé en ligne. |
| G115, trois emplacements | Conversion de descripteurs de fichiers du système vers le champ signé de `pollfd`, sur les parcours TTY et de collage. Le descripteur est fourni par l’OS. |
| G602, un emplacement | L’écriture du préfixe de capture est dominée par le test `i < len(prefix)`. |
| G103, deux emplacements, et SA1019, Darwin seulement | Pointeurs vers les buffers du syscall de lecture de métadonnées ACL de l’adaptateur Darwin, utilisé pour refuser une écriture quand la sécurité ne peut pas être établie. La dépréciation de ce syscall reste visible. |
| G304 et G703, quatre emplacements | Les chemins synthétisés sous la base XDG/HOME sélectionnée par l’utilisateur sont examinés volontairement par `Lstat`, `Stat` ou l’ouverture en lecture de `/.` pour vérifier un dossier et sa traversée. Cette vérification ne donne pas accès à un fichier arbitraire via une réponse d’exercice. Elle relève du modèle local de confiance d’APP-06 et des garanties S2. |
| ST1005, deux diagnostics au même emplacement | Phrase anglaise historique de capture clavier, conservée avec sa casse et sa ponctuation en tant que diagnostic utilisateur. |

Les différences de couverture et les alertes historiques sont décrites
dans les [preuves S3](CLIPBOARD_SAFETY.md#vérification),
[l’audit](SECURITY_AUDIT.md) et le [contrat XDG](CLISATI_TRANSITION.md#politique-xdg-et-correction-app-06).
P5.2.2 reprend aussi les emplacements présents à `c018b74` qui dépassent
le relevé S3, sans changer le code de stockage ni élargir l’exception à
une famille de règles.

### Garde-fou de publication

[Le garde-fou](../.github/scripts/release_guard.py) vérifie séparément le
ref d’événement, le SHA attendu, le SHA compilé, le tag résolu et le
checkout. Pour une stable, il exige la concordance avec le sommet de
`origin/main` fraîchement récupéré. Les tests utilisent des dépôts
synthétiques et couvrent les refus de publication ainsi que la séparation
des canaux GitHub, Homebrew candidat et Homebrew stable.
[Chaîne de release et autorisations](#release-pipeline).

### Attestation sur dev

Le job d’attestation s’exécute après les quatre qualifications, uniquement
sur `dev` dans le dépôt public `benabot/clisati`. Il atteste les quatre
archives téléchargées dans le même workflow, sans checkout. Ses
permissions supplémentaires sont `id-token: write` et
`attestations: write`. GitHub fournit ce mécanisme aux dépôts publics.
L’attestation associe le digest à la provenance GitHub Actions. La
sécurité du code, la signature Apple et la reproductibilité bit à bit
s’évaluent séparément. Après chaque run sur `dev`, vérifier les
archives téléchargées avec `gh attestation verify <archive> -R benabot/clisati`.
[Attestations GitHub](https://docs.github.com/en/actions/how-tos/secure-your-work/use-artifact-attestations/use-artifact-attestations).

### Campagne locale du 11 décembre 2026

| Contrôle | Résultat observé |
| --- | --- |
| Go sur macOS ARM64 27.2.1 (26B131) | Tests complets avec Go 1.26.12 et 1.27.5. Race, vet, build readonly et vérification des modules réussis avec 1.27.5. Formatage conforme. |
| Version | Builds locaux `dev` avec SHA Git et `unknown` vérifiés. Correspondance archive, tag et version affichée pour `v1.0.0-rc.1` et `v1.0.0` vérifiée sur des tags de fixture dans un dépôt temporaire, publication désactivée. |
| GoReleaser et archives | `check`, snapshot local `-dirty`, quatre sommes SHA-256, modes, formats, métadonnées et 23 modules vérifiés. Production dans un dossier temporaire et anciennes sommes de `dist/` revérifiées. |
| Binaire macOS ARM64 extrait | Version, aides et corpus EN/FR, première séance, progression, préférences et modes réussis. Suite PTY sous `sandbox-exec`, restitution de `termios`, témoins IPv4/IPv6 et lancements `sh`, Bash et Zsh validés. |
| Qualité et garde-fou | Actionlint et ShellCheck locaux, analyses de sources Linux/Darwin AMD64, et tests des refus et acceptations synthétiques réussis. Aucun nouveau diagnostic hors des exceptions documentées. |

<a id="premier-run-p522"></a>

### Premier run GitHub Actions du 11 décembre 2026

Le mainteneur a poussé `26ca38a71ca5c8ef3bf611de28aaf05f5f3db3c2` sur
`build/p522-github-actions`. La CI a réussi, y compris les tests Go macOS
ARM64, les deux jobs Go Linux et les contrôles de qualité. Le job
GoReleaser a construit les quatre archives et vérifié les sommes et
métadonnées. Trois qualifications ont échoué. Au relevé de 16 h 54
(Europe/Paris), la qualification macOS ARM64 était en file sans runner
attribué.
[CI 48816450442](https://github.com/benabot/clisati/actions/runs/48816450442) ·
[Snapshot 48816450362](https://github.com/benabot/clisati/actions/runs/48816450362).

- **Linux ARM64 et AMD64.** Les témoins TCP ont réussi côté parent et
  les contrôles du namespace enfant sont passés. Le code 99 a arrêté le
  témoin enfant avant les parcours Clisati. Une VM Linux ARM64 de recette
  a confirmé `ENETUNREACH` en IPv4 et `EADDRNOTAVAIL` en IPv6 dans un
  namespace neuf avec `lo` inactive et sans adresse source IPv6 utilisable.
  La recette accepte ce dernier code uniquement pour le témoin IPv6
  Linux isolé et indique désormais la famille et le nom de l’erreur.
  [Isolation réseau Linux](https://man7.org/linux/man-pages/man7/network_namespaces.7.html).
- **macOS Intel.** Le parcours CLI hors ligne et plusieurs scénarios PTY
  sont passés. Le scénario S4 est revenu à l’écran de préparation après
  l’envoi d’Échap seul. Le délai réel du runner n’a pas été mesuré. En
  local, porter la pause de 15 à 120 ms reproduit le même écran, conforme
  au délai S4 de 50 ms pour une touche Échap isolée. La recette PTY envoie
  maintenant `ESC[` ensemble et fragmente le reste du marqueur. Un test Go
  émet le marqueur octet par octet. Les assertions sur la progression et
  la restauration du terminal sont conservées.
  [Job macOS Intel](https://github.com/benabot/clisati/actions/runs/48816450362/job/150094004151) ·
  [Limites S4](INPUT_DIAGNOSTICS_SAFETY.md#limites-et-alternatives).

Le mainteneur a activé le signalement privé le 11 décembre 2026.
L’API GitHub a confirmé l’activation lors de cette vérification.
[Procédure de signalement](../SECURITY.md).

Les contrôles locaux du correctif ont reproduit le cas IPv6 dans la VM
Linux ARM64 et vérifié le filtrage des codes côté Python. Sur macOS ARM64,
la recette PTY corrigée passe avec une pause de 240 ms après `ESC[`.
La suite Go, `go vet` et le build Go readonly ont réussi.

<a id="deuxieme-run-p522"></a>

### Deuxième run GitHub Actions du 11 décembre 2026

Sur `92406e610b8fe12fd2035b20ff02bfed69623cdf`, la CI, GoReleaser et
les deux qualifications macOS ont réussi. Les jobs Linux ARM64 et
AMD64 ont passé les témoins réseau IPv4/IPv6, les parcours hors ligne,
le PTY et S4, ainsi que les lancements par sh, Bash et Fish. Ils se sont
arrêtés sur l’assertion exigeant que `XDG_DATA_HOME` reste entièrement
vide après les lancements.
[CI 48822310771](https://github.com/benabot/clisati/actions/runs/48822310771) ·
[Snapshot 48822310773](https://github.com/benabot/clisati/actions/runs/48822310773) ·
[Linux ARM64](https://github.com/benabot/clisati/actions/runs/48822310773/job/150114845395) ·
[Linux AMD64](https://github.com/benabot/clisati/actions/runs/48822310773/job/150114845447).

La reproduction dans la VM QEMU ARM64 a utilisé Fish 3.7.0. Pour
`--version` et `chapters`, le binaire lancé directement laisse la
base XDG vide. Fish seul avec `--no-config` crée le répertoire vide
`$XDG_DATA_HOME/fish/` en mode `0700`. La trace du lancement depuis Fish
montre le même `mkdirat` avant l’`execve` du binaire. Aucun fichier
n’apparaît sous cette base. La recette donne à Fish une base de fixture
distincte et remet `XDG_DATA_HOME` à la base Clisati juste avant
`exec`. Cette base doit rester vide après chaque lanceur. Un témoin
négatif qui y crée `clisati/` sous Fish a bien été refusé.
[Répertoires XDG de Fish](https://fishshell.com/docs/3.7/language.html#configuration-files).

La commande `qualify.py <archives> linux_arm64 92406e610b8fe12fd2035b20ff02bfed69623cdf --ssh`
a terminé avec le statut 0 dans la VM QEMU/HVF ARM64, avec l’espace
utilisateur Ubuntu 24.04.3, le noyau Linux 6.18.60 et un volume ext4.
Le binaire venait de l’artefact Actions original, dont les quatre
sommes ont été vérifiées. La recette a couvert le confinement réseau,
les parcours CLI et PTY, les modes et le stockage, sh/Bash/Fish,
les recherches de presse-papiers X11 et Wayland sans exécution
d’auxiliaire, ainsi que l’entraînement, les statistiques et l’aide
avec PTY via SSH en boucle locale. Cette validation porte sur ARM64
virtualisé. Le troisième run a ensuite confirmé le correctif sur les
deux runners Linux.

<a id="qualification-p522"></a>

### Qualification et acceptation du 11 décembre 2026

Le mainteneur a accepté P5.2.2 sur le SHA
`676415055c39cc1af39d53761b2b4d8fe47d66f6`. La troisième validation
sur `build/p522-github-actions` compte neuf jobs réussis, dont
GoReleaser et les quatre qualifications natives sous macOS 15.8.3
et Ubuntu 24.04.5 LTS.
[CI de la branche](https://github.com/benabot/clisati/actions/runs/48826935134) ·
[Snapshot de la branche](https://github.com/benabot/clisati/actions/runs/48826934735) ·
[Matrice et preuves par plateforme](COMPATIBILITY.md#p522-native).

Après intégration et publication du même SHA dans `dev`, dix jobs ont
réussi. L’attestation SLSA de provenance `79919412` identifie le
workflow Snapshot lancé depuis `refs/heads/dev`, le commit et les
digests SHA-256 des quatre archives `.tar.gz` de ce run.
[CI dev](https://github.com/benabot/clisati/actions/runs/48828413390) ·
[Snapshot dev](https://github.com/benabot/clisati/actions/runs/48828413508) ·
[Attestation](https://github.com/benabot/clisati/attestations/79919412).

<a id="cloture-p522"></a>

### Clôture définitive publiée sur dev

Le commit de clôture `8fb7371dacb89cf855fb61cc3d5e0fbbef4e7fc5` est
publié sur `dev` sous les neuf checks obligatoires. Les dix jobs sur
`dev` ont réussi, y compris l’attestation de provenance des quatre
archives. Les deux premières tentatives du Snapshot ont été annulées
faute de runner macOS ARM64 disponible, sans échec applicatif relevé.
La troisième tentative a réussi.
[CI dev](https://github.com/benabot/clisati/actions/runs/48835895893) ·
[Snapshot dev](https://github.com/benabot/clisati/actions/runs/48835896195) ·
[Attestation de provenance](https://github.com/benabot/clisati/attestations/80004888).

Ces preuves qualifient les snapshots des workflows. La qualification
signée locale relève de P5.2.3a et celle de la candidate reste liée
aux réserves de diffusion et à P5.3.
[Protections et réserves](DECISIONS.md#protections-p522).

<a id="ci-qualification-optimization"></a>

### Qualification de l’optimisation CI

Sur la branche `ci/qualification-optimization`, un seul push du commit
relu déclenche les quatre contrôles CI et les cinq contrôles Snapshot
obligatoires. Vérifier leurs neuf réussites sur le SHA exact avant la
promotion par fast-forward. Les deux qualifications Linux doivent
réussir, dont le scénario SSH sur AMD64. Consulter l’étape de préparation
Linux pour relever les installations réellement effectuées. Elle installe
seulement les outils manquants et actualise l’index APT si une première
installation échoue.

Après le push du même SHA dans `dev`, attendre les six jobs Snapshot,
dont l’attestation. Le build et les quatre qualifications portent sur ce
lot construit sur `dev`. Vérifier les quatre archives avec
`gh attestation verify`, ainsi que la ref `refs/heads/dev`, le SHA et
les digests. Vérifier l’absence de second lancement de CI sur le push
de `dev`. Les quatre résultats CI sont ceux du push préalable sur la
branche de travail.
[Procédure d’intégration](../AGENTS.md#integration-protegee) ·
[Décision et limites](DECISIONS.md#decision-ci-qualification-optimization).

Le 14 décembre 2026, les neuf contrôles ont réussi sur
`347843209c6314548ec59cd1e277addecf1e53dc`. Le mainteneur a promu le
même SHA en fast-forward sur `dev`. Les six jobs Snapshot ont réussi
en 2 min 08 s et les quatre archives ont été attestées. Les quatre jobs
CI n’ont pas été relancés. Apple a été ignoré conformément à sa politique.
La suite Python locale de ce lot comptait 83 tests réussis sur 83.
[CI de la branche temporaire](https://github.com/benabot/clisati/actions/runs/49357165337) ·
[Snapshot de la branche temporaire](https://github.com/benabot/clisati/actions/runs/49357165251) ·
[Snapshot de dev](https://github.com/benabot/clisati/actions/runs/49372900832) ·
[Attestation des quatre archives](https://github.com/benabot/clisati/attestations/81198006).


<a id="p523a-apple"></a>

## P5.2.3a — Distribution Apple locale

Le mainteneur a accepté le lot local le 12 décembre 2026 sans réserve
bloquante. L’acceptation couvre les deux archives signées et notarisées
et le PKG universel signé, notarisé et muni de son ticket.
[Clôture sur dev](#cloture-p523a) · [Automatisation P5.2.3b](#p523b-apple) ·
[Acceptation et réserves](DECISIONS.md#acceptation-p523a).

### Construire et notariser un snapshot

Sur macOS, depuis la racine du dépôt, lancer les scripts avec les deux
empreintes SHA-1 publiques, le Team ID et le nom du profil `notarytool`
du trousseau. La recette utilise Xcode, Go 1.27.5, GoReleaser OSS 2.20.6
et Python 3.9 ou ultérieur. Une boîte de dialogue macOS peut demander
l’autorisation d’utiliser la clé de signature. Les scripts ne lisent
aucun mot de passe.

```sh
apple_work=$(scripts/apple-prepare.sh "$application_sha1" "$installer_sha1" "$apple_team_id")
scripts/apple-notarize.sh "$apple_work" clisati-notary
```

[`apple-prepare.sh`](../scripts/apple-prepare.sh) ajoute un `dist` isolé
à une copie temporaire de `.goreleaser.yaml` et compile les quatre cibles.
Il signe les Mach-O Darwin ARM64 et AMD64 avec Developer ID Application,
Hardened Runtime et horodatage sécurisé. Il assemble ensuite le binaire
universel avec `lipo` et signe le résultat. Les options de compilation et
la version snapshot de GoReleaser s’appliquent aux quatre builds. La
commande ne crée aucun tag et le répertoire `dist/` du dépôt est préservé.

[`apple-package.sh`](../scripts/apple-package.sh) construit le PKG à partir
du binaire universel signé. Le script contrôle le contenu après extraction,
les modes et propriétaires du bordereau, la confiance et l’horodatage du
PKG ainsi que l’empreinte publique du certificat Installer effectivement
utilisé. Il est appelé par `apple-prepare.sh`.

[`apple-notarize.sh`](../scripts/apple-notarize.sh) produit `final/` après
acceptation par Apple du ZIP et du PKG. Il recoupe les CDHash du journal
Apple avec les deux exécutables individuels et les deux tranches du binaire
universel. Les archives `tar.gz` reprennent à l’octet près les exécutables
du ZIP. Les entrées sont à la racine, en `root:root`, avec `clisati` en
`0755` et les trois documents en `0644`. Le script joint le ticket au PKG,
vérifie sa signature et son évaluation Gatekeeper en mode installation,
puis calcule `final/checksums.txt`.

Pour reprendre une attente interrompue, relancer `apple-notarize.sh` avec
le même répertoire et le même profil. Les reçus `notary/*.submit.plist`
donnent les UUID. Les résultats `*.result.plist` et les journaux
`*.log.json` restent à côté. Avec un reçu incomplet, consulter
`xcrun notarytool history --keychain-profile clisati-notary` et retrouver
la soumission dans le créneau du transfert avant de reconstituer le
reçu via `notarytool info <UUID> --output-format plist`. Vérifier
l’association de l’UUID à l’artefact exact avant la reprise. En cas d’arrêt
forcé laissant `.notary-lock`, retirer ce répertoire vide uniquement après
avoir vérifié que le traitement est arrêté.

Apple publie les tickets des exécutables autonomes pour la vérification en
ligne. `stapler` accepte le PKG. Le ZIP intermédiaire et les exécutables
autonomes ne peuvent pas recevoir de ticket joint. Pour les archives CLI,
contrôler la signature de chaque binaire extrait et faire correspondre son
CDHash au journal `Accepted`. Une évaluation `spctl --type execute` de Mach-O
nu peut appliquer un critère d’application et signaler que le fichier est
valide mais n’est pas une application.
[Notarisation Apple](https://developer.apple.com/documentation/security/notarizing-macos-software-before-distribution) ·
[Workflow et stapling](https://developer.apple.com/documentation/security/customizing-the-notarization-workflow) ·
[Diagnostic Apple](https://developer.apple.com/documentation/security/resolving-common-notarization-issues).

### PKG et recette P5.3

Le PKG déclare `arm64,x86_64` à Installer. Le reçu stable est
`io.github.benabot.clisati`. Sa version numérique est `0.0.0` pour les
snapshots locaux, tandis que le nom de fichier et `clisati --version`
portent l’identifiant complet du snapshot. La [séquence numérique P5.3](#p53-pkg)
réserve une plage aux candidates et aux correctifs.
Avec le même reçu, une réinstallation ou une mise à jour vise les mêmes
fichiers. Installer compare les versions du reçu. Le comportement effectif
à version égale, à la montée de version et au retour arrière relève de P5.3.

Le binaire est livré dans `/usr/local/bin/clisati` en `0755`. Les licences
sont dans `/usr/local/share/doc/clisati/` en `0644`. Le bordereau fixe les
répertoires en `0755` et les propriétaires en `root:wheel`. Le payload
contient ces trois fichiers et leurs répertoires. Il ne contient aucun
script d’installation ou service et n’écrit dans aucun emplacement XDG.

`/usr/local/bin` permet de placer la CLI dans un emplacement conventionnel.
Sur le Mac de validation, les chemins `/usr/local/bin/clisati` et
`/opt/homebrew/bin/clisati`, le dossier de notices et le reçu étaient
absents. Le préfixe Homebrew d’Apple Silicon, `/opt/homebrew`, est distinct
mais le `PATH` peut privilégier l’un des deux binaires. Sur Intel ou en
mode Rosetta, Homebrew peut utiliser `/usr/local`. Une installation
existante peut alors entrer en collision sur `bin/clisati`. Contrôler aussi
les propriétaires et permissions des répertoires partagés avant et après
installation. La qualification de cette coexistence reste ouverte.
[Préfixes Homebrew](https://docs.brew.sh/FAQ).

Sur une VM macOS jetable, démarrer depuis un instantané propre et conserver
la quarantaine normale d’un fichier téléchargé. Vérifier les sommes,
`pkgutil --check-signature`, `xcrun stapler validate` et
`spctl --assess --type install`, puis installer sur la VM via Installer.
Relever `type -a clisati`, le reçu avec `pkgutil --pkg-info` et son inventaire
avec `pkgutil --files io.github.benabot.clisati`. Vérifier les modes, l’aide et
une séance avec des données XDG synthétiques. Avant de revenir à l’instantané,
rejouer une réinstallation, puis une mise à jour de la recette avec un PKG
numériquement plus récent. La désinstallation P5.3 doit vérifier la propriété
de chaque fichier à retirer, préserver toute installation concurrente et les
données XDG, puis oublier le reçu. `pkgutil --forget` oublie uniquement le
reçu. Rejouer sur Intel et sur le plus ancien macOS retenu, en incluant un cas
de collision simulé avec un fichier ou un lien déjà présent dans `/usr/local/bin`.

<a id="preuves-p523a"></a>

### Preuves locales du 12 décembre 2026

Sur Apple Silicon et macOS 27.2.1 (26B131), avec Xcode 27.2 (27B52),
Go 1.27.5 et GoReleaser OSS 2.20.6, le snapshot porte la version
`0.0.0-snapshot.8fb7371dacb89cf855fb61cc3d5e0fbbef4e7fc5-dirty`.
Les deux Mach-O et les deux tranches de l’universel portent le SHA
complet `8fb7371dacb89cf855fb61cc3d5e0fbbef4e7fc5`, `vcs.modified=true`,
`CGO_ENABLED=0`, `-trimpath=true` et le niveau CPU attendu. Les signatures
Developer ID Application G2 et Developer ID Installer G2 correspondent
aux empreintes demandées, avec la chaîne intermédiaire Developer ID G2,
Apple Root CA et des horodatages de confiance. Les Mach-O utilisent le
Hardened Runtime sans droits supplémentaires. Le Team ID correspond
sur les trois binaires et le PKG.

| Soumission | UUID | Résultat Apple |
| --- | --- | --- |
| ZIP `arm64/clisati` et `amd64/clisati` | `39327cfd-60ca-43b3-b647-c988d1bb3439` | `Accepted`, aucun avertissement |
| PKG final | `151f47c5-a82e-42f5-8c12-a097aad16f05` | `Accepted`, aucun avertissement |

Le premier PKG a aussi été accepté (`81ecd783-7e7e-42e9-a9e4-a7a37dafaa00`).
Il a été écarté après détection de répertoires intermédiaires en `0700`
dans son bordereau. Le PKG corrigé contient les répertoires en `0755`.
Le ZIP et les deux Mach-O ont conservé leurs octets et leur soumission.
Les journaux et reçus sont conservés avec les artefacts locaux.

Les CDHash ARM64 `35e5e65c5c5fa9fa038ec2e7432041d43a081d07` et x86_64
`7f2d10f1877b23ab17701c31270e8240488e032b` correspondent aux tickets Apple
du ZIP et des deux tranches dans le PKG. Le contrôle en ligne
`codesign --verify --strict --all-architectures --check-notarization` a
réussi sur les Mach-O extraits et l’universel. En mode `execute`, `spctl`
a renvoyé le code 3 pour chaque Mach-O autonome avec le diagnostic indiquant
qu’il s’agit de code valide hors d’un bundle d’application. Le PKG final
passe `pkgutil --check-signature`, `stapler validate` et `spctl --type install`
sans cache avec la source `Notarized Developer ID`. Gatekeeper était activé.
Ces vérifications ne constituent pas une installation sur système propre.

| Artefact final | Octets | SHA-256 |
| --- | ---: | --- |
| macOS ARM64 `.tar.gz` | 2 319 496 | `cd43e7c52002d7d5ea16d47b58fcfab9efd5c0ae4f00e909c3eb67dafeb34496` |
| macOS AMD64 `.tar.gz` | 2 584 410 | `066fc8fd0586b46920582191ef76f64e6fc4e9baf0c26e778ae96996507d899a` |
| PKG universel avec ticket | 4 896 356 | `00e96708b5159ed11ee6042a64dc1b2d0bbca18ba84b3d055a4a85559f9eccb3` |

Le binaire universel signé et celui extrait du PKG sont identiques
(13 964 176 octets, SHA-256
`9453a18c88f72b1c4e619eccb1a216614fd3b68568e6cce2c81c8473d2fd90c7`).
Les deux archives ont été extraites. L’inventaire, les modes et
l’identité des fichiers avec le ZIP soumis ont été confirmés. La recette
textuelle `smoke` existante a réussi avec l’ARM64 extrait, réseau bloqué,
`PATH` vide et données XDG synthétiques. Le binaire universel extrait du
PKG affiche la même version sur ARM64.
[Matrice et limites](COMPATIBILITY.md#snapshot-signe-p523a).

<a id="cloture-p523a"></a>

### Clôture de P5.2.3a sur dev

Le 12 décembre 2026, le mainteneur confirme la publication de
`6b64060de2bfbf1d7939874272f45f8f72517c8e` après neuf checks sur la
branche temporaire et dix jobs réussis sur `dev`.
[CI 48972852264](https://github.com/benabot/clisati/actions/runs/48972852264) ·
[Snapshot 48972852257](https://github.com/benabot/clisati/actions/runs/48972852257) ·
[Attestation 80254829](https://github.com/benabot/clisati/attestations/80254829).
Cette attestation couvre les quatre archives ordinaires de ce run. Les
[signatures locales](#preuves-p523a) portent sur un autre build.

<a id="p523b-apple"></a>

## P5.2.3b — Qualification Apple depuis dev

Au 12 décembre 2026, le premier lot du [workflow Apple](../.github/workflows/apple-distribution.yml)
et les corrections SEC-01 à SEC-07 sont intégrés dans `dev` à
`3f5e0ad26fe34474d8b65e25142de8f497de8313`, après la revue indépendante
**ACCEPTABLE SOUS CONDITIONS** et l’acceptation du mainteneur.

<a id="p523b-premiere-prevalidation"></a>

### Première prévalidation sur dev

- Branche temporaire, neuf checks réussis.
  [CI](https://github.com/benabot/clisati/actions/runs/48985345529) ·
  [Snapshot](https://github.com/benabot/clisati/actions/runs/48985345535).
- Après fast-forward de `dev`, dix jobs ordinaires réussis.
  [CI](https://github.com/benabot/clisati/actions/runs/48987238547) ·
  [Snapshot avec attestation](https://github.com/benabot/clisati/actions/runs/48987238515).
- Premier run Apple, `build` réussi. Le job `prevalidate` a démarré après
  approbation manuelle de `apple-signing`. Le mainteneur a créé
  `APPLE_SIGNING_CONFIRMED_SHA` entre la mise en attente et l’approbation.
  L’étape a reçu `APPROVED` et `CONFIRMED` égaux au SHA autorisé.
  [Run Apple](https://github.com/benabot/clisati/actions/runs/48987238630) ·
  [Journal de prevalidate](https://github.com/benabot/clisati/actions/runs/48987238630/job/150673718474).

Le journal confirme le checkout exact et le digest de transfert de l’artefact
`16622242529`. Il relève `xcode-27-arm64`, l’image `20261123.0387.2`, macOS
27.0.1 (26A434) et Xcode 27.2 (27B52). Le job a échoué avant le garde Python,
avec `go: command not found` et le code 127. Aucun secret Apple n’était présent.
Les jobs `sign`, `qualify` et `attest` ont été ignorés.

La correction locale installe Go 1.27.5 avec `actions/setup-go` v7.1.0,
épinglée par SHA complet et avec le cache désactivé, dans `prevalidate`,
`sign` et les deux entrées macOS de `qualify`. Chaque job vérifie
`go env GOVERSION` avant la lecture des métadonnées par `go version -m -json`.
[Résultats locaux](COMPATIBILITY.md#apple-ci-tests).

<a id="p523b-prevalidation-acceptee"></a>

### Prévalidation distante acceptée le 12 décembre 2026

La correction Go est intégrée par fast-forward dans `dev` à
`2e191be0110203040e775f04aa6c374c538f74fb`. Le mainteneur accepte la prévalidation
sans secrets sur ce SHA et clôture SEC-03 dans le périmètre ci-dessous.

- Les neuf checks de la branche temporaire ont réussi.
  [CI](https://github.com/benabot/clisati/actions/runs/48989510256) ·
  [Snapshot](https://github.com/benabot/clisati/actions/runs/48989510181).
- Les dix jobs ordinaires sur `dev` ont réussi.
  [CI](https://github.com/benabot/clisati/actions/runs/48990024360) ·
  [Snapshot avec attestation](https://github.com/benabot/clisati/actions/runs/48990024355).
- La première tentative Apple a réussi dans `build` et `prevalidate`.
  Le job approuvé a confirmé Go 1.27.5, Xcode 27.2 (27B52), la présence de
  `notarytool` et `stapler`, la confirmation tardive du SHA et l’intégrité
  des archives. Le résumé **PREVALIDATION SANS SECRETS** a été produit.
  `sign`, `qualify` et `attest` ont été ignorés.
  [Tentative 1](https://github.com/benabot/clisati/actions/runs/48990024353/attempts/1).
- Après retrait de `APPLE_SIGNING_MODE`, `APPLE_SIGNING_APPROVED_SHA` et
  `APPLE_SIGNING_CONFIRMED_SHA`, la tentative 2 a ignoré tous les jobs.
  Le résultat couvre conjointement les gardes à l’état de repos et le
  numéro de tentative. L’effet du numéro seul reste couvert localement.
  [Tentative 2](https://github.com/benabot/clisati/actions/runs/48990024353/attempts/2).

Les refus pour confirmation absente ou divergente et avance de `dev`
pendant l’attente restent des résultats de tests locaux. Le mainteneur
accepte SEC-03 avec ces réserves. Aucun secret Apple n’était présent pendant
la prévalidation. La campagne suivante a apporté les preuves ci-dessous.

<a id="cloture-p523b"></a>

### Qualification Apple distante acceptée le 12 décembre 2026

Le mainteneur accepte définitivement la qualification technique de P5.2.3b
sur `1552d65f9cd85cdccf62277415f5f93e013fa970`. La clôture documentaire
est intégrée et publiée sur `dev` à `37f5df935d9933782947f6777b1302a21f6a1306`.
Les dix jobs ordinaires ont réussi. Les cinq jobs Apple ont été ignorés
au repos après retrait des autorisations. Le mainteneur a supprimé
`build/p523-apple-ci` localement et à distance.
[CI de clôture](https://github.com/benabot/clisati/actions/runs/49016844362) ·
[Snapshot de clôture](https://github.com/benabot/clisati/actions/runs/49016844338) ·
[Apple au repos](https://github.com/benabot/clisati/actions/runs/49016844346).

- Les neuf checks de la branche temporaire ont réussi.
  [CI](https://github.com/benabot/clisati/actions/runs/48999241324) ·
  [Snapshot](https://github.com/benabot/clisati/actions/runs/48999241325).
- Les dix jobs ordinaires sur `dev` ont réussi, attestation Snapshot comprise.
  La première tentative Snapshot a échoué faute de capacité sur un runner
  macOS ARM64, avec une erreur interne signalée par GitHub. La seconde a
  réussi sur le même SHA, en relançant les jobs non réussis et leurs
  dépendances. [CI](https://github.com/benabot/clisati/actions/runs/49003911665) ·
  [Snapshot ordinaire](https://github.com/benabot/clisati/actions/runs/49003911626).
- Le workflow Apple a réussi dès la première tentative en 31 min 05 s,
  attente d’approbation comprise. Les cinq jobs exécutés sont `build`,
  `sign`, les deux `qualify` et `attest`. `prevalidate` a été ignoré
  comme prévu en mode `sign`. [Workflow Apple](https://github.com/benabot/clisati/actions/runs/49003911630).

#### Signature, notarisation et qualification native

Les identités Developer ID Application G2 et Developer ID Installer G2
ont signé les binaires et le paquet sur le runner éphémère. Le job a
vérifié les quatre tickets, staplé et validé le PKG. Le nettoyage du
trousseau éphémère a été exécuté.
[Job de signature](https://github.com/benabot/clisati/actions/runs/49003911630/job/150727256011).

| Soumission | UUID Apple | Statut | SHA-256 du fichier soumis |
| --- | --- | --- | --- |
| ZIP des exécutables | `6c784f2c-b1a2-4842-a5be-bb466f6fa8ce` | Accepted, zéro problème | `d83e1cd8f6b45968d4fcde0093b5ced5ff8be7768b449e004da9c141533c58ac` |
| PKG universel avant stapling | `8359ce0d-9325-4b29-8162-cbbe02da2add` | Accepted, zéro problème | `3a0ace6c60eb915d627439abc9f7ed2ca84fd7a26df8c2bd6bd1fb3b0a1400a6` |

Les deux soumissions contiennent les CDHash ARM64
`47e275d1b9cb50df76bf7b5d9f94c535f28ed012` et AMD64
`c415fed606638a4003dbdf9bfb83c44e9c20a896` dans `tickets.json`.
Les qualifications natives signées ont réussi sur
[ARM64](https://github.com/benabot/clisati/actions/runs/49003911630/job/150736246431)
et [AMD64](https://github.com/benabot/clisati/actions/runs/49003911630/job/150736246414).
La réserve Intel de P5.2.3a est levée pour ce snapshot précis.

#### Provenance et intégrité des fichiers finaux

Le Snapshot ordinaire atteste quatre archives. Le workflow Apple produit
une attestation distincte pour les deux archives macOS signées et le PKG
universel signé, notarisé et staplé. Cette attestation de provenance est
signée via Sigstore et enregistrée dans Rekor.
[Job d’attestation](https://github.com/benabot/clisati/actions/runs/49003911630/job/150737050449) ·
[Attestation Apple 80323333](https://github.com/benabot/clisati/attestations/80323333).

Artefact d’entrée `16629416925`, artefact final `16630935939`.
SHA-256 du **conteneur de transfert final**
`504488e08b1732b68bccc559e49eb04d235ff1a8e5c647d1aa97deb2c614f42f`.
Les empreintes individuelles ci-dessous portent sur les fichiers distribuables.

| Fichier téléchargé | Taille en octets | SHA-256 individuel |
| --- | ---: | --- |
| `clisati_0.0.0-snapshot.1552d65f9cd85cdccf62277415f5f93e013fa970_darwin_arm64.tar.gz` | 2 319 480 | `1679c0f85bbb29539168e44e39be41276b3fad782041d60c2c774cee780ad7b4` |
| `clisati_0.0.0-snapshot.1552d65f9cd85cdccf62277415f5f93e013fa970_darwin_amd64.tar.gz` | 2 584 387 | `21617fdb1b838a0481d9253bfb53dbf3ec341af15b319fffde8297539719ce1b` |
| `clisati_0.0.0-snapshot.1552d65f9cd85cdccf62277415f5f93e013fa970_darwin_universal.pkg` | 4 895 349 | `99ac14e85f43d30aedd4e0b17aa9d1c4b3212ee99b92b9963f4a1c383bc1ccd4` |

Les trois SHA-256 recalculés dans le sous-répertoire de téléchargement
correspondent à `checksums.txt`. Les UUID, statuts et CDHash de
`tickets.json` concordent avec les preuves de la campagne. Les exécutables
lus directement dans les deux archives correspondent aussi aux SHA-256
des binaires du ZIP consignés dans `tickets.json`. Ce contrôle local porte
sur l’intégrité des fichiers téléchargés. La preuve de provenance est
celle produite par le job GitHub lié ci-dessus.

#### Fermeture de la campagne et prochaines qualifications

Le mainteneur confirme la suppression des cinq secrets Apple et des trois
variables temporaires d’autorisation et de mode. Ses vérifications ont
trouvé zéro secret d’environnement, zéro secret de dépôt et zéro variable
d’environnement. Les cinq variables publiques permanentes du dépôt et les
protections de `apple-signing` restent en place. Les éléments supprimés
sont les cinq secrets listés dans la procédure et les variables
`APPLE_SIGNING_APPROVED_SHA`, `APPLE_SIGNING_MODE` et
`APPLE_SIGNING_CONFIRMED_SHA`.

Le mainteneur a accepté la portée de la clé API d’équipe Developer sur
l’ensemble de ses applications Apple. Il conserve les deux PKCS#12 et la
clé dédiée hors dépôt, sous permissions restrictives et FileVault.
La suppression du secret GitHub est distincte de la révocation de la clé
API Apple.

Les questions d’installation, de quarantaine, de versions système minimales
et de qualification de `v1.0.0-rc.1` se poursuivent en [P5.3](#p53a-installation).

### Architecture du workflow

```text
push protégé dev au SHA S ─┬─ CI et Snapshot ordinaires → 4 archives attestées
                           └─ si SHA autorisé → build propre, sans clé
                                  ↓ deux archives Darwin, ID et empreinte
                              apple-signing, approbation et confirmation de S
                                  ├─ prevalidate → PREVALIDATION SANS SECRETS → fin
                                  └─ sign → signature → destruction du trousseau
                                  ↓ notarisation → retrait de la clé → stapling PKG
                              trois fichiers + checksums.txt + tickets.json
                                  ↓ même ID et empreinte vérifiée
                              ARM64 et Intel natifs, sans clé Apple
                                  ↓ deux succès exigés
                              attestation des trois fichiers, sans checkout
```

| Job | Runner hébergé | Permissions du jeton GitHub | Accès Apple |
| --- | --- | --- | --- |
| `build` | `ubuntu-24.04` | `contents: read` | Aucun |
| `prevalidate` | `xcode-27` ARM64 | `contents: read` | Même environnement, aucun secret référencé, arrêt après contrôle |
| `sign` | `xcode-27` ARM64 | `contents: read` | Environnement protégé, deux étapes séparées |
| `qualify` × 2 | `macos-15`, `macos-15-intel` | `contents: read` | Vérification publique, sans secret |
| `attest` | `ubuntu-24.04` | `contents: read`, `id-token: write`, `attestations: write` | Aucun |

Le workflow retire les permissions par défaut. Chaque checkout prend `github.sha`
sans conserver les identifiants. Le build [GoReleaser OSS](https://www.goreleaser.com/getting-started/quick-start/)
reconstruit les quatre cibles dans ce run pour éviter une résolution inter-workflows,
ses autorisations et la sélection d’un run externe. Il réutilise la configuration,
les versions épinglées et `snapshot.py`. Seules les deux archives Darwin passent
au job protégé pour deux jours. Le code de qualification n’exécute aucun des
binaires candidats sur le runner détenant les clés. Linux reste indépendant.

**SEC-02.** Le build Apple télécharge exclusivement
[`goreleaser_Linux_x86_64.tar.gz`](https://github.com/goreleaser/goreleaser/releases/download/v2.20.6/goreleaser_Linux_x86_64.tar.gz)
de la [release OSS v2.20.6](https://github.com/goreleaser/goreleaser/releases/tag/v2.20.6).
Avant extraction, [install_goreleaser](../.github/scripts/apple_ci.py) impose le
SHA-256 `73322553fcadde34cb79b8f889d97f08065d9eb33d54aa99a14500fd3c3def02`.
Il écrit uniquement le membre régulier `goreleaser`, contrôle GitVersion puis
emploie le chemin absolu vérifié. Toute indisponibilité ou divergence bloque le build.
Aucun manifeste distant n’est nécessaire à l’exécution.

Pour renouveler cette empreinte sous revue, vérifier la provenance du
[manifeste](https://github.com/goreleaser/goreleaser/releases/download/v2.20.6/checksums.txt)
avec son [bundle Sigstore](https://github.com/goreleaser/goreleaser/releases/download/v2.20.6/checksums.txt.sigstore.json),
l’identité exacte du workflow de publication et l’émetteur GitHub. Puis comparer
le digest de l’archive réelle à la ligne unique du manifeste signé et à la
métadonnée de release. Vérification du 12 décembre avec Sigstore 4.6.0 et
racines de confiance locales, hors dépendances de la CI.

```bash
sigstore verify identity --offline --bundle checksums.txt.sigstore.json \
  --cert-identity https://github.com/goreleaser/goreleaser/.github/workflows/release.yml@refs/tags/v2.20.6 \
  --cert-oidc-issuer https://token.actions.githubusercontent.com checksums.txt
```

Le manifeste seul provient du même hébergement. Sa signature authentifie le
producteur du manifeste, sans démontrer la reproductibilité du binaire.
Le Snapshot ordinaire reste inchangé. Son [action v7.3.0](https://github.com/goreleaser/goreleaser-action/blob/a4f02ab5355a589de60d917a659ce617ed19b3de/src/goreleaser.ts#L80-L96)
peut [continuer sans contrôle](https://github.com/goreleaser/goreleaser-action/blob/a4f02ab5355a589de60d917a659ce617ed19b3de/src/goreleaser.ts#L25-L53)
si le manifeste manque. Un durcissement analogue pourra être évalué séparément.

Chaque transfert utilise l’ID retourné par le producteur du même run, le
contrôle de digest de `download-artifact` en mode `error`, les noms exacts et
une empreinte SHA-256 calculée sur la table triée des noms et sommes reçue
par un canal distinct (sortie de job). Avant signature, contrôle de l’arbre,
du SHA embarqué, de `vcs.modified=false`, du Mach-O, du Go de production,
des options CPU, de CGO, de trimpath, des modules, modes et documents.
Le contrôle du SHA distant relit `refs/heads/dev` uniquement pour refuser une
branche qui a avancé. Il ne choisit jamais la source à construire.

**SEC-03 et SEC-04.** Pour un [push de branche](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#push),
le commit poussé fournit la version du [workflow](https://docs.github.com/en/actions/concepts/workflows-and-actions/workflows).
Le garde impose les [variables GitHub](https://docs.github.com/en/actions/reference/workflows-and-actions/variables)
`GITHUB_WORKFLOW_REF=benabot/clisati/.github/workflows/apple-distribution.yml@refs/heads/dev`
et `GITHUB_WORKFLOW_SHA=GITHUB_SHA`, le SHA complet de l’événement, du checkout,
de l’autorisation et de la tête distante. Un push forcé ou une suppression est refusé.
Le mode exact validé par le build est transmis aux jobs protégés. Seul le job
du même nom peut s’exécuter. Mode inconnu, absent avec SHA autorisé ou incohérent
empêche toute signature. Aucun SHA autorisé laisse le workflow inactif.

Le garde relit la tête distante après approbation, une deuxième fois après
inspection des archives et du certificat G2 juste avant l’étape PKCS#12,
puis avant l’étape de soumission des deux fichiers. Ces lectures ne verrouillent
pas la branche. Les variables déjà résolues peuvent rester inchangées.
L’approbation donne accès à l’environnement au niveau du job, avant le garde.
La prévalidation ne référence aucun secret et ne comporte aucune étape privée.

Le runner de signature exige Xcode 27.2 (27B52) via `DEVELOPER_DIR`,
avant les secrets. L’[inventaire xcode-27](https://github.com/actions/runner-images/blob/main/images/macos/xcode-27-arm64-Readme.md)
le liste aux côtés du défaut 27.1 au relevé du 12 décembre. Les
[labels hébergés](https://docs.github.com/en/actions/reference/runners/github-hosted-runners)
restent mobiles. [Actionlint](../.github/actionlint.yaml) 1.7.12 ignore encore
ce label dans sa liste interne. Sa déclaration sert uniquement au lint.
`RUNNER_ENVIRONMENT=github-hosted` et ARM64 sont exigés avant les clés.
Les deux images de qualification reprennent les cibles natives P5.2.2,
sans exigence de Xcode 27 sur Intel. Consigner les versions réellement
attribuées à chaque job. Refuser toute substitution silencieuse.

L’inventaire de l’image `20261123.0387.2` donne Python 3, Bash, Git et Curl.
`xcrun --find notarytool` et `xcrun --find stapler` restent des contrôles
de présence avant toute étape privée. Les outils système de signature et de
paquetage, dont `codesign`, `lipo`, `pkgbuild`, `productbuild`,
`productsign`, `pkgutil`, `xar`, `xmllint` et `lsbom`, ont été
localisés sur le Mac de test. Leur exécution sur le runner relève de la
recette distante.

### Frontières de confiance et secrets

La confiance suppose le dépôt officiel, les protections de `dev`, les droits
d’administration, le code revu au SHA exact, les actions épinglées, GitHub
Actions et les services Apple. Un environnement autorise un **job** sur une
ref, il n’isole pas les étapes de ce job entre elles. Une action compromise
pourrait persister sur le runner. Inspecter le workflow, les scripts importés,
les dépendances et la configuration à chaque autorisation, y compris tout
autre workflow susceptible de demander cet environnement. Ne jamais approuver
une demande sur le seul nom du job, du fichier ou de l’artefact.

Les cinq secrets vont exclusivement dans `apple-signing`. Aucun homonyme
dans le dépôt ou l’organisation. Les deux mots de passe sont indépendants.
Base64 est un encodage réversible. [GitHub limite chaque secret à 48 Ko](https://docs.github.com/en/actions/reference/security/secrets),
valeur encodée comprise. Viser moins de 48 000 octets encodés par valeur.
Ne pas tronquer ni fractionner une identité trop grande. Revoir l’export.

| Secret d’environnement | Valeur |
| --- | --- |
| `APPLE_APPLICATION_P12_BASE64` | PKCS#12 de la seule identité Application G2, encodé |
| `APPLE_APPLICATION_P12_PASSWORD` | Mot de passe de cet export |
| `APPLE_INSTALLER_P12_BASE64` | PKCS#12 de la seule identité Installer G2, encodé |
| `APPLE_INSTALLER_P12_PASSWORD` | Mot de passe de cet export |
| `APPLE_NOTARY_API_KEY_BASE64` | Fichier privé p8 de la nouvelle clé d’équipe, encodé |

| Variable non secrète | Portée et contenu |
| --- | --- |
| `APPLE_TEAM_ID` | Dépôt, `3Q33594A3N` |
| `APPLE_APPLICATION_CERT_SHA1` | Dépôt, `EF4D1D611D8DE615E15D5481B81DF2BBC3876CD0` |
| `APPLE_INSTALLER_CERT_SHA1` | Dépôt, `7B70035548273A5DB51A7DD6EC30209ABA7B67B1` |
| `APPLE_NOTARY_KEY_ID`, `APPLE_NOTARY_ISSUER_ID` | Dépôt, identifiants de clé et d’émetteur, sans contenu privé |
| `APPLE_SIGNING_MODE` | Dépôt, `prevalidate` ou `sign` uniquement, absent au repos |
| `APPLE_SIGNING_APPROVED_SHA` | Dépôt, SHA Git complet minuscule, absent au repos |
| `APPLE_SIGNING_CONFIRMED_SHA` | Environnement uniquement, même SHA, absent au repos et jamais défini à une autre portée |

Les empreintes SHA-1 sélectionnent les identités publiques. SHA-256 contrôle
les fichiers. L’[intermédiaire G2](https://www.apple.com/certificateauthority/DeveloperIDG2CA.cer)
est vérifié par SHA-256 avant import, sans changer la confiance. Le trousseau
éphémère sous `RUNNER_TEMP/apple` (0700, umask 077) reçoit les deux clés
non extractibles, avec accès `-T` à leur outil respectif, partitions Apple
et verrouillage après 900 secondes d’inactivité. Les identités valides,
le rôle et l’équipe doivent correspondre. La sélection du trousseau est explicite.
Les partitions Apple dépassent la seule liste de deux exécutables. Ne jamais
utiliser `security import -A`. Les commandes non interactives de `security`
prennent les mots de passe en arguments, observables par un processus privilégié
ou de même utilisateur. Les sorties sont capturées sans diagnostic brut.
Aucun autre code ne doit s’exécuter en parallèle sur ce runner.
[Installation de certificats sur macOS Actions](https://docs.github.com/en/actions/how-tos/deploy/deploy-to-third-party-platforms/sign-xcode-applications).

Les exports sont supprimés après import. Le trousseau et la liste de recherche
sont nettoyés ou restaurés avant l’étape p8. La clé p8 est passée par chemin
à `notarytool` puis retirée. `finally`, `trap EXIT` et `always()` couvrent
les sorties normales, erreurs et annulations lorsque le runner répond.
Une destruction brutale peut empêcher le nettoyage. La VM hébergée jetable
limite la persistance, sans garantie d’effacement physique. Aucun cache de
signature, trace shell, dump d’environnement, secret en sortie ou dans le
workspace. Les logs Apple bruts et reçus privés restent sur la VM.
SEC-01 rend indépendantes les trois suppressions de fichiers, la suppression
du trousseau et la restauration de la recherche. Un échec conserve la sauvegarde
si la restauration reste à faire, rend le job en échec et bloque l’étape p8.

**SEC-05.** Le [contrôle du contenu](../scripts/apple-payload.py) exige
`Distribution` et le seul composant `component.pkg`, ses métadonnées, son BOM
et son payload sans scripts. Les huit chemins exacts sont contrôlés par type,
mode et propriétaire 0:0 dans le BOM, puis par type, mode, taille des fichiers
et arborescence extraite sans liens. L’expansion non privilégiée peut appartenir
au compte de test. Le BOM établit les propriétaires d’installation.
Sur macOS 27.2.1, un produit synthétique sans signature a montré sept lignes
AppleDouble en plus des huit entrées. Seuls les sept noms frères exacts
`._<nom>` possibles sont admis une fois dans le BOM, avec même mode et
propriétaires, taille et checksum nuls, et absence dans le payload développé.
Aucune exception générale pour un préfixe `._`.

<a id="p523b-mainteneur"></a>

### Recette réservée au mainteneur après acceptation des corrections

1. **Revue préalable.** Après acceptation du lot et validation de sécurité,
   créer le commit atomique sur `build/p523-apple-ci` et pousser cette branche.
   Relever `S=$(git rev-parse HEAD)`. Vérifier les [neuf checks](DECISIONS.md#protections-p522)
   sur ce SHA. Toute modification exige un nouveau tour. Ne pas encore pousser `dev`.
2. **Protéger l’environnement avant d’y déposer des secrets.** Dans le dépôt
   public, Settings → Environments → New environment → `apple-signing`.
   Choisir Selected branches and tags et créer une seule règle de type
   **Branch** nommée exactement `dev`. Aucun tag, motif générique ou ref de PR.
   Ajouter le mainteneur dans Required reviewers. Désactiver Allow administrators
   to bypass configured protection rules. Avec ce seul approbateur qui pousse
   lui-même, laisser Prevent self-review décoché. L’approbation est une deuxième
   action consciente du même mainteneur. Une revue indépendante exigerait un
   autre approbateur. Vérifier la configuration enregistrée avant de continuer.
   [Gestion des environnements](https://docs.github.com/en/actions/how-tos/deploy/configure-and-manage-deployments/manage-environments) ·
   [Portée des règles](https://docs.github.com/en/actions/reference/workflows-and-actions/deployments-and-environments).
#### Prévalidation sans secrets, étape acceptée

Pour la première campagne, cette étape est acquise sur le
[SHA de prévalidation accepté](#p523b-prevalidation-acceptee).
Les scénarios ci-dessous documentent les contrôles et les réserves.

**Au repos** conserver l’environnement protégé et les variables publiques
de configuration. Aucun déploiement en attente, aucun des cinq secrets,
aucun mode ni SHA d’autorisation. Contrôler aussi les portées organisation
et dépôt pour exclure les homonymes. Jusqu’à la fin des essais sans clés,
les cinq secrets doivent être totalement absents.

Pour chaque essai autorisé, appliquer l’étape 1 au nouveau commit utile
sur sa branche temporaire, avec les neuf checks sur son SHA exact.
Renseigner les deux empreintes et le Team ID publics. Les deux identifiants
API peuvent rester ensemble absents en prévalidation, sans créer de clé.
Dans Settings → Secrets and variables → Actions → Variables, définir
`APPLE_SIGNING_MODE=prevalidate`, puis `APPLE_SIGNING_APPROVED_SHA=S` (valeur
réelle des 40 caractères) **avant** le fast-forward et le push de `dev`.
Laisser la confirmation absente jusqu’à l’attente d’approbation.

**Avant toute approbation**, vérifier le dépôt, le chemin du workflow ci-dessus,
le job exact (`prevalidate` ici, `sign` seulement pour la campagne privée),
l’événement push, l’acteur attendu, l’ID du run, la tentative 1, le code au
SHA S, ses dépendances, l’ID des entrées, la tête de `dev` et les dix succès
ordinaires sur `dev`. Examiner toutes les demandes de déploiement en attente.
Un autre workflow sur `dev` pourrait demander le même environnement.
Refuser tout écart, sauf celui volontairement testé sans secrets.
Le code déjà intégré et approuvé pourrait supprimer les gardes.

| Scénario | Action du mainteneur et résultat attendu |
| --- | --- |
| 1. Push ordinaire | Sans autorisation correspondante, aucun build Apple ni déploiement. |
| 2. Confirmation absente | Approuver le job de prévalidation sans confirmation. Le garde échoue. |
| 3. Confirmation divergente | Définir dans l’environnement un autre SHA complet avant approbation. Même refus. |
| 4. Confirmation tardive correcte | Pendant l’attente, définir `APPLE_SIGNING_CONFIRMED_SHA` à S dans les variables de `apple-signing` puis approuver. Exiger le succès de `build` et `prevalidate`, le résumé **PREVALIDATION SANS SECRETS**, aucun job privé, aucune qualification native ou attestation Apple. |
| 5. Avance légitime de dev | Si une autre intégration est déjà prévue, laisser une prévalidation de S en attente, pousser T dûment qualifié sans autoriser T, puis confirmer S et approuver uniquement ce test sans secrets. Attendre le refus de S sur la tête distante. Sinon conserver cette réserve. |
| 6. Rerun | Relancer le workflow Apple d’un ancien essai sans clés. La tentative supérieure à 1 doit empêcher build et jobs protégés. |

Après chaque essai, relever le SHA, l’ID, la tentative, les jobs ignorés,
les versions du runner et la cause exacte de tout échec. Appliquer la fermeture
de l’étape 10 même en échec. Une confirmation qui ne se résout pas comme prévu
interdit le passage aux clés. Ne pas déplacer la confirmation au niveau dépôt.

La prévalidation positive a constitué la première campagne nominale.
La [campagne privée suivante](#cloture-p523b) est terminée. Les scénarios
négatifs couverts localement restent consignés comme réserves.

#### Campagne privée sur un nouveau SHA revu

Garder la signature des snapshots inactive jusqu’à correction de
[FD-05](FINAL_DIFFERENTIAL_AUDIT.md#fd-05--p2--une-nouvelle-signature-de-snapshot-produirait-encore-un-pkg-sans-garde). Cette restriction concerne la
campagne de snapshot. Le workflow de tag utilise le garde PKG.

Répéter l’étape 1 et contrôler les protections de l’étape 2. Exiger l’accord
explicite du mainteneur sur la portée Developer pour toutes les applications
avant export ou création. Aucune clé API de production réutilisée.

3. **Exporter ultérieurement les deux identités.** Dans Trousseaux d’accès →
   Mes certificats, comparer l’émetteur G2, le Team ID, chaque empreinte et
   l’expiration annoncée au 11 janvier 2028. Déplier l’identité pour vérifier
   sa clé associée. Sélectionner une seule identité à la fois, Fichier →
   Exporter les éléments, format PKCS#12. Utiliser un répertoire privé 0700
   hors dépôt et hors synchronisation sur un volume chiffré, fichiers 0600,
   mots de passe aléatoires forts et distincts conservés dans un gestionnaire.
   Laisser le G1 et les réglages de confiance intacts.
   [Export Apple](https://support.apple.com/guide/keychain-access/import-and-export-keychain-items-kyca35961/mac).
4. **Authentification dédiée.** Si nécessaire, l’Account Holder demande
   l’accès API. Dans App Store Connect → Users and Access → Integrations →
   App Store Connect API → Team Keys, l’Account Holder ou un Admin crée une
   clé nommée pour cette CI avec le rôle **Developer**. La ligne « Notarize
   software » des [permissions Apple](https://developer.apple.com/support/roles/)
   inclut Developer. C’est le rôle retenu à vérifier sur ce compte, sans
   élévation automatique. Relever Key ID et Issuer ID, télécharger le p8
   une seule fois et le protéger comme les exports. Les [clés individuelles](https://developer.apple.com/documentation/appstoreconnectapi/creating-api-keys-for-app-store-connect-api)
   sont exclues par la documentation Apple malgré la mention dans l’aide
   de Xcode 27.2. Une [clé d’équipe](https://developer.apple.com/help/app-store-connect/get-started/app-store-connect-api)
   donne les droits du rôle sur **toutes les apps du compte**, dont des
   capacités de dépôt de builds. Elle n’est pas limitée à la notarisation.
   Si cette portée est inacceptable, suspendre la qualification. Un
   [mot de passe d’application](https://support.apple.com/en-us/102654)
   dédié est révocable séparément, reste lié à un compte personnel avec 2FA
   et dépend de son cycle de mot de passe. Il ne garantit pas non plus une
   portée par application. Il nécessiterait une adaptation et une nouvelle
   revue. Garder `clisati-notary` local et les clés de production séparés.
5. **Charger sans afficher.** Depuis un terminal privé sans trace ni mode
   debug, vérifier le dépôt cible et le compte GitHub. Avec les chemins locaux
   dans `application`, `installer` et `notary`, exécuter ce bloc uniquement
   pendant la campagne privée. Les deux questions interactives de `gh` reçoivent les
   mots de passe sans les inscrire dans la ligne de commande. Ne jamais coller
   de secret dans une conversation. Conserver ou supprimer les copies de
   transfert conformément à la politique de sauvegarde chiffrée.
   [Saisie des secrets avec gh](https://cli.github.com/manual/gh_secret_set).

```bash
(
  set +x
  set -euo pipefail
  umask 077
  repo=benabot/clisati
  for file in "$application" "$installer" "$notary"; do
    test -s "$file"
    test "$(base64 < "$file" | tr -d '\r\n' | wc -c)" -lt 48000
  done
  base64 < "$application" | tr -d '\r\n' | gh secret set APPLE_APPLICATION_P12_BASE64 -R "$repo" --env apple-signing
  gh secret set APPLE_APPLICATION_P12_PASSWORD -R "$repo" --env apple-signing
  base64 < "$installer" | tr -d '\r\n' | gh secret set APPLE_INSTALLER_P12_BASE64 -R "$repo" --env apple-signing
  gh secret set APPLE_INSTALLER_P12_PASSWORD -R "$repo" --env apple-signing
  base64 < "$notary" | tr -d '\r\n' | gh secret set APPLE_NOTARY_API_KEY_BASE64 -R "$repo" --env apple-signing
)
```

6. **Autoriser une seule intégration.** Settings → Secrets and variables →
   Actions → Variables, renseigner les cinq variables de configuration du
   dépôt et `APPLE_SIGNING_MODE=sign`. Vérifier à nouveau le SHA et les neuf checks. Définir alors
   `APPLE_SIGNING_APPROVED_SHA` au SHA `S` **avant** le push de `dev`.
   Laisser la confirmation d’environnement absente. Intégrer par
   fast-forward le commit qualifié, vérifier `git rev-parse HEAD` sur `dev`
   et pousser cette même tête. Le workflow s’active sur ce push uniquement.
   Une autorisation absente ou divergente laisse les jobs Apple ignorés.
   Un nouveau [workflow_dispatch](https://docs.github.com/en/actions/how-tos/manage-workflow-runs/manually-run-a-workflow)
   exigerait la présence du workflow dans `main`, branche par défaut.
7. **Approuver ce run.** Appliquer toute la vérification préalable ci-dessus
   pour `sign`. Sur `dev`, attendre les dix succès ordinaires,
   attestation Snapshot comprise. Vérifier le SHA, l’auteur, le run, la
   première tentative, les journaux du build et l’ID des deux entrées.
   Vérifier que `dev` pointe toujours sur `S`. Dans Settings → Environments →
   apple-signing → Environment variables, définir `APPLE_SIGNING_CONFIRMED_SHA`
   à `S` juste avant [Review deployments → Approve and deploy](https://docs.github.com/en/actions/how-tos/deploy/configure-and-manage-deployments/review-deployments).
   Les [variables d’environnement](https://docs.github.com/en/actions/reference/workflows-and-actions/variables)
   sont destinées au runner après démarrage du job. Le contrôle utilise une
   variable distincte au niveau de l’étape. Sa résolution après attente a
   été observée lors de la [première prévalidation](#p523b-premiere-prevalidation).
   Tout échec de résolution bloque la signature.
   Dès la fin du job protégé, appliquer l’étape 10 sans attendre les deux
   qualifications. En cas d’arrêt anticipé depuis l’étape 5, faire de même.
8. **Contrôler le résultat.** Exiger cinq jobs Apple réussis, `prevalidate` ignoré et comparer
   le résumé du run avec le SHA Git, les ID d’entrée et de sortie, les trois
   sommes finales, les deux UUID, les SHA-256 soumis et les quatre tickets.
   Vérifier les deux statuts `Accepted`, zéro problème et le lien d’attestation.
   Les archives CLI contiennent les octets du ZIP soumis. Seul le PKG reçoit
   un ticket joint, donc son empreinte finale peut différer de celle soumise.
   Les deux jobs natifs vérifient le code et la notarisation en ligne, le
   PKG extrait, `stapler validate`, la source Gatekeeper `Notarized Developer ID`
   en mode installation, la CLI et le confinement. Aucun code de retour de
   `spctl --type execute` sur un Mach-O nu ne vaut preuve d’acceptation.
   **SEC-06.** La signature identifie le signataire et protège les octets.
   La notarisation confirme l’acceptation Apple. Le PKG seul est staplé.
   Les deux jobs natifs établissent la qualification fonctionnelle et GitHub
   atteste la provenance. L’artefact `apple-pending-qualification-<SHA>`
   peut être [téléchargé](https://docs.github.com/en/actions/how-tos/manage-workflow-runs/download-workflow-artifacts)
   avant la fin des essais sur ce dépôt public et subsiste trois jours même
   en cas d’échec aval. Seul un run intégralement réussi, avec les deux jobs
   natifs réussis et les trois sujets vérifiés pour ce workflow, qualifie les fichiers.

9. **Vérifier les trois sujets de l’attestation.** Dans un dossier vide,
   renseigner `run` avec l’ID du run Apple et `S` avec le SHA qualifié.
   Comparer l’ID de l’artefact affiché sur ce run au résumé avant le
   [téléchargement](https://cli.github.com/manual/gh_run_download).
   [Vérification contrainte par workflow, ref et commit](https://cli.github.com/manual/gh_attestation_verify).

```bash
(
  set -eu
  gh run download "$run" -R benabot/clisati --name "apple-pending-qualification-$S" --dir final
  cd final
  shasum -a 256 -c checksums.txt
  for suffix in arm64.tar.gz amd64.tar.gz universal.pkg; do
    gh attestation verify "clisati_0.0.0-snapshot.${S}_darwin_$suffix" \
      -R benabot/clisati --source-ref refs/heads/dev --source-digest "$S" \
      --signer-workflow benabot/clisati/.github/workflows/apple-distribution.yml
  done
)
```

10. **Fermer immédiatement l’accès après le job protégé, même en échec ou annulation.**
    Ne pas attendre la qualification aval. Retirer le mode et le SHA autorisé
    du dépôt, la confirmation de l’environnement, rejeter les autres demandes
    et vérifier l’absence de run protégé en attente. Dans Settings → Environments
    → apple-signing → Environment secrets, supprimer systématiquement
    `APPLE_APPLICATION_P12_BASE64`, `APPLE_APPLICATION_P12_PASSWORD`,
    `APPLE_INSTALLER_P12_BASE64`, `APPLE_INSTALLER_P12_PASSWORD` et
    `APPLE_NOTARY_API_KEY_BASE64`. Vérifier le retour à l’état de repos.
    Conserver les protections. Pour des campagnes espacées, envisager aussi
    la révocation de la clé dédiée dans App Store Connect. Supprimer un secret
    GitHub ne révoque ni la clé Apple ni un certificat. Archiver
    les preuves expurgées avant expiration des trois jours. Consigner le résultat
    et les réserves dans le suivi avant toute décision d’acceptation. Les
    fichiers Actions d’un dépôt public sont accessibles aux utilisateurs
    autorisés à les télécharger. Ils restent des snapshots de qualification.

### Arrêt, reprise et rotation

- En cas de doute, retirer les autorisations et le mode, rejeter le déploiement
  en attente, annuler explicitement le run et appliquer l’étape 10. Une variable modifiée après
  mise en file ne révoque pas à elle seule une autorisation déjà résolue.
  Les secrets d’environnement sont lus au démarrage du job. Une approbation
  ne révoque ni une clé déjà importée ni une soumission Apple. La concurrence
  sérialise la signature sans annuler automatiquement le job actif.
- Les attentes sont limitées à 15 minutes par soumission, puis `info`
  vérifie l’état. Le job et ses étapes ont aussi des délais maximaux.
  Un statut incomplet, un rejet, une divergence ou un avertissement bloque
  les sorties. Relever les empreintes des entrées et les UUID disponibles
  dans le journal. Après interruption, consulter localement `history`, `info`
  et `log` via le profil existant si autorisé, comme en [P5.2.3a](#p523a-apple).
  Rapprocher UUID, créneau, SHA-256 et CDHash. Ne pas resoumettre à l’aveugle.
  Les reçus locaux permettent la reprise avec les mêmes octets. La VM CI
  ne conserve pas le ZIP ou le PKG avant stapling. Sans ces octets, prendre
  une nouvelle décision explicite de signature après diagnostic.
- Aucun rerun de build ou de signature ne peut ouvrir une nouvelle session
  de clés. Si seul un job aval a échoué, relancer uniquement les jobs échoués
  tant que l’artefact signé reste disponible et vérifier le même ID. Si la
  signature doit être refaite ou si l’autorisation a manqué le push, passer
  par un nouveau commit revu et qualifié sur branche temporaire, une nouvelle
  autorisation et un nouveau push protégé. Ne pas déplacer `dev` en arrière.
- En cas de fuite, isoler les runs et preuves, retirer les cinq secrets de
  l’environnement et révoquer la clé d’équipe compromise dans App Store Connect.
  Examiner les actions du compte sur toutes les apps. Remplacer la clé et
  ses identifiants avant toute réactivation. Pour une rotation ordinaire,
  remplacer les exports protégés et leurs mots de passe ensemble. Supprimer
  un secret GitHub ne révoque pas le certificat. Changer le mot de passe
  d’un nouvel export ne neutralise pas une clé privée déjà copiée. Si une
  clé de signature a pu sortir, le mainteneur doit traiter l’incident avec
  Apple et décider de la révocation et du remplacement du certificat concerné.
  Aucune révocation automatique des certificats personnels.

### Passage à la candidate

Le workflow Apple Snapshot conserve sa qualification depuis `dev`.
Le [workflow de release](#release-pipeline) utilise les mêmes scripts
de vérification, de signature et de notarisation avec le tag exact.
Le paquet universel contient le garde Installer définitif. Sa mise à
disposition pour la recette précède toute diffusion comme canal public.
[Cycle décidé](DECISIONS.md#cycle-v1).

<a id="p53a-installation"></a>

## P5.3a — Canaux d’installation et recette locale

### Homebrew et provenance

Le canal stable prévu est `brew install --cask benabot/tap/clisati`, dans
le dépôt `benabot/homebrew-tap`. Un tag candidat produit uniquement
un Cask `clisati-rc` pour le futur dépôt de qualification distinct
`benabot/homebrew-clisati-rc`. La recette locale emploie le Cask
`clisati-test` dans le tap local `benabot/clisati-test`.
[Initialisation et publication](#p53b5-tap).
[Choix Formula ou Cask](https://docs.brew.sh/Adding-Software-to-Homebrew) ·
[Organisation d’un tap](https://docs.brew.sh/How-to-Create-and-Maintain-a-Tap).

GoReleaser OSS 2.20.6 sait produire un Cask macOS et Linux et offre
`skip_upload`. Sa génération calcule le SHA-256 des fichiers du build
courant. Les empreintes macOS changent quand Apple signe les binaires
et que le workflow reconstruit les archives. La génération se fait donc
après les deux qualifications avec [homebrew-cask.py](../scripts/homebrew-cask.py).
Les anciennes formules binaires GoReleaser sont dépréciées.
[Casks GoReleaser](https://goreleaser.com/customization/publish/homebrew_casks/) ·
[Formules GoReleaser](https://goreleaser.com/customization/publish/homebrew_formulas/).

Transférer les sorties qualifiées dans deux répertoires distincts, avec
leurs `checksums.txt`. Choisir un checkout contenant les documents
embarqués à l’identique. Pour macOS, prendre la sortie Apple **finale**.
Pour Linux, prendre les deux archives du workflow ordinaire. Le script
recalcule chaque SHA-256 individuel, impose le SHA source et le
workflow signataire dans `gh attestation verify` et compare le nom exact
du sujet attesté. Il inspecte l’exécutable et les notices avec les
vérificateurs existants. La présence des noms macOS pré-signature dans
le manifeste ordinaire est prévue. Ils ne servent jamais au rendu. Le
digest du conteneur de transfert GitHub Actions sert au transfert du
conteneur et diffère des quatre empreintes inscrites dans le Cask.
[Vérification d’attestation](https://cli.github.com/manual/gh_attestation_verify).

Le Cask emploie quatre blocs OS/architecture, des URL versionnées et
une étape native `postflight_steps` pour relier `clisati` dans le
préfixe. Cette étape refuse aussi un lien pendant et retire seulement
le lien exact vers l’archive installée. Les licences, notices et le
README restent avec le binaire dans le Caskroom. La procédure ne
demande ni outil d’entraînement tiers, ni Go à l’exécution ni
activation automatique de complétions. Gatekeeper et la quarantaine
restent gouvernés par la configuration normale du système.
[DSL Homebrew](https://docs.brew.sh/Cask-Cookbook#stanza-flight_steps).

Homebrew 6 a introduit Tap Trust. Installer par nom pleinement qualifié
accorde la confiance à ce Cask. Pour `fetch` ou `audit` avant la première
installation, `brew trust --cask benabot/clisati-test/clisati-test` suffit
dans la recette. Avant Homebrew 6, la confiance explicite des taps tiers
n’était pas exigée par défaut. Le nom pleinement qualifié reste utilisable
pour lever l’ambiguïté. La recette complète a été exercée avec
Homebrew 7.0.21.
[Tap Trust](https://docs.brew.sh/Tap-Trust) · [Manuel brew](https://docs.brew.sh/Manpage).

### Recette Homebrew locale reproductible

Utiliser une installation Homebrew dédiée. La recette locale a cloné
Homebrew 7.0.21 dans un préfixe temporaire avec une copie de son Ruby
portable, un HOME et des caches dédiés. Elle a utilisé le lanceur du
préfixe isolé avec `HOMEBREW_NO_AUTO_UPDATE=1`,
`HOMEBREW_NO_ANALYTICS=1` et `HOMEBREW_NO_SUDO=1`. Dans les commandes
suivantes, `recipe` désigne le répertoire jetable et `brew_recipe` appelle
le `brew` de ce préfixe avec son environnement isolé. Pour obtenir les
entrées à la racine du dépôt, partir d’un `recipe` neuf créé par
`mktemp -d`, puis préparer les deux ensembles.

```sh
(
set -e
mkdir -p "$recipe/apple" "$recipe/ordinary"
cd "$HOME/.clisati-signing/qualification-1552d65"
shasum -c checksums.txt
cp checksums.txt clisati_*_darwin_*.tar.gz "$recipe/apple/"
gh run download 49003911626 -R benabot/clisati -n clisati-snapshot-1 -D "$recipe/ordinary"
)
```

```sh
(
set -e
sha=1552d65f9cd85cdccf62277415f5f93e013fa970
version="0.0.0-snapshot.$sha"
token=benabot/clisati-test/clisati-test
tap="$(brew_recipe --repository)/Library/Taps/benabot/homebrew-clisati-test/Casks"
mkdir -p "$tap"
for n in 1 2; do
    python3 -B scripts/homebrew-cask.py "$version" "$sha" \
        --apple "$recipe/apple" --ordinary "$recipe/ordinary" \
        --go 1.27.5 --recipe "$n" > "$recipe/clisati-test-$n.rb"
    ruby -c "$recipe/clisati-test-$n.rb"
done
cp "$recipe/clisati-test-1.rb" "$tap/clisati-test.rb"
brew_recipe trust --cask "$token"
brew_recipe audit --cask "$token"
brew_recipe fetch --cask --all-platforms --verbose "$token"
brew_recipe install --cask "$token"
)
```

Les archives Apple de cette recette viennent du sous-répertoire
`~/.clisati-signing/qualification-1552d65/` après vérification de son
manifeste. Les archives ordinaires viennent de l’artefact
`clisati-snapshot-1` du [run 49003911626](https://github.com/benabot/clisati/actions/runs/49003911626).
Le préfixe isolé est obtenu avec `brew_recipe --prefix`. Relever
`type -a clisati` avec ce préfixe dans le PATH, puis inspecter
`readlink "$prefix/bin/clisati"`, la version, le SHA et les notices.
Avec un HOME et un `XDG_DATA_HOME` synthétiques, entraîner une réponse
`pwd`, passer les préférences en français et enregistrer les SHA-256
des deux JSON. Rejouer `brew_recipe reinstall --cask "$token"`, copier
`clisati-test-2.rb` au même emplacement dans le tap et lancer
`brew_recipe upgrade --cask "$token"`. Contrôler le suffixe de recette
`,2`, la version et le SHA du binaire, puis `stats` et les empreintes des
JSON. Après `brew_recipe uninstall --cask "$token"`, seul le lien de ce
Cask doit avoir disparu et les JSON doivent rester identiques.

Dans le préfixe jetable, recommencer avec chaque obstacle sur
`bin/clisati` avant installation, un fichier tiers, un lien actif et
un lien pendant. Attendre un refus et vérifier que l’obstacle reste
intact. Après une installation réussie, remplacer le lien dans le
préfixe de recette par un lien tiers et vérifier sa conservation à la
désinstallation. Comparer les données et le contenu du canal concurrent.
Le test local a couvert ces cas, les deux révisions de recette et la
résolution des quatre URL par `brew fetch --os … --arch … --verbose`.
L’upgrade a conservé le même binaire snapshot et a changé la recette.

Pour les versions distribuées, suivre la
[procédure du tap correspondant](#p53b5-tap).

### Installation Go

L’installation distante a réussi le 13 décembre 2026 avec Go 1.27.5
sur macOS ARM64, depuis le SHA publié exact. Les trois caches ou
destinations étaient isolés. La vérification Go des modules était active.

```sh
go_recipe=$(mktemp -d)
mkdir -p "$go_recipe/bin"
env GOBIN="$go_recipe/bin" GOCACHE="$go_recipe/cache" GOMODCACHE="$go_recipe/modules" \
    GOWORK=off GOTOOLCHAIN=local \
    go install github.com/benabot/clisati/cmd/clisati@37f5df935d9933782947f6777b1302a21f6a1306
"$go_recipe/bin/clisati" --version
go version -m "$go_recipe/bin/clisati"
```

Ce binaire publié affiche `clisati version dev (SHA unknown)`. Go
enregistre pourtant le module `v0.0.0-20261212184445-37f5df935d99` et sa
somme. Le correctif local récupère la version de module téléchargé
lorsque Go fournit sa somme. Sur Go 1.27, une compilation locale peut
aussi avoir une version issue du VCS sans somme de module. Sa version
affichée reste `dev`. GoReleaser garde la priorité et l’information
`vcs.revision` fournit le SHA complet lorsqu’elle existe. La
pseudo-version ne fournit pas un SHA complet. Le correctif intégré a
été vérifié en installation distante sur Debian ARM64.
[Résultat P5.3b.1](#p53b1-linux-arm64).
[Installation Go par version](https://go.dev/ref/mod#go-install) ·
[Métadonnées de compilation](https://pkg.go.dev/runtime/debug#BuildInfo).

Les commandes à qualifier quand les tags correspondants seront publiés
sont les suivantes.

```sh
go install github.com/benabot/clisati/cmd/clisati@v1.0.0-rc.1
go install github.com/benabot/clisati/cmd/clisati@v1.0.0
```

Sur un `GOBIN` dédié, l’installation suivante remplace le binaire du
même nom. Le retrait consiste à enlever uniquement le fichier du
`GOBIN` identifié, après vérification de son chemin et de sa provenance.
Les données de Clisati sont indépendantes de ce répertoire.

<a id="p53-pkg"></a>

### PKG macOS et coexistence

Le reçu `io.github.benabot.clisati` et les chemins du payload sont
communs. Installer compare les versions des paquets portant le même
identifiant selon le manuel système `man pkgbuild`. Les valeurs
générées sont trois composantes numériques. Les deux premières viennent
du tag et la troisième réserve 1 000 valeurs par correctif. La phase
stable vaut 999 et les RC utilisent 1 à 998. Les snapshots gardent
`0.0.0`.

| Étiquette du binaire ou de la recette | Version Installer |
| --- | --- |
| Snapshot | `0.0.0` |
| `v1.0.0-rc.1` | `1.0.1` |
| `v1.0.0` | `1.0.999` |
| `v1.0.1-rc.1` | `1.0.1001` |
| `v1.0.1` | `1.0.1999` |

Sur macOS 27.2.1, une distribution de recette a exécuté
`system.compareVersions` via `installer -showChoicesXML`. Les
comparaisons croissantes du tableau, l’égalité et l’ordre inverse ont
produit le résultat attendu, avec un témoin de choix désactivé.
[Référence du comparateur Installer](https://developer.apple.com/documentation/DeveloperTools/Reference/InstallerJavaScriptRef/InstallerJavaScriptRef.pdf#page=28).

Le garde vérifie le reçu du volume cible, refuse un reçu plus récent et
accepte la réinstallation à version égale sous réserve de la propriété
du payload. Les chemins occupés doivent être ordinaires, à lien unique,
`root:wheel` et correspondre à la taille et à la somme du BOM installé.
Le BOM détecte les écarts locaux. La provenance cryptographique vient
du PKG signé et de son attestation. Les liens symboliques, y compris
pendants, et les parents redirigés sont refusés. Cet exécutable de garde
est intégré aux PKG de recette et au mode paquet pour un tag. La
qualification Apple du 12 décembre reste celle du snapshot sans garde.

<a id="p53-pkg-trust"></a>

#### Frontières de confiance du garde PKG

La revue de `14f54b4` a relevé qu’un compte autorisé à modifier un
répertoire parent pouvait en changer les entrées après le contrôle et
avant l’écriture privilégiée d’Installer. Ce constat découle du code
et des permissions possibles sous `/usr/local`. Il ne repose sur
aucune exploitation démontrée.

Le garde contrôle les ancêtres du point de montage, du payload et du
reçu. Un répertoire existant doit appartenir à root, sans écriture
pour le groupe ou les autres et sans ACL. Le refus couvre toutes les
ACL, y compris les ACL en lecture seule. La vérification inclut les
points de montage avec propriété activée. Un autre système de fichiers
sous le payload ou le reçu entraîne un refus. Le garde refuse les
redirections, accepte l’alias macOS `/var` vers son `private/var` sur le
volume concerné et vérifie directement la cible et ses parents. Les deux
fichiers du reçu doivent être ordinaires, à lien unique, appartenir à root
et satisfaire les mêmes contrôles de droits avant consultation par
`pkgutil` ou lecture du BOM. Un reçu présent mais non vérifiable entraîne
un refus.
[Permissions Unix et ACL sur macOS](https://developer.apple.com/library/archive/documentation/FileManagement/Conceptual/FileSystemProgrammingGuide/FileSystemDetails/FileSystemDetails.html).

Le PKG refuse un `/usr/local` confié à un compte Homebrew Intel ou
Rosetta si l’une de ces conditions échoue, même si le chemin du binaire
est libre. Le garde ne change ni propriétaires, ni permissions, ni
ACL. Utiliser le Cask ou une archive autonome sur ce préfixe.

Les contrôles ont lieu avant la pose du payload. Le garde ne verrouille
pas les chemins jusqu’à l’écriture et ne peut pas empêcher un autre
processus privilégié de modifier les répertoires, les montages ou les
reçus après son passage. Effectuer les opérations de gestionnaire en
série sur un volume administré.

Pour la recette sans privilèges, vérifier le manifeste Apple puis faire
`pkgutil --expand-full` du PKG approuvé dans une destination neuve.
Copier son universel dans `WORK/universal/clisati` et placer les deux
notices du payload à la racine de `WORK`. Exécuter depuis le dépôt
`scripts/apple-package.sh --recipe "$work" v1.0.0-rc.1`. Le script écrit
le chemin de son PKG non signé. L’étendre avec `pkgutil --expand-full`,
contrôler le bordereau et la version, puis lancer
`python3 -B testdata/test_pkg_collision.py "$expanded/component.pkg/Scripts/preinstall"`.
La recette locale a contrôlé les cinq versions du tableau de cette
manière, exercé les collisions sans reçu et relu le PKG signé d’origine
avec `pkgutil`, `stapler validate` et `spctl --assess --type install`.
Après durcissement, un PKG de recette non signé a été construit et
extrait sur macOS ARM64 27.2.1. Le test a exercé son garde sur un arbre
synthétique avec des permissions et une ACL macOS réelles. Il a vérifié
le refus du propriétaire non-root, des écritures de groupe et des
autres, de l’ACL d’écriture même en présence d’un attribut étendu, des
redirections et d’un fichier de reçu synthétique non fiable. Les
comparaisons avant et après ont confirmé la préservation des chemins,
droits, ACL et fichiers tiers. La syntaxe Bash, ShellCheck, les 25 tests
Apple et les quatre tests du garde de release ont réussi. La
consultation d’un reçu Clisati réel et
la pose du payload par Installer restent à qualifier.
Un paquet reconstruit pour diffusion doit suivre la future qualification
Apple avec la version et le garde définitifs.

Le PKG installe `/usr/local/bin/clisati` et les deux notices dans
`/usr/local/share/doc/clisati/`. Sur ARM64 natif, Homebrew utilise
`/opt/homebrew` et les deux canaux peuvent coexister. Sur Intel ou sous
Rosetta, Homebrew et le PKG visent le même chemin. Le canal installé
en premier garde son fichier ou son lien. Le passage au PKG exige
également un préfixe qui satisfait les contrôles ci-dessus. Vérifier
`type -a clisati` et utiliser un chemin absolu pour identifier
l’exécutable voulu.

#### Retrait ciblé du PKG

1. Relever `pkgutil --pkg-info io.github.benabot.clisati` et
   `pkgutil --files io.github.benabot.clisati`. Confirmer le volume, la
   version et le chemin d’installation attendus.
2. À partir du PKG signé de cette version, vérifier son empreinte et
   sa signature, puis extraire le payload dans un répertoire neuf.
   Examiner les composants de chacun des trois chemins d’installation.
   Préserver tout lien ou chemin dont la provenance diffère. Pour
   chaque fichier à retirer, confirmer le reçu, le type ordinaire à
   lien unique, `root:wheel` et la correspondance octet pour octet
   avec le payload fiable. En cas d’écart, interrompre le retrait pour
   identifier le fichier et le canal qui le possède.
3. Retirer individuellement les trois fichiers appartenant à ce reçu,
   avec les droits nécessaires, puis vérifier que les autres binaires
   et les JSON restent présents. Les répertoires partagés restent en
   place. Oublier ensuite le reçu avec
   `pkgutil --forget io.github.benabot.clisati`. Cette commande oublie
   uniquement le reçu.

<a id="p53b-recette"></a>

### P5.3b — Scénarios de qualification restants

Les scénarios de recette ci-dessous décrivent le périmètre historique
P5.3b. Pour le véritable paquet candidat, utiliser la
[recette PKG RC2](RECETTE-PKG.md) et les
[résultats publics RC2](#qualification-publique-rc2).

1. **Homebrew et PKG.** Le Cask de recette et Go par SHA sont qualifiés
   sur les quatre cibles. Vérifier le chemin commun sur Intel natif et,
   si disponible, sous Rosetta. Vérifier aussi ARM64 natif avec les
   deux canaux présents.
2. **PKG signé sur macOS propre.** Vérifier les sommes, la signature,
   le ticket et l’attribut de quarantaine posé par le téléchargement
   normal. Ouvrir puis installer via Installer sur les versions et
   architectures retenues. Vérifier reçu, modes, `type -a clisati` et
   retrait ciblé. Relever séparément l’ouverture du binaire issu du
   Cask dans ce même contexte de quarantaine.
3. **Cycle du PKG de recette sur macOS jetable.** Installer, réinstaller
   à version égale, mettre à jour de la RC de recette vers la stable
   de recette, puis présenter le PKG inférieur et vérifier le refus.
   Après retrait du paquet vérifié, réinstaller le paquet inférieur
   et contrôler la reprise avec les mêmes données. Rejouer la
   collision dans les deux ordres sur `/usr/local`, avec un binaire
   tiers et un lien pendant. Sur le préfixe de la VM, vérifier aussi
   les refus avec propriétaire non-root, écriture de groupe ou ACL
   d’écriture, à chaque fois avec un fichier tiers témoin. Vérifier
   le parcours avec le vrai reçu Installer et un préfixe conforme.
   Pour tout autre volume annoncé, vérifier la propriété activée
   et le refus lorsque cette propriété est désactivée. Exécuter les
   opérations de gestionnaire en série sur le même préfixe.
4. **Go et exécution hors ligne.** L’installation par SHA et l’exécution
   hors ligne ont réussi sur les environnements Linux et macOS ARM64 et
   AMD64 de recette. Rejouer au tag candidat autorisé.
   Pour chaque canal installé, exécuter
   [install_smoke.py](../testdata/install_smoke.py) avec le chemin du
   binaire, sa version et le SHA réellement affiché, dans le profil
   `sandbox-exec` sans réseau ou dans un espace réseau Linux isolé.
   Contrôler version, aide, corpus EN/FR, TUI sous PTY, réponse et
   sauvegarde. Conserver un HOME et un XDG synthétiques entre les
   opérations et comparer les JSON. Répéter pour la stable après sa
   publication autorisée.

Les validations déjà acquises et leurs limites sont dans la
[matrice par canal](COMPATIBILITY.md#p53-installation). Le téléchargement
et la vérification d’attestation requièrent généralement Internet.
L’exécution après installation a été vérifiée séparément, sans réseau
et sans outil supplémentaire dans le `PATH`.

<a id="p53b1-linux-arm64"></a>

### P5.3b.1 — Recette native Debian ARM64 du 13 décembre 2026

La VM dédiée est accessible via `ssh -o BatchMode=yes <alias-ssh>`.
Vérifier `uname -m`, `/etc/debian_version`, le volume, les ressources
et l’élévation non interactive avec `sudo -n true`. La recette a utilisé
Debian 13.8, noyau `6.12.121+deb13-arm64`, ext4, glibc 2.41, quatre vCPU
et 3,8 Gio de RAM vus par l’invité. Installer les prérequis officiels
de Homebrew puis exécuter son installateur officiel épinglé, examiné
et vérifié par son identifiant de blob Git. Le gestionnaire tourne
sans privilèges dans son préfixe standard. Go 1.27.5 a été installé
depuis l’archive officielle Linux ARM64 vérifiée par SHA-256, sous
`/usr/local/go`. La recette utilise Python 3.13.5, Git 2.47.3,
cURL 8.14.1, GCC 14.2.0 et strace 6.13.
[Homebrew sur Linux](https://docs.brew.sh/Homebrew-on-Linux) ·
[Installateur utilisé](https://github.com/Homebrew/install/blob/6096e4c85b4908be92dafd6e9a49633622a0003e/install.sh) ·
[Sommes officielles Go](https://go.dev/dl/).

Le run Snapshot `49120075933` a produit l’artefact `16678812012`,
`clisati-snapshot-1`, sur `refs/heads/dev` à
`1ef437e1254a51bfc021424072bb1a5571a76234`. Récupérer le ZIP par son ID
avec `gh api repos/benabot/clisati/actions/artifacts/16678812012/zip`.
Le SHA-256 du ZIP obtenu correspond au digest déclaré par GitHub,
`a904c4ed36fd6a788f9e46a16b4de2831164f6c3cb825373fa84cabfd09f7ee3`.
Les quatre archives passent `sha256sum -c checksums.txt`. Vérifier
chacune avec `gh attestation verify` en imposant le dépôt
`benabot/clisati`, le workflow signataire `.github/workflows/snapshot.yml`
et le SHA source ci-dessus. Comparer les noms des sujets, les digests
et l’invocation du run. Le SHA-256 Linux ARM64 est
`f0fe9a72e5c0d881c111110b2fc947e8e5053e9750fd24c9a82c2d611425844b`.
En cas d’authentification GitHub, vérifier les attestations sur le poste
de travail et transférer par SCP les archives, le manifeste et les
preuves de vérification. Vérifier de nouveau les sommes sur la VM.
[Run Snapshot](https://github.com/benabot/clisati/actions/runs/49120075933) ·
[Attestation](https://github.com/benabot/clisati/attestations/80576169).

Le générateur accepte un Cask de recette limité à une cible Linux
attestée. Ce mode permet de travailler avec les seuls artefacts
ordinaires du SHA de référence. Il inspecte aussi l’ELF, ses métadonnées
Go et les notices. Les Casks stable et candidat gardent leurs quatre
archives finales vérifiées. Sur le poste où `gh` vérifie les attestations,
`ordinary` désigne le répertoire du manifeste et des archives extraites.

```sh
sha=1ef437e1254a51bfc021424072bb1a5571a76234
for revision in 1 2; do
    python3 -B scripts/homebrew-cask.py "0.0.0-snapshot.$sha" "$sha" \
        --ordinary "$ordinary" --go 1.27.5 --recipe "$revision" \
        --recipe-target linux_arm64 > "clisati-test-$revision.rb" || exit 1
done
```

Les URL `file://` générées visent le répertoire local des archives.
Si le rendu a lieu sur un autre hôte, remplacer uniquement le
répertoire de l’URL par son URI absolue sur la VM, puis contrôler la
syntaxe Ruby et la sélection. Placer les recettes successivement dans
`Casks/clisati-test.rb` du tap local `benabot/clisati-test`. Avec un
HOME, un XDG et un cache dédiés, `brew fetch --cask --verbose` a refusé
le Cask sans confiance. `brew trust --cask benabot/clisati-test/clisati-test`
a ajouté la confiance du seul Cask. Un SHA-256 volontairement incorrect
a été refusé. Après rétablissement de l’empreinte vérifiée, enchaîner
`install`, `reinstall`, `upgrade` avec la révision 2 et `uninstall`.
Le lien résout vers le Caskroom du préfixe `/home/linuxbrew/.linuxbrew`.
Le binaire affiche `0.0.0-snapshot.<SHA>` et le SHA complet. Comparer
`LICENSE`, `THIRD_PARTY_NOTICES.md` et `README.md` avec l’archive.
La révision 2 installe les mêmes octets. Les collisions sur fichier,
lien actif, lien pendant et binaire Go ont été refusées sans modification.
Le retrait a préservé un lien tiers et sa cible Go.

```sh
mkdir -p "$recipe/go-bin"
GOBIN="$recipe/go-bin" GOTOOLCHAIN=local GOWORK=off \
    go install github.com/benabot/clisati/cmd/clisati@1ef437e1254a51bfc021424072bb1a5571a76234
go version -m "$recipe/go-bin/clisati"
"$recipe/go-bin/clisati" --version
```

Go a résolu `v0.0.0-20261213140613-1ef437e1254a` avec une somme de
module. Le binaire reprend cette version et affiche `SHA unknown`.
Un build depuis le checkout affiche `dev` et le SHA Git si Go le
fournit. GoReleaser continue de donner la priorité à sa version
injectée, vérifiée avec le snapshot installé. Le test par tag aura
lieu à la candidate autorisée.

Exécuter pour chaque binaire installé, avec ses valeurs de version et
de SHA affichées, sous l’espace réseau isolé et sans privilèges.

```sh
sudo -n unshare --net --setgid "$(id -g)" --setuid "$(id -u)" -- \
    /usr/bin/python3 -B testdata/install_smoke.py "$binary" "$version" "$displayed_sha"
```

La recette vérifie que le namespace diffère et ne comporte que
`lo`, sans route. Les témoins TCP IPv4 et IPv6 joignables à
l’extérieur sont refusés à l’intérieur. La suite a réussi avec Go
et les deux révisions du Cask. Elle couvre aide, corpus EN/FR,
entraînement, TUI sous PTY, sauvegarde et repli sur les données
héritées. Une réponse de commande accompagnée d’un marqueur local
a été refusée et la trace `execve` ne montre que le lancement de
Clisati. Les empreintes des deux JSON synthétiques, créés par
l’installation Go puis relus par les deux canaux, sont restées
identiques pendant le cycle de retrait, de réinstallation et de mise
à niveau. Homebrew a signalé un Landlock ABI 6 pour ses opérations de
gestionnaire. L’exécution hors ligne a été vérifiée dans un espace
réseau séparé de ce mécanisme.

Le contrôle final a comparé les métadonnées Go du binaire au relevé de
qualification et a enregistré son empreinte avant son retrait. Il a
confirmé l’absence du Cask, du lien Homebrew, du binaire installé dans
le `GOBIN` de recette, du tap local et de sa confiance associée. La VM
reste démarrée et accessible par SSH avec élévation non interactive.
Homebrew et Go restent installés. Les deux JSON concordent avec leurs
empreintes initiales. Les journaux, attestations et preuves sont
conservés dans le répertoire de qualification.

Les neuf tests ciblés du générateur passent. Ils couvrent le refus de
l’option seule, le nom `clisati-test`, le refus d’un rendu stable ou
candidat incomplet et les contrôles d’intégrité, d’attestation et de
métadonnées de l’archive sélectionnée. Le rendu à quatre cibles reste
identique pour la recette, la candidate et la stable. Les tests Go
ciblés sur `--version` ont réussi pendant la qualification initiale.

<a id="p53b1-integration"></a>

#### Intégration de P5.3b.1 sur dev

Le mainteneur a accepté définitivement la recette Debian ARM64 et a
publié le relevé et le complément du générateur sur `dev` à
`1fa05f11b065970bac89fb9311f55b4ffec51055` le 13 décembre 2026.
La CI `49138096890` a réussi (4/4 jobs) et le Snapshot `49138096843`
a réussi (6/6). Le run Apple `49138096874` a été ignoré conformément
à la politique d’autorisation. Le nouveau Snapshot attesté fournit la
référence de la recette Linux AMD64.
[CI](https://github.com/benabot/clisati/actions/runs/49138096890) ·
[Snapshot](https://github.com/benabot/clisati/actions/runs/49138096843) ·
[Attestation](https://github.com/benabot/clisati/attestations/80612715) ·
[Apple snapshot qualification](https://github.com/benabot/clisati/actions/runs/49138096874).

<a id="p53b2-linux-amd64"></a>

### P5.3b.2 — Qualification Homebrew et Go sur Linux AMD64

#### Acceptation native du 13 décembre 2026

Le mainteneur accepte P5.3b.2 sur le commit de qualification
`5b065f541ac1a27ae282d4c9ce3cf4f2c03e9f37`. Le lot est intégré et
publié sur `dev` à `850aa0803e65a86d7026f3d53b3b4d2bfa4459af` le
13 décembre 2026. La CI a réussi (4/4) et le Snapshot a réussi (6/6)
sur ce SHA. Le workflow Apple a été ignoré conformément à la politique
d’autorisation.
[CI](https://github.com/benabot/clisati/actions/runs/49148698132) ·
[Snapshot](https://github.com/benabot/clisati/actions/runs/49148698125) ·
[Attestation](https://github.com/benabot/clisati/attestations/80635359) ·
[Workflow Apple](https://github.com/benabot/clisati/actions/runs/49148698160).

| Preuve GitHub | Résultat sur le commit de qualification |
| --- | --- |
| [CI 49146306272](https://github.com/benabot/clisati/actions/runs/49146306272) | 4/4 jobs réussis. |
| [Snapshot 49146306228](https://github.com/benabot/clisati/actions/runs/49146306228) | 5/5 jobs obligatoires réussis. L’attestation réservée aux snapshots de `dev` a été ignorée sur la branche de qualification. |
| [Installation qualification 49146306248](https://github.com/benabot/clisati/actions/runs/49146306248) · [Job 151182675224](https://github.com/benabot/clisati/actions/runs/49146306248/job/151182675224) | 20/20 scénarios réussis. |

Le runner GitHub hébergé utilisait Ubuntu 24.04.5 LTS AMD64 natif,
le noyau `7.0.0-1020-azure`, Homebrew 7.0.17 au préfixe
`/home/linuxbrew/.linuxbrew` et Go 1.27.5. Le Cask local `clisati-test`
a utilisé l’archive du snapshot de `dev`
`1fa05f11b065970bac89fb9311f55b4ffec51055`, artefact `16686895520`.
`go install` a ciblé ce même SHA dans un `GOBIN` dédié.
[Attestation 80612715 du snapshot source](https://github.com/benabot/clisati/attestations/80612715).

La confiance ciblée, le refus du checksum erroné, l’installation,
la réinstallation, l’upgrade de recette 1 → 2 et la désinstallation ont
réussi. Les collisions avec fichier, lien actif, lien pendant et binaire
Go ont préservé les obstacles. La désinstallation a conservé le lien tiers
de remplacement et sa cible. Les parcours hors ligne du binaire Go et
des deux révisions du Cask ont vérifié les témoins IPv4/IPv6, le corpus
EN/FR, la TUI et la restauration du terminal sous PTY, la progression,
les préférences et la trace `execve`. Le contrôle final confirme la
préservation des JSON synthétiques et le retrait des installations
de recette, du tap, de sa confiance et du répertoire temporaire.
Le run valide les deux correctifs du parseur Go et de l’assertion sur
le diagnostic Homebrew sur le runner réel.

L’upgrade a utilisé deux révisions du Cask local pour le même snapshot.
La qualification couvre cet environnement Ubuntu et les recettes locales
Homebrew et Go par SHA. Les autres distributions et planchers Linux,
le Cask public et les installations par tag candidat ou stable restent
à qualifier. Les recettes macOS et du PKG relèvent des autres étapes P5.3b.

#### Préparation et historique des tentatives

Préparation locale le 13 décembre 2026. Le workflow
[Installation qualification](../.github/workflows/installation-qualification.yml)
exerce les canaux sur un runner GitHub hébergé `ubuntu-24.04` X64. Le
SHA de qualification est le nouveau commit contenant le workflow. Le
SHA source vérifié est celui de P5.3b.1 publié sur `dev`.

Contrôles locaux réussis le 13 décembre 2026. La syntaxe Python, Bash et
Ruby ainsi qu’`actionlint` passent. La simulation du filtre et le garde
Bash couvrent 17 cas dont 16 refus. Les tests ciblés couvrent le générateur
(10), la référence (6) et les contrôles de workflow existants (29).
Le ZIP réel passe les contrôles du manifeste et de provenance. Un ZIP
altéré est refusé avant extraction. La partie fonctionnelle et PTY de
la suite d’installation passe sur un binaire macOS ARM64 local. Le
cycle Homebrew, `go install` et le confinement Linux du nouveau
workflow restaient à exécuter sur le runner.

Le 13 décembre 2026, CI et Snapshot ont réussi sur
`d025f6fb5ebe4817403025fa125aa8a66adb3958`. La première qualification
d’installation a vérifié l’artefact et son attestation, généré les deux
Casks, résolu la pseudo-version Go et compilé l’ELF AMD64. Le journal
affiche notamment des options CGO vides. Go omet alors la propriété JSON
`Value` et le parseur a levé `KeyError: 'Value'`. Le parcours hors ligne
et le cycle Homebrew n’ont pas été atteints.
[CI](https://github.com/benabot/clisati/actions/runs/49141919936) ·
[Snapshot](https://github.com/benabot/clisati/actions/runs/49141919939) ·
[Qualification d’installation](https://github.com/benabot/clisati/actions/runs/49141920100) ·
[Sérialisation des métadonnées Go](https://go.dev/src/runtime/debug/mod.go).

Le correctif local mutualise la lecture des options entre le vérificateur
de l’installation Go et celui du snapshot. Une propriété `Value` omise est
lue comme une chaîne vide. Les quatre tests ciblés couvrent la régression,
les refus sur la cible, la version, la somme et le remplacement du module,
et les révisions Git. L’inspection locale de l’ELF du snapshot de référence
passe également avec ce parseur. La deuxième tentative a exercé ce
correctif sur le runner.

Sur `0927a9c3df3bb57625f56c20f1f6d0c55769dd73`, CI et Snapshot ont réussi.
La deuxième qualification a validé la provenance, l’installation Go
native et son parcours hors ligne, avec témoins IPv4/IPv6 et trace
`execve`. Homebrew 7.0.17 a refusé le Cask sans confiance et a refusé
l’archive après injection d’un checksum incorrect. Le script n’a pas
reconnu le libellé de ce second refus. Le nettoyage a réussi.
[CI](https://github.com/benabot/clisati/actions/runs/49143940593) ·
[Snapshot](https://github.com/benabot/clisati/actions/runs/49143940550) ·
[Deuxième qualification](https://github.com/benabot/clisati/actions/runs/49143940510).

Le correctif local reconnaît le diagnostic de la file de téléchargement
Homebrew et la forme `SHA-256 mismatch`. Il vérifie le code de sortie,
le motif de refus et les empreintes affichées, en associant la valeur
attendue au Cask modifié et la valeur calculée à l’archive attestée.
Quatre tests ciblés couvrent le diagnostic réel, les autres formulations
et le rejet des diagnostics ou empreintes qui ne correspondent pas.
Les journaux Debian ARM64 montrent que les collisions sur fichier et
lien correspondent déjà au motif `EEXIST` sur `bin/clisati`. La troisième
tentative a validé le correctif, la sélection de l’archive et le cycle
d’installation Homebrew sur le runner AMD64.
[Homebrew 7.0.17](https://github.com/Homebrew/brew/blob/7.0.17/Library/Homebrew/download_queue.rb#L168-L174) ·
[Homebrew 7.0.21](https://github.com/Homebrew/brew/blob/7.0.21/Library/Homebrew/download_queue.rb#L168-L174).

| Référence | Valeur |
| --- | --- |
| Source de l’artefact et cible de `go install` | `1fa05f11b065970bac89fb9311f55b4ffec51055` |
| Run et tentative Snapshot | `49138096843/attempts/1` |
| Artefact Actions | `16686895520`, `clisati-snapshot-1` |
| SHA-256 du ZIP | `4a2e44409eb2c429c5287d136467605aac14df6619a854a6119ee2f599e1e2d6` |
| SHA-256 de l’archive Linux AMD64 | `84b45dcacde271ef0ccecb27ebcf794067ef561ed2c8ecfc787e4639ee0b81c6` |
| SHA-256 du binaire snapshot Linux AMD64 | `1492b182c8d665f7647bc62e8603cadccd1c8ea2cf6274ac260cdac6926c40c0` |
| Pseudo-version Go résolue | `v0.0.0-20261213165944-1fa05f11b065` |

GitHub annonce une expiration le 20 décembre 2026 à 17:05:29 UTC.
L’expiration, une identité divergente ou une attestation invérifiable
bloquent le job. Un changement de référence impose de vérifier et
d’autoriser de nouveau le commit contenant les références exactes.
[Artefact](https://github.com/benabot/clisati/actions/runs/49138096843/artifacts/16686895520).

Le jeton de lecture injecté dans l’étape de récupération sert aux appels
REST GitHub pour le run, l’artefact et les bundles. Les deux checkouts
n’enregistrent pas d’identifiants. Le job contrôle le digest du ZIP, son
contenu et les quatre checksums. La vérification Sigstore reçoit ensuite
le bundle local dans une étape dédiée sans jeton. Elle impose le workflow
signataire, `refs/heads/dev`, le SHA et l’invocation issue du certificat
signé. Le générateur utilise `--recipe-target linux_amd64`, le bundle et
le checkout source pour les documents. Le cycle Homebrew utilise la
version disponible sur le runner, relève les liens vers sa documentation
officielle versionnée et conserve le préfixe `/home/linuxbrew/.linuxbrew`.
Le Cask et le tap de recette sont locaux.
[Image du runner](https://github.com/actions/runner-images/blob/main/images/ubuntu/Ubuntu2404-Readme.md) ·
[Vérification d’attestation](https://cli.github.com/manual/gh_attestation_verify).

Le résumé Actions et les journaux donnent l’environnement, les versions
et chemins, les empreintes, chaque résultat et le nettoyage. Vérifier la
réussite du job `Installation channels (Linux AMD64)` et la trace des
scénarios. Les témoins TCP IPv4 et IPv6 doivent être joignables hors du
namespace et refusés à l’intérieur. La suite `testdata/install_smoke.py`
exerce aide, version, corpus bilingue, entraînement, TUI et restauration
PTY. La trace `execve` et le témoin sur disque contrôlent le refus
d’exécution d’une réponse. Le cycle Homebrew vérifie les deux révisions,
les refus, les liens tiers et la conservation des mêmes JSON synthétiques
lus par les deux canaux. Un diagnostic de Homebrew au contrôle de version,
de préfixe ou d’accès relève d’abord de l’environnement du runner. Le
relevé du scénario et son journal permettent de situer les autres échecs.

#### Activation et retrait par le mainteneur

Cette procédure décrit la campagne Linux déjà terminée. Pour le workflow
avec sélection de campagne, suivre [l’activation de P5.3b.3](#p53b3-activation).

Exécuter depuis le checkout après création et revue du commit de
qualification. Créer la variable de dépôt **avant** le premier push du
commit. La branche par défaut `main` ne contient pas ce workflow lors
de la préparation. Le déclencheur est un push sur
`build/p53-installation`, avec égalité stricte du SHA autorisé et du SHA
du push. Un push sans autorisation peut apparaître avec le job ignoré.
Les relances du même run sont exclues par le contrôle de la première
tentative. Si le SHA a déjà été poussé, un nouveau push sans changement
de ref ne déclenche aucune qualification. Autoriser alors un nouveau
commit de qualification revu.

```sh
(
set -e
p53_sha=$(git rev-parse --verify 'refs/heads/build/p53-installation^{commit}')
git cat-file -e "$p53_sha:.github/workflows/installation-qualification.yml"
gh variable set P53_QUALIFICATION_SHA --repo benabot/clisati --body "$p53_sha"
git push origin "$p53_sha:refs/heads/build/p53-installation"
gh run list --repo benabot/clisati --branch build/p53-installation --commit "$p53_sha" --event push \
    --json databaseId,workflowName,status,conclusion \
    --jq '.[] | select(.workflowName == "Installation qualification")'
)
```

Le run peut apparaître après quelques secondes. Reprendre son
`databaseId` et consulter la conclusion du job même si le run lui-même
est vert.

```sh
gh run watch "$p53_run_id" --repo benabot/clisati --exit-status
gh run view "$p53_run_id" --repo benabot/clisati --json jobs \
    --jq '.jobs[] | [.name, .conclusion] | @tsv'
```

Après la campagne, retirer la variable même si le job a échoué.
Le retrait écarte les prochains pushs. Pour interrompre un run déjà
autorisé qui tourne encore, utiliser `gh run cancel` sur cet identifiant.

```sh
gh variable delete P53_QUALIFICATION_SHA --repo benabot/clisati
gh variable list --repo benabot/clisati --json name \
    --jq '.[] | select(.name == "P53_QUALIFICATION_SHA") | .name'
```

La liste filtrée doit rester vide. Pour chaque campagne, consigner le SHA
de qualification, le run, les conclusions et les éventuelles réserves.
L’intégration dans `dev` suit la
[procédure sous protections](../AGENTS.md#integration-protegee).

<a id="p53b3-macos"></a>

### P5.3b.3 — Qualification Homebrew et Go sur macOS ARM64 et AMD64

P5.3b.3 est définitivement acceptée sur
`6fa8a5c9b5258d62e7d32cdd997421d160e7b18d`. La clôture est intégrée et
publiée sur `dev` à [`c832a94`](#p53b4-pkg). La première campagne `macos` du
[workflow d’installation](../.github/workflows/installation-qualification.yml)
a réussi sur les deux runners GitHub hébergés. Le job Linux AMD64 a été
ignoré conformément à la sélection de campagne.

| Preuve GitHub | Résultat sur le commit qualifié |
| --- | --- |
| [CI 49154410190](https://github.com/benabot/clisati/actions/runs/49154410190) | 4/4 jobs réussis. |
| [Snapshot 49154410131](https://github.com/benabot/clisati/actions/runs/49154410131) | 5/5 jobs obligatoires réussis. |
| [Installation qualification 49154410145](https://github.com/benabot/clisati/actions/runs/49154410145) | Les deux jobs macOS ont réussi à la première tentative. |

| Job natif | Runner | Préfixe Homebrew | Résultat |
| --- | --- | --- | --- |
| [ARM64, job 151208472888](https://github.com/benabot/clisati/actions/runs/49154410145/job/151208472888) | `macos-15` | `/opt/homebrew` | 20/20 scénarios. |
| [Intel AMD64, job 151208473072](https://github.com/benabot/clisati/actions/runs/49154410145/job/151208473072) | `macos-15-intel` | `/usr/local` | 20/20 scénarios. |

Les deux runners utilisaient macOS 15.8.3 (24H241), Homebrew 7.0.19 et
Go 1.27.5. Les deux jobs ont vérifié la provenance et l’intégrité des
archives, la signature et la notarisation, la confiance ciblée et le
refus du checksum incorrect. L’installation, la réinstallation, l’upgrade
de recette, la désinstallation et les collisions ont réussi, avec
préservation des fichiers, liens tiers et données synthétiques. Le parcours
hors ligne avec témoins IPv4/IPv6, la TUI sous PTY et le nettoyage complet
ont réussi sur les deux architectures.

Les journaux attestent la présence de `com.apple.quarantine` sur les
binaires installés par Homebrew et leur exécution réussie sur les runners.
Le premier lancement après un téléchargement utilisateur normal sur un
macOS propre avec Gatekeeper fait partie des essais complémentaires.
Le cycle du PKG et les reçus Installer sont désormais validés sur APFS
isolé. Les collisions PKG/Homebrew complémentaires, la compatibilité
effective avec macOS 13, les canaux publics par tag et la qualification de
la candidate restent ouverts. [Clôture APFS](#p53b4-cloture-apfs).

Le garde initial exige le dépôt et son identifiant, un push sur
`build/p53-installation`, le SHA exact de la branche et du push,
la première tentative, la campagne explicite et l’architecture native.
Il refuse une exécution traduite. La campagne macOS laisse le job Linux
ignoré. Le jeton de lecture est injecté pour la récupération des métadonnées,
du ZIP et du bundle. Les checkouts n’enregistrent pas les identifiants.
[Architecture des runners](https://github.com/actions/runner-images#available-images) ·
[Vérification Sigstore](https://cli.github.com/manual/gh_attestation_verify).

#### Références et preuves vérifiées

- Le Cask utilise les archives signées du SHA
  `1552d65f9cd85cdccf62277415f5f93e013fa970` et le checkout historique
  de ce SHA pour vérifier README et notices. Le run Apple
  `49003911630/attempts/1` et l’artefact `16630935939` sont épinglés,
  ainsi que le SHA-256 du ZIP et les
  [empreintes individuelles](#provenance-et-intégrité-des-fichiers-finaux).
  Le job vérifie l’association avec le dépôt, le run, l’invocation signée,
  le workflow Apple, le bundle Sigstore et le nom exact de l’archive.
  [Artefact](https://github.com/benabot/clisati/actions/runs/49003911630/artifacts/16630935939) ·
  [Attestation Apple](https://github.com/benabot/clisati/attestations/80323333).
- Le canal Go installe le paquet publié au SHA
  `850aa0803e65a86d7026f3d53b3b4d2bfa4459af` avec Go 1.27.5.
  Le proxy Go a résolu `v0.0.0-20261213183327-850aa0803e65`.
  La recette compare l’origine, la pseudo-version, la somme et la cible du
  module. Elle utilise le SHA affiché par le binaire d’après ses métadonnées.
  L’installation locale ARM64 a affiché `SHA unknown`.
- Le SHA autorisé pour le workflow et les scripts est le commit de
  qualification `6fa8a5c9b5258d62e7d32cdd997421d160e7b18d`. Le ZIP
  soumis à Apple pour notarisation porte l’UUID
  `6c784f2c-b1a2-4842-a5be-bb466f6fa8ce`.

Le contrôle Apple réutilise `scripts/apple-verify.sh` pour vérifier la
signature Developer ID Application, la chaîne G2, le Hardened Runtime
et l’horodatage sécurisé. Il vérifie le ticket Apple avec
`codesign --check-notarization` et compare le CDHash et le SHA-256 du
binaire aux données de la soumission acceptée. Il répète le contrôle
sur le binaire installé. L’attribut de quarantaine est relevé s’il
est présent. Le premier lancement dûment mis en quarantaine par un
téléchargement utilisateur sur un système propre reste un essai
complémentaire reporté.
[Notarisation des exécutables autonomes](https://developer.apple.com/documentation/security/customizing-the-notarization-workflow/).

Les révisions 1 et 2 du Cask `clisati-test` utilisent le même binaire
attesté. La recette vérifie le refus du Cask avant confiance, la confiance
ciblée, le checksum erroné, l’archive native, les chemins et notices,
la version, la réinstallation et la mise à niveau de la recette.
Elle vérifie aussi la désinstallation, les quatre collisions, la
préservation du lien tiers de remplacement et des données synthétiques,
puis le retrait du tap et de la confiance. Le job journalise la version
de Homebrew, ses documents officiels versionnés et le préfixe utilisé.
[Confiance Homebrew](https://docs.brew.sh/Tap-Trust) ·
[Recettes Cask](https://docs.brew.sh/Cask-Cookbook).

La suite `testdata/install_smoke.py` exerce le binaire Go et les deux
révisions Homebrew sous `sandbox-exec`. Les deux témoins TCP de boucle
locale répondent hors du confinement et y sont refusés. Un marqueur
positif confirme qu’un programme externe peut écrire sous ce
confinement. Clisati doit refuser les réponses directe et composée
sans recréer le marqueur. La suite couvre aussi la CLI avec un PATH vide,
l’aide et le corpus EN/FR, l’entraînement, la progression, les préférences,
le repli sur le répertoire hérité, la TUI et la restauration du terminal.

Lors de la préparation locale du 13 décembre 2026, le ZIP, les deux
bundles et les signatures ont été vérifiés. Les deux archives déclarent un
minimum Mach-O de macOS 13.0. Les quatre recettes Ruby sont syntaxiquement
valides. Le parcours hors ligne a réussi
sur macOS 27.2.1 ARM64 (26B131) pour le binaire Apple extrait et le binaire
de `go install` en répertoire temporaire. Les tests Python des scripts (44)
et du Cask (12), les 20 cas de sélection, les 50 cas des gardes Bash,
`actionlint`, `shellcheck`, les tests Go, `go vet` et le contrôle du diff
ont réussi. Le ZIP et l’attestation de référence Linux AMD64 ont aussi été
revérifiés, avec génération des deux recettes.
[Matrice de compatibilité](COMPATIBILITY.md#p53b3-native).

<a id="p53b3-activation"></a>

#### Procédure d’activation et de retrait par le mainteneur

Pour reproduire la campagne sur un nouveau commit, autoriser le SHA revu
avant son premier push sur la branche de qualification. Laisser les valeurs
en place jusqu’à la fin des deux jobs.
Une relance Actions de ce run ne passe pas le garde de première tentative.
Un push du même SHA déjà présent ne crée pas de nouveau run.

```zsh
(
set -e
p53_sha=$(git rev-parse --verify 'refs/heads/build/p53-installation^{commit}')
git cat-file -e "${p53_sha}:.github/workflows/installation-qualification.yml"
git show "${p53_sha}:.github/workflows/installation-qualification.yml" | rg -q '^  macos:$'
gh variable set P53_QUALIFICATION_CAMPAIGN --repo benabot/clisati --body macos
gh variable set P53_QUALIFICATION_SHA --repo benabot/clisati --body "$p53_sha"
git push origin "${p53_sha}:refs/heads/build/p53-installation"
gh run list --repo benabot/clisati --branch build/p53-installation --commit "$p53_sha" --event push \
    --json databaseId,workflowName,status,conclusion \
    --jq '.[] | select(.workflowName == "Installation qualification")'
)
```

Utiliser le `databaseId` du run après son apparition. Consigner le SHA de
qualification, les deux conclusions, les versions macOS et Homebrew,
les minima Mach-O et les limites observées. Les deux jobs macOS doivent
être en réussite, avec Linux ignoré.

```zsh
gh run watch "$p53_run_id" --repo benabot/clisati --exit-status
gh run view "$p53_run_id" --repo benabot/clisati --json jobs \
    --jq '.jobs[] | [.name, .conclusion] | @tsv'
```

Retirer les deux variables au terme de la campagne, quel que soit le résultat.

```zsh
gh variable delete P53_QUALIFICATION_SHA --repo benabot/clisati
gh variable delete P53_QUALIFICATION_CAMPAIGN --repo benabot/clisati
gh variable list --repo benabot/clisati --json name \
    --jq '.[] | select(.name == "P53_QUALIFICATION_SHA" or .name == "P53_QUALIFICATION_CAMPAIGN") | .name'
```

La commande de liste doit produire une sortie vide. L’intégration suit la
[procédure sous protections](../AGENTS.md#integration-protegee) après
validation des deux jobs.

#### Référence après expiration de l’artefact GitHub

L’artefact de transfert expire le **15 décembre 2026 à 17:56:13 UTC**
(18:56:13 à Paris). Après expiration, la récupération par le workflow
échoue. La copie du répertoire local de qualification permet de
vérifier les fichiers existants. Si le ZIP original est disponible,
conserver et vérifier son empreinte avant extraction. Pour la copie
déjà extraite, vérifier le manifeste, les empreintes épinglées et les
bundles Sigstore individuels, puis les documents historiques, les
signatures et les tickets des deux exécutables. Le SHA-256 du transport
s’applique aux seuls octets du ZIP original.

Depuis la racine du dépôt, sur un Mac, répéter pour les deux cibles
avec un répertoire temporaire distinct par cible. `p53_reference`
désigne le checkout historique à `1552d65`.

```zsh
p53_target=darwin_arm64
p53_digest=1679c0f85bbb29539168e44e39be41276b3fad782041d60c2c774cee780ad7b4
# Pour darwin_amd64, p53_digest=21617fdb1b838a0481d9253bfb53dbf3ec341af15b319fffde8297539719ce1b
p53_work=$(mktemp -d)
mkdir "$p53_work/archives"
cp "$HOME/.clisati-signing/qualification-1552d65/"{checksums.txt,tickets.json,clisati_0.0.0-snapshot.1552d65f9cd85cdccf62277415f5f93e013fa970_darwin_*} \
    "$p53_work/archives/"
gh api "repos/benabot/clisati/attestations/sha256:${p53_digest}" \
    --jq '.attestations[].bundle | @json' > "$p53_work/attestations.jsonl"
GOTOOLCHAIN=local python3 -B .github/scripts/installation_macos.py verify "$p53_work" "$p53_target" \
    --source-root "$p53_reference"
```

Pour continuer la campagne distante après expiration, choisir avec le
mainteneur un transfert autorisé de ces fichiers inchangés et vérifier
les mêmes preuves sur chaque runner. Cette vérification locale peut
être réalisée dès que la copie et les bundles sont disponibles.

<a id="p53b4-pkg"></a>

### P5.3b.4 — Qualification Installer native sur APFS isolé

La clôture de P5.3b.3 est publiée sur `dev` à
`c832a94e745480173de7a5563804c355b61c1c98`.
[CI 49155883429](https://github.com/benabot/clisati/actions/runs/49155883429)
a réussi 4/4 jobs et [Snapshot 49155883420](https://github.com/benabot/clisati/actions/runs/49155883420)
6/6. Les cinq jobs du [workflow Apple 49155883399](https://github.com/benabot/clisati/actions/runs/49155883399)
ont été ignorés comme prévu.

#### Deux origines vérifiées séparément

[installation_pkg_reference.py](../.github/scripts/installation_pkg_reference.py)
réutilise les vérifications Apple et Sigstore de P5.3b.3. Les deux transferts
ont été vérifiés en local. Pour chaque entrée utilisée, vérifier le dépôt,
le workflow et son SHA, le push de `dev`, le run réussi, la tentative 1,
l’artefact, le SHA-256 du ZIP et le manifeste. La vérification Sigstore
impose le nom et le digest du sujet, l’invocation signée et un runner
hébergé. Les empreintes ci-dessous sont celles des fichiers téléchargés.

| Entrée | SHA-256 |
| --- | --- |
| [ZIP Apple 16630935939](https://github.com/benabot/clisati/actions/runs/49003911630/artifacts/16630935939) | `504488e08b1732b68bccc559e49eb04d235ff1a8e5c647d1aa97deb2c614f42f` |
| [PKG historique staplé](https://github.com/benabot/clisati/attestations/80323333) | `99ac14e85f43d30aedd4e0b17aa9d1c4b3212ee99b92b9963f4a1c383bc1ccd4` |
| [ZIP Snapshot 16694006388](https://github.com/benabot/clisati/actions/runs/49155883420/artifacts/16694006388) | `b0246974c978fc0139a30192d78cf476708686bbc03f72ec65e385ef9b6c637f` |
| [Darwin ARM64](https://github.com/benabot/clisati/attestations/80651259) | `d2ed60ad4d6705ae990cfd7caf4321e6a7e5ffb49539f1591b889d4aa1c981ef` |
| [Darwin AMD64](https://github.com/benabot/clisati/attestations/80651259) | `055603f6837ff21513c39051e3eef34a7aa84cf49c5d49c192ca9566a3504d5d` |

**Historique signé.** Le [run Apple 49003911630/1](https://github.com/benabot/clisati/actions/runs/49003911630/attempts/1)
provient de `1552d65f9cd85cdccf62277415f5f93e013fa970`. Les cinq fichiers
extraits concordent octet pour octet avec la copie locale de qualification.
Contrôles réussis avec `apple-verify.sh`, `apple-payload.py`, `pkgutil --check-signature`,
`codesign`, `xcrun stapler validate` et `spctl --assess --type install`.
Les signatures Developer ID Installer et Application G2, le Hardened
Runtime, les horodatages, les deux CDHash et le ticket de notarisation du
PKG (`8359ce0d-9325-4b29-8162-cbbe02da2add`) ont été vérifiés. Ce produit
`0.0.0` sans preinstall ne qualifie aucun refus du garde courant.

**Recettes non distribuables.** Les deux archives Darwin de
[Snapshot 49155883420/1](https://github.com/benabot/clisati/actions/runs/49155883420/attempts/1)
ont fourni les deux exécutables de `c832a94`. Vérification des types,
modes, propriétaires, documents, cibles Mach-O, métadonnées Go 1.27.5,
SHA Git propre et 23 modules, puis comparaison des tranches après
assemblage par `lipo`. Les [cinq versions Installer](#pkg-macos-et-coexistence)
produites par `apple-package.sh --recipe` ont le même binaire snapshot.
Chaque expansion a été contrôlée, y compris version, garde exact, BOM,
permissions et contenu. Les étiquettes simulent l’ordre des versions,
sans tag ni mise à niveau entre releases. La candidate autorisée devra
fournir la preuve de bout en bout avec le garde signé et notarisé.

**Validation locale sans privilèges.** Sur macOS 27.2.1 ARM64,
`install_smoke.py --macos-offline` a réussi sur les deux universels
extraits, avec témoins IPv4/IPv6, CLI bilingue, TUI sous PTY et sauvegarde.
Les deux binaires ont relu les mêmes JSON synthétiques. Le garde de chaque
recette a passé `testdata/test_pkg_collision.py`. Les 56 tests Python Apple,
release et installation, la syntaxe Bash et Python, ShellCheck, actionlint
et `git diff --check` ont réussi. L’installation et les reçus restent à
tester sur les runners. Pour rejouer les contrôles unitaires sans activer
la campagne, utiliser `python3 -B -m unittest discover -s .github/scripts -p 'test_*.py'`.

#### Première campagne sur le volume de démarrage, 14 décembre 2026

Le commit `cf1873dbb66693e4b0531bf413a2755e634bab2c` a passé
[CI 4/4](https://github.com/benabot/clisati/actions/runs/49257576558)
et [Snapshot 5/5 obligatoires](https://github.com/benabot/clisati/actions/runs/49257576723).
Les deux jobs Installer du [run 49257576546](https://github.com/benabot/clisati/actions/runs/49257576546)
ont échoué. Les autres campagnes ont été ignorées. Sur macOS 15.8.3,
les deux runners ont validé les artefacts, la signature, les tickets et la
construction des cinq recettes. System et Data appartenaient au même groupe
APFS avec gestion des propriétaires active et même `st_dev` par machine.

| Job | `st_dev` | Résultat sur `/` |
| --- | --- | --- |
| [ARM64](https://github.com/benabot/clisati/actions/runs/49257576546/job/151543037497) | `16777231` | Refus réel de la recette, code 1. |
| [Intel](https://github.com/benabot/clisati/actions/runs/49257576546/job/151543037966) | `16777221` | Même refus avant et après pose du Cask, lien et binaire Homebrew préservés. |

Sur les deux machines, `/usr/local/bin` appartenait à 501:80 en mode
0775. Le garde a signalé `Clisati Installer: Path is writable by group or others: /usr/local/bin`.
Le script a ensuite déclaré `no trusted prefix for positive Installer qualification`.
Ce résultat démontre le refus lié au préfixe. Il ne prouve ni une collision
au niveau du fichier ni une installation positive. Le PKG historique sans
garde n’a pas été présenté à Installer sur ce préfixe.

<a id="p53b4-apfs"></a>

#### Deuxième campagne du 14 décembre 2026 et reprise sur image APFS isolée

Sur `e576c276081800f9dfa531bcecdc29c58b437975`, la [CI](https://github.com/benabot/clisati/actions/runs/49264081266)
a réussi 4/4 jobs. Pour [Snapshot](https://github.com/benabot/clisati/actions/runs/49264081298),
quatre jobs ont réussi. L’[annulation Darwin ARM64](https://github.com/benabot/clisati/actions/runs/49264081298/job/151565683637)
reste inexpliquée, sans étape enregistrée ni journal disponible.

Les jobs [ARM64](https://github.com/benabot/clisati/actions/runs/49264081312/job/151565176119)
et [Intel](https://github.com/benabot/clisati/actions/runs/49264081312/job/151565175800)
du [run 49264081312](https://github.com/benabot/clisati/actions/runs/49264081312)
ont vérifié les artefacts, attestations et signatures, puis construit les
cinq recettes. Sur macOS 15.8.3, `hdiutil` a quitté avec le code 1 et le
diagnostic `create: -format requires -srcfolder or -srcdevice`. L’échec
précède le montage et la consultation d’Installer pour cette cible.

#### Troisième campagne du 14 décembre 2026

Sur `1805750f09999a53fa8e826f916bba15d225f250`, la [CI](https://github.com/benabot/clisati/actions/runs/49272947244)
a réussi 4/4 jobs et [Snapshot](https://github.com/benabot/clisati/actions/runs/49272947321)
5/5 obligatoires. Les deux jobs du [run 49272947254](https://github.com/benabot/clisati/actions/runs/49272947254)
ont validé les artefacts, les signatures, la notarisation et les cinq
recettes. La création avec `-type UDIF`, le montage, l’identification du
disque et la gestion des propriétaires ont réussi sur macOS 15.8.3.

| Job | Disque et volume | Racine avant et après initialisation | Nettoyage |
| --- | --- | --- | --- |
| [ARM64](https://github.com/benabot/clisati/actions/runs/49272947254/job/151595632665) | `disk5` → `disk6s1` | `501:20 0755` → `root:wheel 0755` | Détachement et suppression réussis |
| [Intel](https://github.com/benabot/clisati/actions/runs/49272947254/job/151595632242) | `disk2` → `disk3s1` | `501:20 0755` → `root:wheel 0755` | Détachement et suppression réussis |

Dans les deux cas, `pkgutil --volume <montage> --pkgs` a renvoyé 1.
La sortie standard capturée par `check_output` ne figurait pas dans le
journal. Aucun diagnostic visible n’établit la cause. La campagne
s’est arrêtée avant `-dominfo` et `-volinfo`. L’absence de base de reçus
initialisée reste une hypothèse.

<a id="p53b4-cloture-apfs"></a>

#### Quatrième campagne et clôture technique du 14 décembre 2026

Sur `c91b3097f2930b2cb07eb0fb5ce729bebbd82177`, la
[CI 49279931836](https://github.com/benabot/clisati/actions/runs/49279931836)
a réussi 4/4 jobs et [Snapshot 49279931892](https://github.com/benabot/clisati/actions/runs/49279931892)
5/5 jobs obligatoires. Le [run 49279931834](https://github.com/benabot/clisati/actions/runs/49279931834)
a exécuté la campagne `pkg`. Linux et Homebrew macOS ont été ignorés
conformément à cette sélection.

| Job natif | Système | Scénarios réussis |
| --- | --- | --- |
| [ARM64 151619804453](https://github.com/benabot/clisati/actions/runs/49279931834/job/151619804453) | macOS 15.8.3 (24H241) | 27/27 |
| [Intel 151619803810](https://github.com/benabot/clisati/actions/runs/49279931834/job/151619803810) | macOS 15.8.3 (24H241) | 27/27 |

Les deux jobs ont vérifié la provenance, la signature et la notarisation
des artefacts historiques, construit les cinq PKG de recette et créé,
monté et sécurisé leur image APFS. Installer a proposé le point de
montage exact pour les six PKG. La requête initiale `--pkgs-plist` a
confirmé un inventaire vide. Le refus témoin a cité le chemin absolu de
l’image.

- Installation et retrait du PKG historique signé et notarisé. Installation
  des recettes non signées avec le garde de production. Vérification des
  reçus et BOM réels ainsi que des fichiers installés.
- Réinstallation de `0.0.0`, progression vers `1.0.1`, `1.0.999`,
  `1.0.1001` et `1.0.1999`, refus de rétrogradation, puis installation
  de `1.0.1` après retrait.
- Refus des fichiers tiers, propriétaires et permissions non fiables,
  ACL, liens symboliques et physiques, BOM portant un lien physique
  supplémentaire et fichier modifié.
- Exécution native et hors ligne, conservation des données synthétiques,
  désinstallations ciblées, préservation du volume de démarrage et
  détachement suivi de la suppression des images.

La qualification APFS isolée est clôturée et
[intégrée dans `dev`](#p53b4-integration). Le garde de production est resté inchangé.
La qualification essentielle du véritable PKG candidat signé et notarisé
avec son garde définitif se fera sur un volume de démarrage macOS récent
et propre avant publication du canal. Le canal PKG peut être reporté
indépendamment des autres canaux de distribution.

Les essais de coexistence réelle PKG/Homebrew sur ARM64, collisions Intel
complémentaires, Rosetta, compatibilité effective macOS 13 et premier
lancement après téléchargement utilisateur normal restent ouverts et
peuvent suivre P5.3b.5 et P5.4. [Décision de périmètre](DECISIONS.md#decision-p53b4-apfs).

<a id="p53b4-integration"></a>

#### Intégration de P5.3b.4 dans dev

Le 14 décembre 2026, `dev` sur GitHub pointe sur
`8e379fc1a4ec677095aecb73df51256bcfa393dd`. Les trois runs de push
ci-dessous portent ce SHA et la branche `dev`.

| Workflow | Résultat dans `dev` |
| --- | --- |
| [CI 49288416428](https://github.com/benabot/clisati/actions/runs/49288416428) | 4/4 jobs réussis. |
| [Snapshot 49288416986](https://github.com/benabot/clisati/actions/runs/49288416986) | 6/6 jobs réussis, avec [l’attestation des quatre archives](https://github.com/benabot/clisati/attestations/80985183). |
| [Apple snapshot qualification 49288416565](https://github.com/benabot/clisati/actions/runs/49288416565) | Les 5 jobs ont été ignorés, conformément à la politique d’activation Apple. |

#### Protocole de la campagne sur APFS isolé

**Faisabilité documentaire.** Les six fichiers `Distribution` extraits
du PKG historique et des cinq recettes omettent `domains`, `rootVolumeOnly`
et les scripts de sélection de volume. La [référence XML Apple](https://developer.apple.com/library/archive/documentation/DeveloperTools/Reference/DistributionDefinitionRef/Chapters/Distribution_XML_Ref.html)
définit alors `enable_anywhere=true`, y compris pour un volume non système.
`productbuild --synthesize` fournit la distribution intégrée par
`productbuild --distribution`. La destination du composant reste
`/usr/local`. Le PKG historique conserve sa signature et son empreinte.

Le 14 décembre, les références ont été téléchargées et revérifiées, les
cinq recettes reconstruites et les six produits inspectés sans installation.
Sur macOS 27.2.1 ARM64, `installer -dominfo -plist` renvoyait une liste
vide et `-volinfo -plist` proposait `/`. Ce relevé local a précédé la
validation native du volume isolé sous macOS 15.8.3. La documentation
[Utilitaire de disque](https://support.apple.com/guide/disk-utility/create-a-disk-image-dskutl11888/mac)
décrit les images vierges. Aucune copie de conteneur système n’est requise.

**Création de l’image.** [installation_apfs.py](../.github/scripts/installation_apfs.py)
vérifie l’autorisation du runner avant création dans l’espace privé du job.
Selon [hdiutil(1) de macOS 15.8](https://man.freebsd.org/cgi/man.cgi?apropos=0&manpath=macOS+15.8&query=hdiutil&sektion=1),
`-type UDIF` produit une image vierge inscriptible UDRW sans source.
`-size 512m` fixe la taille de l’image à 512 Mio, dont une partie sert
à la table de partitions et au système de fichiers. `-layout GPTSPUD -fs APFS`
demande une table GUID et un volume APFS à nom aléatoire.

**Droits et isolation.** `-uid 0 -gid 0 -mode 0755` vise la racine du volume.
[newfs_apfs(8)](https://man.freebsd.org/cgi/man.cgi?apropos=0&manpath=macOS+15.8&query=newfs_apfs&sektion=8)
documente les identifiants de propriétaire et de groupe, sans garantir
le mode obtenu via `hdiutil`. Après `attach -owners on`, le job exige
`GlobalPermissionsEnabled=true` dans [diskutil(8)](https://man.freebsd.org/cgi/man.cgi?apropos=0&manpath=macOS+15.8&query=diskutil&sektion=8)
et relève UID, GID et mode par `lstat`. Aucune modification de la base
système par `enableOwnership`.
Le point de montage unique sous `/Volumes`, le disque associé au fichier
par `hdiutil info`, la partition physique du conteneur, le volume APFS,
son UUID, les droits et la frontière de périphérique doivent concorder.
Un disque préexistant est exclu. Si les droits diffèrent au premier
montage, le job revérifie son autorisation et initialise uniquement la
racine de l’image neuve par `chown` ou `chmod` sans récursion. Il conserve
un descripteur ouvert, refuse les ACL et vérifie l’identité avant chaque
commande. Il contrôle le volume de démarrage après chacune, même en cas
d’échec, et exige `root:wheel` et le mode 0755 sur l’image avant de
poursuivre. Aucun changement sur le répertoire parent ou les préfixes partagés.

Le nettoyage en sortie, y compris sur erreur,
réessaie le détachement du seul disque associé. Si son identité ou sa
disparition reste incertaine, le job échoue sans démontage forcé ni
effacement de disque. Une interruption brutale peut empêcher le nettoyage
local au job, d’où la restriction aux runners jetables.

**Sélection et preuves.** Sur macOS 15.8, [installer(8)](https://man.freebsd.org/cgi/man.cgi?apropos=0&manpath=macOS+15.8&query=installer&sektion=8)
documente les domaines et les volumes proposés au moment de la requête.
[pkgutil(1)](https://man.freebsd.org/cgi/man.cgi?apropos=0&manpath=macOS+15.8&query=pkgutil&sektion=1)
décrit les listes texte et plist par volume ou répertoire personnel.
Il ne définit pas le code 1 comme une preuve d’absence de reçus sur une
image vierge non amorçable. Les emplacements physiques peuvent changer. Le job exige
sur l’image l’alias relatif contrôlé `var -> private/var` et les deux
fichiers du reçu dans `private/var/db/receipts`, conformément au garde.
Il confronte le volume et l’emplacement retournés par `pkgutil --volume`
au périphérique des fichiers et du BOM. Toute divergence arrête le job.
La [convention de l’argument 3](https://bpb-us-e1.wpmucdn.com/sites.psu.edu/dist/4/24696/files/2024/07/psumac2024-macOS-application-packaging-101.pdf#page=119)
a été confirmée par le refus témoin sur chaque runner.

**Interprétation de la liste vide.** Sur macOS 27.2.1 ARM64, dans un
répertoire temporaire vide interrogé en lecture seule, `--pkgs` a renvoyé
1 sans sortie, `--verbose --pkgs` a indiqué qu’aucun paquet n’était présent
et `--pkgs-plist` a renvoyé 0 avec un tableau vide. Pour un chemin inexistant,
les deux listes ont renvoyé 2 avec un diagnostic. Ce test local ne détermine
pas le comportement de l’image sur les runners.

La dernière tentative journalise séparément le code et les deux flux des
requêtes, avec des extraits bornés. Le premier contrôle exige un répertoire
de reçus neuf, lisible et vide, sans plist ni BOM Clisati. La liste texte
initiale doit rester silencieuse avec le code 0 ou 1. Dans les deux cas,
la preuve exigée est `--pkgs-plist` avec code 0, sans diagnostic sur stderr,
et un tableau vide. Après un refus sans reçu ou un retrait, seule cette
requête stricte fait foi. Aucun code 1 n’est admis pour la plist. Après
installation, les contrôles du reçu individuel et du BOM restent inchangés.

Une liste vide ne permet pas de distinguer une base absente d’une base
vide. En cas d’échec, consigner le diagnostic exact de permission, de
volume non pris en charge, de base inaccessible ou corrompue, ou d’autre
erreur système. Sans indice explicite, laisser la cause indéterminée.
Toute réponse contradictoire ou inexploitable arrête la recette.

[installation_pkg.py](../.github/scripts/installation_pkg.py) réserve les
commandes privilégiées au job `pkg`. Le premier contrôle précède le
checkout. Le script contrôle à nouveau le contexte, le push, le workflow,
le SHA et l’architecture native. Le jeton de lecture pour `gh` est limité à
la récupération. Aucun secret Apple, aucune signature, publication ou
modification des protections. Les opérations Installer se suivent en série.

1. Après identification de l’image, avant le garde et la consultation
   des reçus de la cible, exécuter `installer -dominfo -plist` et
   `installer -volinfo -plist` pour chaque PKG. Exiger pour les six produits
   la présence unique du point de montage exact dans les volumes proposés.
   Arrêter au premier échec. Contrôler ensuite le préfixe et les chemins
   avec le garde, la liste initiale des reçus et l’absence des trois
   destinations et du dossier des notices. Avant le produit historique, présenter à la
   recette un fichier tiers sans reçu et contrôler le chemin absolu dans
   le refus réel. Ne jamais retenter sur `/`.
2. Installer le PKG signé avec `-target` sur l’image, vérifier puis effectuer le
   [retrait ciblé](#retrait-ciblé-du-pkg). Pour chaque installation,
   vérifier `io.github.benabot.clisati`, version, volume, emplacement,
   fichiers déclarés, BOM et trois fichiers ordinaires à lien unique
   `root:wheel` de modes 0755/0644/0644 identiques au payload. Avant
   chaque retrait, revérifier la référence, les composants des chemins,
   le reçu et les trois fichiers. Retirer ces trois fichiers un par un,
   confirmer leur absence et la préservation des témoins, puis seulement
   oublier le reçu et vérifier sa disparition.
3. Vérifier les refus sans reçu sur les fixtures du job. Les variantes de
   propriétaire, groupe, autres, ACL seule ou avec xattr et répertoire
   redirigé portent sur la feuille de documentation créée par la campagne.
   Vérifier aussi les liens actif et pendant et le fichier tiers.
4. Installer la recette `0.0.0` deux fois avec renouvellement du reçu,
   puis `1.0.1`, `1.0.999`, `1.0.1001` et `1.0.1999`. Vérifier les refus
   de rétrogradation, de lien physique supplémentaire sur le payload puis
   le BOM réel et de notice modifiée. Retirer la dernière version avant de
   réinstaller `1.0.1`. Contrôler l’exécution native, la version et les
   mêmes données synthétiques au fil des opérations. Exercer hors ligne
   l’historique, la première recette et la réinstallation inférieure.
5. Pour chaque refus, exiger un échec d’Installer et le motif exact émis
   par Clisati dans `-dumplog` ou les nouvelles lignes de `install.log`.
   Comparer contenus, liens, droits, ACL, attributs, reçu, BOM et données.
   Un diagnostic système générique, un motif absent ou un précontrôle
   isolé ne suffisent pas. Voir les manuels Apple locaux `installer(8)`,
   `pkgutil(1)` et `lsbom(8)`.
6. Contrôler avant la campagne, après chaque opération privilégiée et en
   sortie que les trois destinations, le dossier des notices et les reçus
   Clisati restent absents du volume de démarrage. La campagne ne rejoue
   aucun scénario Homebrew. Un succès sur image ne couvre pas le volume
   de démarrage, la coexistence ARM64 ni les deux ordres sur préfixe partagé.

Les 77 tests Python, dont 33 tests Installer et APFS, ont réussi localement.
Les régressions couvrent la priorité des requêtes Installer, la cible
exacte, les deux flux, les réponses invalides et la distinction entre
le premier contrôle et les consultations suivantes.
Syntaxe Bash et Python, Ruff sur les scripts concernés, ShellCheck,
actionlint et `git diff --check` réussis. Aucune image créée localement.

Si Installer exclut le volume ou si `pkgutil` ne permet pas de vérifier
les reçus de façon fiable, arrêter la piste APFS et prévoir après autorisation une VM macOS
jetable de l’architecture manquante, avec snapshot initial propre,
propriétaires activés, sans Homebrew sur `/usr/local`. Pour Intel, utiliser
un hôte Intel. L’exécution privilégiée en VM nécessitera une autorisation
distincte. Pour le plancher, privilégier une VM macOS 13 compatible.
Pour le premier lancement, repartir d’un état propre, télécharger par
navigateur, relever la quarantaine et les décisions de Gatekeeper avant
ouverture et exécution. Le PKG téléchargé ici par API était sans
quarantaine. L’évaluation en mode installation et le minimum Mach-O
`13.0` ne couvrent pas ces essais. Rosetta reste complémentaire.

<a id="p53b4-activation"></a>

#### Activation ponctuelle par le mainteneur

Après revue et commit local, avant le premier push du nouveau SHA,
vérifier que les deux variables temporaires sont libres. Les deux jobs
`Installer PKG` doivent correspondre à ce SHA. Les campagnes `linux` et
`macos` restent ignorées. Aucune relance Actions n’est autorisée.

```zsh
(
  set -e
  p53_sha=$(git rev-parse --verify 'refs/heads/build/p53-installation^{commit}')
  git cat-file -e "${p53_sha}:.github/scripts/installation_apfs.py"
  git show "${p53_sha}:.github/workflows/installation-qualification.yml" | grep -q '^  pkg:$'
  p53_active=$(gh variable list --repo benabot/clisati --json name \
    --jq '.[] | select(.name == "P53_QUALIFICATION_SHA" or .name == "P53_QUALIFICATION_CAMPAIGN") | .name')
  [[ -z "$p53_active" ]] || { print -u2 "Autorisation déjà présente"; exit 1; }
  gh variable set P53_QUALIFICATION_CAMPAIGN --repo benabot/clisati --body pkg
  gh variable set P53_QUALIFICATION_SHA --repo benabot/clisati --body "$p53_sha"
  git push origin "${p53_sha}:refs/heads/build/p53-installation"
  gh run list --repo benabot/clisati --branch build/p53-installation --commit "$p53_sha" --event push \
    --json databaseId,workflowName,status,conclusion \
    --jq '.[] | select(.workflowName == "Installation qualification")'
)
```

Dès que le run apparaît, suivre son `databaseId` avec `gh run watch` puis
contrôler le détail des deux jobs et leurs limites. Retirer l’autorisation
après les deux jobs, même en cas d’échec, ou immédiatement si le push
n’a pas abouti. La dernière commande doit rester sans sortie.

```zsh
gh variable delete P53_QUALIFICATION_SHA --repo benabot/clisati
gh variable delete P53_QUALIFICATION_CAMPAIGN --repo benabot/clisati
gh variable list --repo benabot/clisati --json name \
  --jq '.[] | select(.name == "P53_QUALIFICATION_SHA" or .name == "P53_QUALIFICATION_CAMPAIGN") | .name'
```

Le 14 décembre, les deux ZIP ont été relus en flux depuis GitHub. Les SHA
sources des runs et les SHA-256 recalculés correspondent au tableau.
Le ZIP Apple expire le **15 décembre 2026 à 17:56:13 UTC**
(18 h 56 min 13 s à Paris) et celui du Snapshot le
**20 décembre à 19:52:30 UTC**. Après expiration, la campagne
s’arrête. Avec autorisation distincte, transférer depuis la copie de
qualification les cinq fichiers Apple inchangés par un canal privé
temporaire à accès limité aux runners, avec suppression après la campagne.
Épingler séparément le digest du nouveau transport, revérifier le manifeste,
les empreintes originales, les attestations individuelles et leur invocation,
les signatures, les tickets et le payload sur chaque runner. Seul le ZIP
original peut satisfaire son empreinte d’origine. Prévoir une adaptation
revue du téléchargement avant cette reprise. Aucune republication automatique.

<a id="p53b5-tap"></a>

## P5.3b.5 — Taps Homebrew de Clisati

| Canal | Dépôt | Tap et fichier | Installation future |
| --- | --- | --- | --- |
| Stable | `benabot/homebrew-tap` | `benabot/tap`, `Casks/clisati.rb` | `brew install --cask benabot/tap/clisati` |
| Candidate | `benabot/homebrew-clisati-rc` | `benabot/clisati-rc`, `Casks/clisati-rc.rb` | `brew install --cask benabot/clisati-rc/clisati-rc` |
| Recette | Git local | `benabot/clisati-test`, `Casks/clisati-test.rb` | [Archives `file://` et révision de recette](#recette-homebrew-locale-reproductible) |

<a id="p53-cloture-preparation"></a>

### Clôture de la préparation sur dev

Le périmètre de préparation P5.3 est définitivement intégré sur `dev` à
`1f313182bcef60f8744b387d2271d1810e31e091`. Les preuves du 14 décembre 2026
couvrent la CI (4/4 après relance du runner macOS ARM64), Snapshot (6/6,
dont l’attestation de ses quatre archives) et le workflow Apple ignoré
conformément à sa politique. La branche distante `build/p53-installation`
a été supprimée.
[CI](https://github.com/benabot/clisati/actions/runs/49301610079) ·
[Snapshot](https://github.com/benabot/clisati/actions/runs/49301610073) ·
[Apple](https://github.com/benabot/clisati/actions/runs/49301609962).

Le tap stable public est initialisé sur `main` à
`d52ff4f12fbf54918de2b8d0a303d9564f831f9f`, avec checkout local
`/Users/benoitabot/Sites/homebrew-tap` et topics `cli`, `clisati`,
`homebrew`, `homebrew-cask`, `homebrew-tap`. Le ruleset actif `Protect main`
(29484534) interdit la suppression et les force push et exige un historique
linéaire. Les pushs directs en fast-forward restent possibles. Le ruleset
ne comporte aucune dérogation et n’impose aucune PR ni vérification CI.
Le dépôt contient le squelette initial, avec un premier Cask prévu en P6.6.
La création du tap candidat relève de la campagne candidate.
[Tap stable](https://github.com/benabot/homebrew-tap) ·
[Ruleset](https://github.com/benabot/homebrew-tap/rules/29484534).

### Initialiser les dépôts

Le [squelette stable](homebrew-tap/) contient la documentation publique,
la licence MIT et `Casks/.gitkeep`. Le mode `stable` documente la procédure
d’initialisation déjà exécutée. Depuis la racine de Clisati, utiliser
`mode=rc` dans Bash pour la création ultérieure du candidat après
autorisation explicite.
Vérifier le commit local avant de publier le dépôt sans Cask.
Garder l’annonce d’indisponibilité dans
le README stable jusqu’au premier Cask.

````bash
mode=stable
(
  set -euo pipefail
  root=$(git rev-parse --show-toplevel)
  work=$(mktemp -d "${TMPDIR:-/tmp}/clisati-tap.XXXXXXXX")
  case "$mode" in
    stable)
      tap="$work/homebrew-tap"
      mkdir "$tap"
      cp -R "$root/docs/homebrew-tap/." "$tap/"
      ;;
    rc)
      tap="$work/homebrew-clisati-rc"
      mkdir -p "$tap/Casks"
      cp "$root/docs/homebrew-tap/LICENSE" "$tap/LICENSE"
      touch "$tap/Casks/.gitkeep"
      cat > "$tap/README.md" <<'EOF'
# Clisati release candidate tap

This tap is for qualification of [Clisati release candidates](https://github.com/benabot/clisati/releases).
After the candidate Cask is published, install it with:

```sh
brew install --cask benabot/clisati-rc/clisati-rc
```

Stable releases use `benabot/tap`. Report issues in the
[Clisati source repository](https://github.com/benabot/clisati/issues).
EOF
      ;;
    *) exit 1 ;;
  esac
  git -C "$tap" init -b main
  git -C "$tap" add README.md LICENSE Casks/.gitkeep
  git -C "$tap" diff --cached --check
  git -C "$tap" commit -m "docs: initialize the Clisati Homebrew tap"
  printf 'Tap checkout: %s\n' "$tap"
)
````

Après revue, conserver dans `tap` le chemin absolu affiché ci-dessus,
puis exécuter ces commandes avec l’autorisation du mainteneur.

```bash
gh repo create "benabot/$(basename "$tap")" --public --source "$tap" --remote origin &&
  git -C "$tap" push -u origin main
```

Si la création réussit et que le premier push échoue, vérifier l’URL
d’`origin` et reprendre uniquement le push du commit d’initialisation.

Dans chaque tap, réserver les écritures au mainteneur ou à une identité
expressément déléguée. Protéger `main` contre la suppression et les
force push, exiger un historique linéaire et permettre au mainteneur les
pushs directs en fast-forward. Consigner la revue avec le relevé de
release. Une future automatisation utilisera une identité distincte
limitée au droit d’écriture du contenu dans le seul dépôt destination.
La construction et la vérification restent en lecture seule. Aucun
secret dans les fichiers ou l’historique des taps.
[Création d’un dépôt avec gh](https://cli.github.com/manual/gh_repo_create) ·
[Branches protégées GitHub](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches).

### Vérifier la release et générer un seul Cask

Pour la candidate, utiliser le tag exact d’une GitHub Pre-release
publiée et une autorisation distincte `homebrew-rc`. Pour la première
stable, utiliser `v1.0.0` après acceptation de la candidate, une GitHub
Release stable publiée et une autorisation distincte `homebrew-stable`.
Le garde vérifie dans ce dernier cas la concordance avec `origin/main`
fraîchement récupérée. Le canal `github` correspond à l’autorisation de
publier la release GitHub.

Relever dans le rapport de qualification le SHA compilé, la version Go
et le run ayant attesté les deux archives macOS définitives,
reconstituées après signature et notarisation, et les deux archives Linux
qualifiées pour le même tag et SHA. Comparer les digests et l’invocation
aux preuves de qualification finale, avec `clisati --version` relevé
sur chaque cible. Avant de répartir les fichiers par OS, vérifier
manuellement que les quatre archives et le manifeste attesté
`checksums.txt` proviennent de la même invocation de `release.yml`
approuvée et que les quatre sommes concordent.

Dans Bash, renseigner `channel`, `tag`, `sha` approuvé, `built_sha` issu des
artefacts qualifiés, `go_version` sans préfixe `go`, `apple_workflow=release.yml`,
`linux_workflow=release.yml`, et `approval` avec l’accord enregistré `<tag> <SHA complet> <canal>`.
Le téléchargement utilise les URL publiques sans identifiants GitHub.

```bash
(
  set -euo pipefail
  case "${channel:?}" in
    homebrew-rc) token=clisati-rc; prerelease=true ;;
    homebrew-stable) token=clisati; prerelease=false ;;
    *) exit 1 ;;
  esac
  work=$(mktemp -d "${TMPDIR:-/tmp}/clisati-cask.XXXXXXXX")
  repo=benabot/clisati
  ref="refs/tags/${tag:?}"
  src="$work/source"
  git clone --no-checkout --no-tags "https://github.com/$repo.git" "$src"
  git -C "$src" fetch --no-tags origin "$ref:$ref" refs/heads/main:refs/remotes/origin/main
  test "$(git -C "$src" rev-parse "$ref^{commit}")" = "${sha:?}"
  git -C "$src" checkout --detach "$ref"
  CLISATI_RELEASE_AUTHORIZATION="${approval:?}" \
    python3 -B "$src/.github/scripts/release_guard.py" --repo "$src" \
      --event workflow_dispatch --ref "$ref" --expected-sha "${sha:?}" \
      --built-sha "${built_sha:?}" --channel "$channel"

  test "$(gh release view "$tag" -R "$repo" --json tagName,isDraft,isPrerelease,publishedAt \
    --jq '[.tagName, .isDraft, .isPrerelease, (.publishedAt != null)] | @tsv')" \
    = "$(printf '%s\tfalse\t%s\ttrue' "$tag" "$prerelease")"
  base="https://github.com/$repo/releases/download/$tag"
  download() {
    curl --fail --silent --show-error --location --proto '=https' --proto-redir '=https' \
      --output "$2" "$base/$1"
  }
  download checksums.txt "$work/checksums.txt"
  mkdir "$work/darwin" "$work/linux"
  for os in darwin linux; do
    for arch in arm64 amd64; do
      name="clisati_${tag}_${os}_${arch}.tar.gz"
      download "$name" "$work/$os/$name"
      awk -v name="$name" '$2 == name' "$work/checksums.txt" >> "$work/$os/checksums.txt"
    done
  done
  python3 -B "$src/scripts/homebrew-cask.py" "$tag" "$sha" \
    --apple "$work/darwin" --ordinary "$work/linux" --go "${go_version:?}" \
    --apple-workflow "${apple_workflow:?}" --linux-workflow "${linux_workflow:?}" \
    --source-root "$src" > "$work/$token.rb"
  ruby -c "$work/$token.rb"
  printf 'Rendered Cask for review: %s\n' "$work/$token.rb"
)
```

`--event workflow_dispatch` sélectionne le mode manuel du garde. Avant
de copier le rendu, vérifier le token et les quatre stanzas OS/CPU.
Résoudre `v#{version}` en tag puis comparer chaque URL et empreinte aux
fichiers téléchargés et aux rapports de qualification. Le générateur
vérifie chaque SHA-256, le nom du sujet attesté, la ref du tag, le
workflow et le SHA signataires, les métadonnées Go et les notices. Un
manifeste incomplet, une attestation de snapshot au même SHA ou une
provenance divergente arrête la préparation.
[Vérification des attestations](https://cli.github.com/manual/gh_attestation_verify).

### Préparer et publier le commit du tap

Dans un checkout propre et à jour du seul tap cible, vérifier
`git remote get-url origin` et copier le fichier validé sous `Casks/`.
Utiliser `clisati-rc.rb` avec
`benabot/homebrew-clisati-rc` et `clisati.rb` avec
`benabot/homebrew-tap`. À la première publication du Cask, retirer
`Casks/.gitkeep`. Actualiser le README du tap stable à sa première
publication. Vérifier `git diff --cached --check` et examiner
`git diff --cached` avant le commit local. Soumettre au mainteneur le
SHA du commit du tap, le tag Clisati et son SHA, les quatre empreintes et
le relevé des provenances.

Avant le push autorisé, relancer le garde après avoir rafraîchi les
refs distantes comme ci-dessus. Vérifier que les fichiers publiés sont
toujours ceux validés. Depuis le checkout du tap correspondant,
publier le commit approuvé avec `git push origin HEAD:refs/heads/main`
en fast-forward. Vérifier sa présence sur la branche distante. Les
Casks publics emploient des SHA-256 par cible et des URL de tag exactes.
Les URL `latest`, `file://`, `sha256 :no_check` et les scripts distants
sont exclus des Casks publics.

### Qualifier depuis le tap public

Utiliser un Homebrew de test sur chaque cible native avec un préfixe
propre ou disponible. Renseigner `tap_name` et `qualified_cask` pour le
seul canal testé selon le tableau. Si le tap est déjà installé,
actualiser sa copie avant le contrôle.

```bash
(
  set -euo pipefail
  export HOMEBREW_NO_SUDO=1
  brew tap "$tap_name"
  brew trust --cask "$qualified_cask"
  brew fetch --cask --force "$qualified_cask"
  brew install --cask "$qualified_cask"
  "$(brew --prefix)/bin/clisati" --version
  brew uninstall --cask "$qualified_cask"
)
```

Vérifier la confiance du seul Cask avec `brew trust`. Comparer la version
et le SHA affichés au tag qualifié, vérifier une première exécution, les
notices dans le Caskroom et le retrait du lien et du Caskroom. Sur macOS,
consigner le premier lancement avec Gatekeeper et la quarantaine
normale, ainsi que la version système testée. Vérifier aussi
`brew upgrade --cask "$qualified_cask"` lorsqu’une version précédente du
même canal existe. Conserver un relevé par cible pour la candidate puis
pour la stable distribuée. [Manuel brew](https://docs.brew.sh/Manpage) ·
[Confiance ciblée](https://docs.brew.sh/Tap-Trust) ·
[Cask Cookbook](https://docs.brew.sh/Cask-Cookbook).

### Reprendre après un échec partiel

Conserver les tags et les fichiers déjà publiés. Comparer l’état GitHub
Releases et celui du tap à l’accord et au relevé. Après un échec de
téléchargement ou de push, reprendre au dernier contrôle des quatre
fichiers et du tag. Si le commit approuvé est déjà distant, poursuivre la
qualification. Si `main` du tap a avancé, préparer et faire valider un
nouveau commit en fast-forward. Un Cask défectueux peut être corrigé ou
retiré par un nouveau commit du tap, avec une trace de l’incident.

Appliquer la [reprise de la chaîne de release](#release-pipeline-recovery)
si l’échec concerne les fichiers GitHub Releases.

<a id="p54-debian"></a>

## P5.4 — Construction et qualification des paquets Debian

Clisati prépare deux paquets binaires pour installation depuis un fichier
local, `arm64` et `amd64`. La recette part des archives GoReleaser du
[Snapshot 49301610073](https://github.com/benabot/clisati/actions/runs/49301610073)
sur `refs/heads/dev`, commit `1f313182bcef60f8744b387d2271d1810e31e091`.
L’artefact `clisati-snapshot-1` (ID `16759987785`) a pour SHA-256
`b75978fbe44a272274cfaad1d0f70c1e9ce2b977b42754eb7a47ab8395e39f4e`.
Son expiration est fixée au 21 décembre 2026 à 13 h 51 UTC.

Le constructeur épingle le ZIP, contrôle les quatre entrées de
`checksums.txt` et vérifie les attestations des archives Linux
sélectionnées. La signature doit lier le nom et le SHA-256 de chaque
archive au dépôt `benabot/clisati` (ID `1261857314`), au commit source
et signataire, au workflow `.github/workflows/snapshot.yml` et au
[run source, tentative 1](https://github.com/benabot/clisati/actions/runs/49301610073/attempts/1).
L’attestation `81022119` couvre les quatre sujets. Chaque archive
Linux a été vérifiée individuellement avec son nom et son empreinte.
Le contrôle exclut les runners auto-hébergés. L’extraction vérifie les
fichiers attendus, les documents au SHA source, les ELF statiques et les
métadonnées Go 1.27.5 (`CGO_ENABLED=0`, `-trimpath`, révision Git propre,
`GOARM64=v8.0` ou `GOAMD64=v1` et 23 versions de modules couvertes par les notices).
[Attestation du Snapshot](https://github.com/benabot/clisati/attestations/81022119).

| Architecture | SHA-256 de l’archive Linux attestée | SHA-256 de `clisati` |
| --- | --- | --- |
| ARM64 | `7679a0737755fdfa402ec6ea4b4c2acae5875b174f5b4a4a87df8e5857671f4d` | `178e26f739f2a4270e29bf5407a9f46aecf724bb2a6b99cd7d2e20bd6e6a6b03` |
| AMD64 | `6d789e10d90703fe35c2cacf6e1cd4eb080da60060cc863c85e47bf8a4865bde` | `2831dc5c8f77b9a5c262cec951f51f92633ca652810cf8054910b319668c1e25` |

### Construction et contenu

Depuis la racine du dépôt, avec Python 3, `gh`, Go 1.27.5 et nFPM 2.49.2,
exécuter le bloc ci-dessous. Le checkout fourni par `--source-root` doit
contenir l’objet Git de référence. Omettre `--arch` construit les deux
architectures. La commande `build` peut aussi utiliser le ZIP et les
bundles JSONL conservés dans un nouveau répertoire de travail après
expiration de l’artefact, avec les mêmes vérifications.

```zsh
mkdir -p dist
p54_work=$(mktemp -d "$PWD/dist/p54-debian.XXXXXXXX")
python3 -B .github/scripts/debian_package.py fetch "$p54_work" &&
  GOTOOLCHAIN=local python3 -B .github/scripts/debian_package.py build "$p54_work"
```

Le fichier [nfpm.yaml](../packaging/debian/nfpm.yaml) fixe les métadonnées.
`SOURCE_DATE_EPOCH` provient du commit de référence. Le constructeur
transfère les octets de l’exécutable vérifié sans compilation ni réécriture.
Les sorties se trouvent dans `$p54_work/packages` avec leurs références
`payload-arm64` et `payload-amd64`. Le workflow Snapshot conserve ses
quatre archives habituelles. La publication des `.deb` de release
constitue une étape ultérieure.

Les paquets `clisati` ont pour section `utils`, priorité `optional`,
mainteneur `Benoît Abot <benoitabot@yahoo.fr>`, page d’accueil
`https://github.com/benabot/clisati` et une description anglaise de
l’entraînement bilingue. Le champ `Installed-Size` calculé par nFPM vaut
6 676 Kio sur ARM64 et 7 024 Kio sur AMD64. L’exécutable statique
`/usr/bin/clisati` est à `0755`. Les fichiers `copyright`, `LICENSE`,
`THIRD_PARTY_NOTICES.md` et `README.md` sont à `0644` dans
`/usr/share/doc/clisati/`. Les répertoires sont à `0755` et le payload
appartient à `root:root`. Le fichier `copyright` est autonome, avec
l’origine du code et les textes intégraux. Les deux originaux juridiques
sont également conservés à l’identique pour permettre leur comparaison
avec l’archive attestée. Le paquet et son seul `preinst` s’appuient sur
le système Debian de base. Le contrôle n’ajoute aucune relation de
dépendance, de remplacement ou de conflit.

| Version dpkg de recette | SHA-256 du paquet ARM64 | SHA-256 du paquet AMD64 |
| --- | --- | --- |
| `1.0.0~p54.rc.1` | `e7e3b34f1e43b8df6524698e05430b059be5d9da915406d2e20f1e3bc679a2aa` | `c38bf6161a3f4276a8dad88c6932b4e445d4c40bd961f9f8fc0fabfa67706209` |
| `1.0.0~p54.stable` | `2e3335966536fe10a655dc407288f0c83b82425367b742c1daa980d69d7a776f` | `195f56d13a76ecf7ca082462755becbdc1f774b8881117a21b191930cfa56b2b` |
| `1.0.1~p54.rc.1` | `0777d0f9fb586a1a85dee80a794987d490cc59a66e284433d024ded85622cdb6` | `c6d409f2878c6e1e94c1c2bdd8c73fbace8e0ec026c27dd0ae782e8b861e0640` |
| `1.0.1~p54.stable` | `92cbf83c7afab7b2cd82519dc4d4461ad5a1c8b35a7d2aeb71fe62a419776777` | `41c5e4b22294b1e96af946fe5ce953b20970f058fb389fade818f8214961534b` |

### Versions, installation et retrait

`version_schema: none` transmet la version Debian complète à nFPM 2.49.2.
Le champ de contrôle conserve la chaîne exacte. Conventions de release
prévues sans epoch ni révision Debian, `v1.0.0-rc.1` devient
`1.0.0~rc.1` et `v1.0.0` devient `1.0.0`. Sur Debian, les comparaisons
ont établi `1.0.0~rc.1 < 1.0.0 < 1.0.1~rc.1 < 1.0.1`, ainsi que l’ordre
des quatre versions `~p54` du tableau. Chacune de ces recettes affiche
`0.0.0-snapshot.1f313182bcef60f8744b387d2271d1810e31e091` et le SHA
source quand on lance le binaire avec `--version`.

```sh
deb=./clisati_1.0.0~p54.rc.1_arm64.deb
dpkg-deb --info "$deb"
dpkg-deb --contents "$deb"
sudo apt install "$deb"
# L’installation directe équivalente utilise sudo dpkg -i "$deb".
/usr/bin/clisati --version
sudo apt remove clisati
sudo apt purge clisati
```

La recette utilise `apt-get` dans un espace réseau isolé. APT acquiert
ainsi le fichier local et le relevé indique zéro octet à télécharger.
Sous APT 3.0.4, `--no-download` a empêché la réinstallation d’un
`.deb` local avec une erreur de chemin interne, même avec un argument
absolu. Le confinement réseau permet de tester l’installation locale
avec le comportement normal d’acquisition d’APT.

Dans une base isolée, dpkg a remplacé un fichier étranger non enregistré
et a protégé un chemin appartenant à un autre paquet. Le
[`preinst`](../packaging/debian/preinst) couvre la première situation
en refusant les destinations existantes absentes de la liste de fichiers
de Clisati, ainsi que les liens symboliques, les types inattendus et les
diversions dpkg déclarées sur ces destinations. Les montées de version,
réinstallations et rétrogradations gardent la gestion native de dpkg.
Ce contrôle lit les destinations du paquet et la base dpkg. Il n’installe
ni service, ni configuration, ni donnée utilisateur. Le retrait suit les
fichiers enregistrés par dpkg et préserve le stockage XDG.

[Documentation nFPM](https://nfpm.goreleaser.com/docs/) ·
[Configuration nFPM](https://nfpm.goreleaser.com/docs/configuration/) ·
[Code Debian de nFPM 2.49.2](https://github.com/goreleaser/nfpm/blob/v2.49.2/deb/deb.go) ·
[Debian Policy](https://www.debian.org/doc/debian-policy/) ·
[Métadonnées et versions](https://www.debian.org/doc/debian-policy/ch-controlfields.html) ·
[Documentation et copyright](https://www.debian.org/doc/debian-policy/ch-docs.html) ·
[Manuel apt-get sur Trixie](https://manpages.debian.org/trixie/apt/apt-get.8.en.html).

<a id="p54-activation-amd64"></a>

### Procédure utilisée pour l’activation ponctuelle AMD64

La campagne `deb` du [workflow existant](../.github/workflows/installation-qualification.yml)
reconstruit et inspecte les quatre recettes AMD64, puis exécute les
collisions, le cycle dpkg/APT, les vérifications XDG et le test hors ligne
sur Ubuntu 24.04 AMD64 natif. Elle cible le premier push autorisé de
`build/p54-debian`, utilise les actions épinglées et le jeton éphémère
GitHub à droits de lecture pour récupérer le snapshot et ses preuves.
Le nFPM Linux téléchargé est épinglé par version et SHA-256. La
coexistence des trois canaux a sa recette sur la VM Debian ARM64.

Après revue et commit du lot sur la branche prévue, activer les deux
variables avant le premier push du SHA exact. Le bloc est compatible Zsh.

```zsh
test "$(git branch --show-current)" = build/p54-debian &&
  p54_sha=$(git rev-parse --verify HEAD) &&
  gh variable set P54_QUALIFICATION_CAMPAIGN -R benabot/clisati --body deb &&
  gh variable set P54_QUALIFICATION_SHA -R benabot/clisati --body "$p54_sha" &&
  git push origin HEAD:refs/heads/build/p54-debian
```

Consulter le run associé au SHA et retirer les variables temporaires
après la fin du job. Une relance Actions augmente le numéro de tentative
et laisse ce job ignoré.
Si le ZIP a expiré avant l’activation, une référence de campagne revue
ou un transfert autorisé du ZIP épinglé et de la preuve est nécessaire.

```zsh
gh run list -R benabot/clisati --workflow installation-qualification.yml \
  --branch build/p54-debian --commit "$p54_sha"
gh variable delete P54_QUALIFICATION_SHA -R benabot/clisati
gh variable delete P54_QUALIFICATION_CAMPAIGN -R benabot/clisati
unset p54_sha
```

[Résultats natifs et limites](COMPATIBILITY.md#p54-debian-native).

<a id="p54-cloture-native"></a>

### Clôture technique de la préparation

Le 14 décembre 2026, le premier push autorisé de `build/p54-debian`
à `8888829aa182f93ec88b09aa5e9a23d22d09727d` a donné les résultats
suivants sur ce SHA exact.

| Vérification | Résultat |
| --- | --- |
| [CI 49333215922](https://github.com/benabot/clisati/actions/runs/49333215922) | 4/4 jobs réussis. |
| [Snapshot 49333216026](https://github.com/benabot/clisati/actions/runs/49333216026) | 5/5 jobs obligatoires réussis. L’attestation du snapshot de ce run a été ignorée sur la branche de travail. |
| [Installation qualification 49333216324](https://github.com/benabot/clisati/actions/runs/49333216324) | Première tentative réussie. [Job Debian AMD64 151807820869](https://github.com/benabot/clisati/actions/runs/49333216324/job/151807820869) réussi. Les campagnes Homebrew et PKG ont été ignorées conformément à la politique. |

Le runner Ubuntu 24.04.5 LTS AMD64 a vérifié par SHA-256 l’archive
de nFPM 2.49.2 (`494554fc9105c0bcea5c5e8e6cb9b4ac155ff5b22f27501c9e9e8d8803ca1c15`),
puis a vérifié l’archive Linux AMD64 de l’artefact source `16759987785`
contre l’attestation `81022119` de `1f313182bcef60f8744b387d2271d1810e31e091`.
Les quatre `.deb` reconstruits sur le runner ont les mêmes SHA-256
que leurs équivalents AMD64 du tableau ci-dessus.

La recette Debian 13.8 Trixie ARM64 dans la VM UTM et la recette Ubuntu
sur GitHub Actions clôturent le périmètre de préparation. Le lot est
intégré dans `dev` à `6f40eb5`. Les paquets qualifiés portent des versions
de recette et contiennent les binaires du snapshot. La distribution
prévue se fait par fichiers directs, sans dépôt APT. Le
[workflow de release](#release-pipeline) intègre le constructeur.
La construction, l’attestation et la qualification des véritables paquets
du tag candidat restent à exécuter.
[Scénarios et limites par cible](COMPATIBILITY.md#p54-debian-native).

<a id="release-pipeline"></a>

## Chaîne de release P5.2

[Le workflow Release](../.github/workflows/release.yml) s’exécute sur un
tag `v*` protégé dans `benabot/clisati`. Le premier lancement se fait
au push du tag autorisé. Le lancement manuel sur le même tag est
disponible lorsque le workflow existe aussi sur la branche par défaut.
Le garde contrôle le nom et l’identifiant du dépôt, l’événement, la ref,
le workflow et son SHA. Il récupère le tag depuis le dépôt officiel, le
compare à l’objet Git local et exige que les deux désignent le checkout
propre. La stable exige aussi le sommet courant de `main`.
[Événements GitHub Actions](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#workflow_dispatch).

| Étape | Entrées et contrôles |
| --- | --- |
| Construction | Go 1.27.5 et GoReleaser 2.20.6 vérifié par SHA-256. Quatre archives du tag. Le SHA compilé provient de `vcs.revision`, vérifié sur les quatre binaires avec `vcs.modified=false`, l’architecture et les notices. |
| Linux | Exécution native, version et SHA, autonomie, shells et contrôles PTY sur ARM64 et AMD64. nFPM 2.49.2 encapsule ensuite ces binaires. Une seconde matrice vérifie octets et métadonnées des `.deb`, ordre des versions avec dpkg, refus de collision, installation, réinstallation et retrait sur runners Ubuntu 24.04 jetables. |
| macOS | Le job `sign` reprend le trousseau temporaire, la signature Developer ID et les deux soumissions Apple. Les jobs macOS ARM64 et Intel vérifient les signatures et tickets, le bordereau et la version du PKG, les métadonnées Go et l’exécution native hors ligne. Le ticket est agrafé au PKG. Pour une stable, les deux jobs exigent le titre XML unique `Clisati`. |
| Assemblage | Les jobs natifs doivent tous réussir. L’assemblage contrôle les SHA-256, l’identité des artefacts Actions et les empreintes des producteurs. Il contrôle aussi les deux exports sources servis par GitHub au tag, dont les notices, le module Go et l’exclusion de l’ancienne bannière WebP. |
| Attestation | Un job sans checkout télécharge le lot par ID, vérifie les SHA-256 puis atteste les octets finaux. Ses permissions supplémentaires sont `id-token: write` et `attestations: write`. |
| Publication | Le seul job doté de `contents: write` passe par l’environnement `github-release`. Il vérifie l’autorisation puis la tentative signalée par le job d’attestation, le tag, le SHA, le workflow, l’identifiant du dépôt, les noms et les empreintes. Pour une stable, les attestations doivent lier le jeu complet des huit sujets. Il crée ou reprend un brouillon et vérifie l’inventaire et les digests rapportés par GitHub avant de le rendre public. |

Les transferts Actions utilisent les IDs d’artefacts du même run et le
contrôle de digest du téléchargement. L’artefact `qualified-release-<tentative>`
est conservé sept jours. Pour une RC, `release-assets/` contient les
quatre archives, les deux `.deb` directs et `checksums.txt`.
`qualification-only/` contient le PKG signé et notarisé.
Pour une stable, `release-assets/` contient en plus le
PKG universel, dont le SHA-256 figure dans `checksums.txt`.
`subjects.txt` lie dans les deux cas les huit sujets attestés,
dont le PKG et le manifeste public. Les exports sources de GitHub
s’ajoutent aux fichiers publiés par le workflow.
[Décision PKG](DECISIONS.md#decision-p5-pkg-stable).

| Identité | Candidate publiée | Stable prévue |
| --- | --- | --- |
| Tag, version affichée et noms des archives | `v1.0.0-rc.2` | `v1.0.0` |
| Champ `Version` du paquet Debian | `1.0.0~rc.2` | `1.0.0` |
| Fichier Debian ARM64, également décliné en `amd64` | `clisati_1.0.0-rc.2_arm64.deb` | `clisati_1.0.0_arm64.deb` |
| Version Installer du reçu `io.github.benabot.clisati` | `1.0.2`, produit de qualification | `1.0.999` |
| Version du Cask | `1.0.0-rc.2` dans `benabot/clisati-rc` | `1.0.0` dans `benabot/tap` |

La phase Installer `1…998` précède la stable `999` et la première
candidate du correctif suivant `1001`. Le nom de fichier Debian conserve
la graphie SemVer pour garantir le nom d’asset soumis à GitHub. Le tri de
dpkg s’applique au champ de contrôle `Version`.
[Nommage des assets GitHub](https://docs.github.com/en/rest/releases/assets#upload-a-release-asset).

<a id="p66c3"></a>

### P6.6c.3 — Distribution au 25 décembre 2026

**GO conditionnel pour préparer P6.6d.** [Matrice FD et exports du SHA](FINAL_AUDIT_REMEDIATION.md#p66c3).
Base intégrée par le mainteneur dans `dev` à
`5cb9c920af17ade13378b319e07a86e8733e8f28`.
Sur `qualify/p66c-go`, [CI #59](https://github.com/benabot/clisati/actions/runs/51813949753)
4/4 et [Snapshot #74](https://github.com/benabot/clisati/actions/runs/51813949697)
5/5 attendus. Sur `dev`, [Snapshot #75](https://github.com/benabot/clisati/actions/runs/51818674507)
6/6 à la [tentative 2](https://github.com/benabot/clisati/actions/runs/51818674507/attempts/2).

**Traçabilité.** [Tentative 1](https://github.com/benabot/clisati/actions/runs/51818674507/attempts/1),
construction et trois qualifications réussies, Darwin ARM64 annulé,
attestation ignorée. La reprise [Darwin ARM64](https://github.com/benabot/clisati/actions/runs/51818674507/job/160231238063)
et [l’attestation](https://github.com/benabot/clisati/actions/runs/51818674507/job/160231520551)
reprennent le même [artefact 17861482586](https://github.com/benabot/clisati/actions/runs/51818674507/artifacts/17861482586)
`clisati-snapshot-1`. Les quatre jobs natifs confirment version, témoins
TCP IPv4/IPv6 refusés et parcours hors ligne avec PATH vide.

ZIP téléchargé par ID et SHA-256 comparé à l’API Actions
`4c0d98498d209944c9c67768eb6a7fb1b21fb7971452803acfe783c7cd4f026f`.
Quatre archives `clisati_0.0.0-snapshot.<SHA>_<cible>.tar.gz` et
`checksums.txt` de SHA-256 `c718b47677d2f6fb41d2a5f90c2232cfc869299aced2abfda9400a8a3343a75f`.
Le manifeste Snapshot ne fait pas partie des sujets attestés.

| Cible | SHA-256 recalculé et attesté |
| --- | --- |
| `darwin_amd64` | `c6d17d9b9fb1bd45444a114a34c289ecabf95b7f6ead3e0b3615cf665fe9c811` |
| `darwin_arm64` | `0c55c9090a508b4821571afff4e4ae578cac7dc41725f86863459100224ec944` |
| `linux_amd64` | `af5a120085df60d714a379ef54060496c5744fe4d75722078bfad6b8b749aa12` |
| `linux_arm64` | `ea8e6a81a931c4f8b353d5c7867e1a36c71f5efa8b97142afadecb4d92db4742` |

Sur macOS 27.3 ARM64, `snapshot.py` valide les quatre sommes, inventaires,
permissions, documents, Mach-O Darwin et ELF statiques Linux, Go 1.27.5, cibles,
CGO désactivé, trimpath, révision propre et 23 modules. Exécution locale
du seul binaire Darwin ARM64 extrait. Avec gh 2.108.0, quatre succès de
`gh attestation verify` contraint à `benabot/clisati`,
`.github/workflows/snapshot.yml`, `refs/heads/dev` et au SHA source.
Chaque résultat donne exactement les quatre noms et digests ci-dessus,
la même invocation de tentative 2 dans le certificat et la provenance et
le même [index Rekor 4584886500](https://search.sigstore.dev?logIndex=4584886500).
[Attestation GitHub 86849121](https://github.com/benabot/clisati/attestations/86849121).

**Différentiel depuis la [RC2 publique](#qualification-publique-rc2).**
GoReleaser, Snapshot, paquets Debian directs et générateur Homebrew
inchangés. Conserver les recettes natives RC2 dans leurs limites,
y compris Ubuntu ARM64/AMD64, Debian ARM64, Cask sur quatre cibles,
UTM ARM64 et APFS Intel. Les adaptations de la qualification
d’installation isolent notamment la référence PKG RC2. Aucun cycle
natif stable déduit de ces résultats. [Réserves P5](DECISIONS.md#decision-cloture-p5).

- **Go.** Installation distante du SHA dans un GOBIN temporaire via
  proxy et sommes publics, Go 1.27.5 macOS ARM64. `go version -m`
  confirme la pseudo-version FD-02 et
  `h1:BkjKbRSbro2uPWeyD0xwIXfZHRz3+98NZaCClw/9Ops=`.
  `--version` donne cette pseudo-version et `SHA unknown`, admis sur ce canal.
- **Homebrew.** Nouveau contrôle cryptographique de `checksums.txt` RC2
  (`5bcc5c3b25a44d83e6318d8f25df11f3827f243eb1f66b94947a0faac567fa5f`),
  run `49511843367`, tentative 1. Les sept digests publics de l’API
  concordent avec les huit sujets après exclusion du PKG de qualification.
  Les quatre sommes des archives correspondent au [Cask RC](https://github.com/benabot/homebrew-clisati-rc/blob/e4563859fd873a49489337dd2d5fd67d7b2b440c/Casks/clisati-rc.rb).
  Octets publics déjà vérifiés en RC2. Aucun Cask dans le
  [tap stable](https://github.com/benabot/homebrew-tap/tree/d52ff4f12fbf54918de2b8d0a303d9564f831f9f/Casks).
- **Release.** `apple-package.sh` ajoute le titre stable contrôlé par
  `apple_ci.py`. Garde, reçu et payload conservés. `release_ci.py`
  intègre le PKG stable au manifeste des sept binaires, conserve le PKG
  RC séparé et produit huit sujets dans les deux cas. `release.yml`
  transmet la tentative d’attestation à `release_publish.py`, qui exige
  en stable l’ensemble exact pour chaque vérification, avec workflow,
  tag, SHA et invocation. Contrôle de la pointe de `main` et de
  l’autorisation par canal. Succès d’actionlint sur les quatre workflows
  Snapshot, Apple, installation et Release et des neuf tests
  `TagContextTests` et `ReleaseAssetsTests` (publication simulée).

**Avant promotion**, résoudre le [suivi FD-02](../TODO.md#p51-banniere-webp),
qualifier le SHA définitif, ses neuf contrôles, son Snapshot intégré et
ses exports. Toute nouvelle révision exige une nouvelle vérification.
Suivre ensuite la campagne ci-dessous sur accord explicite. Avant
`github-release`, vérifier les huit sujets de la tentative approuvée,
les signatures Developer ID Application et Installer, la notarisation,
le ticket du PKG et la [recette en VM](#verification-pkg-stable).
Après publication, rapprocher les huit digests et effectuer les
[recettes publiques](#qualification-des-canaux-publics) au tag stable,
montée de version si applicable et retrait avec préservation des données.
Avant génération du Cask, exiger les quatre archives et le manifeste
de cette même invocation attestée, vérifier les octets et les sommes,
puis comparer au rendu avant accord séparé `homebrew-stable`.

### Campagne ordinaire et préparation par le mainteneur

1. Après revue et commit, pousser une fois la branche du lot en cours.
   Attendre les neuf contrôles CI et Snapshot sur ce SHA. Le workflow
   Release n’est pas déclenché. Pour l’intégration ordinaire dans `dev`,
   appliquer la [procédure protégée](../AGENTS.md#integration-protegee)
   et vérifier le Snapshot et son attestation sur le même SHA.
2. Après l’audit différentiel indépendant et l’autorisation de la
   candidate, confirmer le SHA de `dev` ou de la branche de stabilisation
   autorisée. Vérifier le [suivi technique FD-02](../TODO.md#p51-banniere-webp)
   avant diffusion.
3. Dans **Settings → Environments**, préparer `github-release` avec
   les approbateurs prévus et une règle **Selected branches and tags**
   limitée au **tag exact** de la campagne. Désactiver le contournement
   des approbations par les administrateurs. Conserver une approbation
   distincte de celle d’Apple. Avec un seul mainteneur, une règle
   anti-auto-approbation nécessite un deuxième approbateur.
4. Dans `apple-signing`, conserver la protection et la règle pour
   `dev`. Ajouter temporairement une règle **Tag** pour le tag exact,
   sur autorisation. Après l’intégration et ses contrôles, reprendre
   la [préparation et le nettoyage des cinq secrets Apple](#p523b-mainteneur).
   Pour ce run de tag, établir `APPLE_SIGNING_MODE=sign` et
   `APPLE_SIGNING_APPROVED_SHA` au niveau dépôt, puis
   `APPLE_SIGNING_CONFIRMED_SHA` dans l’environnement, tous deux liés
   au SHA validé. La protection de `apple-signing` reste obligatoire.
5. Le mainteneur crée puis pousse le tag autorisé sur le SHA exact.
   Il approuve le job Apple du bon run et retire ses secrets et
   autorisations dès la fin du job protégé, même en cas d’échec.
   La qualification macOS et l’attestation utilisent ensuite le même
   artefact signé. Vérifier les résultats des deux matrices natives,
   le récapitulatif des SHA-256 et l’attestation avant d’approuver la
   publication.
6. Pour la candidate, configurer dans `github-release` le secret
   `CLISATI_RELEASE_AUTHORIZATION` sous la forme
   `<tag exact> <SHA complet> github`. Garder ce secret uniquement dans
   l’environnement `github-release`. Approuver ensuite le job
   `publish` du run exact. Le résultat attendu est une GitHub
   **Pre-release** avec les sept fichiers annoncés et les deux exports sources de GitHub. Retirer le secret et
   les autorisations temporaires après le job, puis vérifier la release
   et sa provenance depuis son URL publique.
   [Environnements GitHub](https://docs.github.com/en/actions/reference/workflows-and-actions/deployments-and-environments).

Pour le push initial d’un tag autorisé, renseigner `tag` et le `sha`
complet de la décision. Vérifier `origin` et pousser cette seule ref.
La commande de création échoue si le tag existe déjà.

```bash
git remote get-url origin
git cat-file -e "${sha:?}^{commit}"
git tag -a "${tag:?}" "$sha" -m "Clisati $tag" &&
  git push origin "refs/tags/$tag:refs/tags/$tag"
```

Pour la stable, appliquer le [cycle v1](DECISIONS.md#cycle-v1) après
acceptation de la candidate et autorisation explicite. Le mainteneur
promeut le commit accepté dans `main` en P6.6, puis utilise le tag
`v1.0.0` et l’accord `v1.0.0 <SHA complet> github`. Le workflow
vérifie à nouveau le sommet distant de `main` avant la publication
et publie une GitHub Release stable marquée **Latest**.

<a id="p5-final-intel"></a>

### Dernier lot P5 et complément Installer Intel

Le mainteneur a réservé la branche `codex/p5-finalisation-pkg` au lot.
Le job `pkg_rc2_intel` est unique et sans matrice. Il exige le dépôt
officiel, le push non forcé du SHA autorisé, la tentative 1 et un
runner GitHub hébergé macOS 15 Intel natif. Il utilise le
[ZIP Release RC2 d’origine](https://github.com/benabot/clisati/actions/runs/49511843367/artifacts/16866060755),
dont GitHub donne l’expiration au **22 décembre 2026 à 09:58 UTC**.
Le job vérifie le ZIP, le PKG, l’attestation de la tentative 1, la
signature Installer, le ticket et Gatekeeper avant l’installation.
Les opérations privilégiées se limitent à l’image APFS privée. Le job
s’arrête si Installer ne propose pas cette image.

<a id="p5-rc2-intel-49609962281"></a>

#### Résultat Intel du 15 décembre 2026

La [tentative 1 du run 49609962281](https://github.com/benabot/clisati/actions/runs/49609962281/attempts/1)
portait sur `e9726512c367d953639a35cc6a7cba0b7a41d241`. Le
[job Intel](https://github.com/benabot/clisati/actions/runs/49609962281/job/152776234200)
a exécuté le véritable RC2 sous macOS 15.8.3 (24H241) sur APFS isolé.
Les trois scénarios ont réussi. L’attestation du run Release d’origine,
le SHA-256, la signature, le ticket et Gatekeeper ont été vérifiés.
Installer a posé le reçu `io.github.benabot.clisati` version `1.0.2`
et les trois fichiers attendus, avec comparaison du BOM. La tranche
`x86_64` installée a affiché `v1.0.0-rc.2` et le SHA
`6139de00920f6e5a03ba39ddb8b5d50b281993c3`. Le retrait ciblé s’est
terminé avec un inventaire de reçus vide sur l’image.

Le job global a échoué au nettoyage. Les trois appels non forcés à
`hdiutil detach` ont renvoyé `Resource busy` en quelques secondes.
Le code a préservé le DMG. Le journal n’identifie pas la cause de
l’occupation. Le [Snapshot du même SHA](https://github.com/benabot/clisati/actions/runs/49609962139)
a réussi. La [CI du même SHA](https://github.com/benabot/clisati/actions/runs/49609961864)
a échoué sur un incident indépendant. Le
[job Go macOS ARM64](https://github.com/benabot/clisati/actions/runs/49609961864/job/152776234792)
a été annulé avant toute étape car GitHub n’a pas attribué de runner
hébergé.

Le correctif APFS borne la reprise à sept essais non forcés et 60 secondes
d’attente cumulée. Avant chaque nouvel essai, il revérifie le fichier image
et l’identité du disque associé. Si `hdiutil` accepte le détachement, le
nettoyage attend la disparition de l’enregistrement et du point de montage,
puis vérifie l’identité du DMG avant de le supprimer. Un changement
d’identité, une erreur autre que l’occupation ou une occupation persistante
laisse le DMG en place et fait échouer le job.
[Manuel hdiutil(1)](https://man.freebsd.org/cgi/man.cgi?apropos=0&manpath=macOS+26.7&query=hdiutil&sektion=1).

Un essai local sans privilèges sur macOS 27.2.1 ARM64 a reproduit
l’occupation avec un processus de test dont le répertoire courant était
sur une image APFS jetable pendant dix secondes. Après quatre retours
`EBUSY` (code 16), le détachement normal et la suppression du DMG ont
réussi. Les 97 tests Python passent, dont les cas de persistance du
blocage ou du montage, de changement d’identité et d’erreur de
détachement hors occupation.

Le 15 décembre, la première tentative du correctif
`cd90738e4b583caff3bf1a001c55953f9a5ac36a` a réussi sur Intel sous
macOS 15.8.3 (24H241). Le journal confirme le reçu `1.0.2`, l’exécution
native x86_64 du véritable RC2 à `6139de0`, le retrait du payload et
du reçu, puis `OK detached and removed the private APFS image`.
Le contrôle final confirme l’absence de payload et de reçu sur le
volume de démarrage. Les variables de qualification temporaires
`P53_QUALIFICATION_SHA` et `P53_QUALIFICATION_CAMPAIGN` étaient
absentes lors du relevé de clôture.
[Job Intel du correctif](https://github.com/benabot/clisati/actions/runs/49614855051/job/152793847968).

<a id="cloture-p5"></a>

### Clôture définitive de P5, le 16 décembre 2026

Les **16 jobs attendus** ont réussi sur
`cd90738e4b583caff3bf1a001c55953f9a5ac36a`. Le mainteneur a validé
l’intégration de ce SHA dans `dev` et son Snapshot attesté.

| Ref | Run | Tentative validée | Jobs attendus et réussis |
| --- | --- | --- | --- |
| `codex/p5-finalisation-pkg` | [CI #45](https://github.com/benabot/clisati/actions/runs/49614855044/attempts/1) | 1 | 4 |
| `codex/p5-finalisation-pkg` | [Snapshot #48](https://github.com/benabot/clisati/actions/runs/49614855107/attempts/1) | 1 | 5 |
| `codex/p5-finalisation-pkg` | [Installation qualification #16](https://github.com/benabot/clisati/actions/runs/49614855051/attempts/1) | 1 | 1 |
| `dev` | [Snapshot #49](https://github.com/benabot/clisati/actions/runs/49616888447/attempts/3) | 3 | 6 |

L’attestation 82098405 identifie `snapshot.yml@refs/heads/dev`,
ce SHA, la tentative 3 et ses quatre archives Darwin et Linux
ARM64 et AMD64. Apple snapshot qualification a été ignoré sur
`dev`, conformément à la politique en vigueur.
[Attestation 82098405](https://github.com/benabot/clisati/attestations/82098405) ·
[Apple snapshot qualification](https://github.com/benabot/clisati/actions/runs/49616888258).

Le mainteneur a confirmé le retrait de la règle temporaire du tag
`v1.0.0-rc.2` dans `apple-signing`. Le relevé par l’API GitHub du
16 décembre ne retourne que la règle permanente de branche `dev`.
Le mainteneur accepte explicitement les réserves macOS documentées.
[Décision de clôture](DECISIONS.md#decision-cloture-p5) ·
[Limites de la recette](RECETTE-PKG.md#compléments-intel-rosetta-et-macos-13).

P6.1 démarre sur la RC2 qualifiée. En P6.6, l’approbation du lot stable
reste conditionnée à la vérification des octets de son véritable PKG.
[Démonstrations P6.1](../TODO.md#p61-demonstrations) ·
[Vérification du PKG stable](#verification-pkg-stable).

<a id="verification-pkg-stable"></a>

### Vérifier le véritable PKG stable avant approbation

En P6.6, après les jobs macOS natifs, `assemble` et `attest` réussis,
télécharger l’artefact `qualified-release-<tentative>` pendant que
`publish` attend l’approbation de `github-release`.
Relever le tag, le SHA, le run, l’ID de l’artefact et son digest, ainsi
que la tentative indiquée par le résumé du job `attest`. En cas de
reprise aval, le numéro du dernier essai du run peut différer de
cette tentative. Utiliser Bash et le checkout revu du même lot,
puis renseigner les cinq valeurs suivantes. Les deux commandes `gh api`
permettent de confronter les identifiants avant téléchargement.

```bash
tag=v1.0.0
read -r -p 'SHA complet autorisé : ' sha
read -r -p 'ID du run Release : ' run
read -r -p 'Tentative indiquée par attest : ' attempt
read -r -p 'ID de qualified-release : ' artifact
gh api "repos/benabot/clisati/actions/runs/$run" \
  --jq '{id, path, head_sha, head_branch, run_attempt}'
gh api "repos/benabot/clisati/actions/artifacts/$artifact" \
  --jq '{id, name, digest, expired, workflow_run}'
```

Attendre `release.yml`, le tag et SHA autorisés et un artefact
`qualified-release-<tentative d’assemblage>` non expiré du même run.
Télécharger et vérifier le ZIP, puis utiliser le même
contrôle d’inventaire et d’attestation que le job de publication :

```bash
(
  set -euo pipefail
  work="$(mktemp -d)"
  zip_sha="$(gh api "repos/benabot/clisati/actions/artifacts/$artifact" --jq .digest)"
  gh api "repos/benabot/clisati/actions/artifacts/$artifact/zip" > "$work/qualified.zip"
  printf '%s  %s\n' "${zip_sha#sha256:}" "$work/qualified.zip" | shasum -a 256 -c
  ditto -x -k "$work/qualified.zip" "$work/qualified"
  assets="$work/qualified/release-assets"
  PYTHONPATH="$PWD/.github/scripts" python3 -B - "$assets" "$tag" "$sha" "$run" "$attempt" <<'PY'
from pathlib import Path
import sys
from release_ci import asset_names, check_manifest, digest
from release_publish import verify_attestations

directory = Path(sys.argv[1])
tag, sha, run, attempt = sys.argv[2:]
expected = check_manifest(directory, asset_names(tag))
expected["checksums.txt"] = digest(directory / "checksums.txt")
verify_attestations(directory, expected, tag, sha, run, attempt)
print("OK huit fichiers publics et attestation de la tentative")
PY
  pkg="$assets/clisati_${tag}_darwin_universal.pkg"
  pkgutil --check-signature "$pkg"
  xcrun stapler validate "$pkg"
  spctl --assess --type install -vv "$pkg"
  pkgutil --expand-full "$pkg" "$work/expanded"
  test "$(xmllint --xpath 'string(/installer-gui-script/title)' "$work/expanded/Distribution")" = Clisati
  printf 'PKG stable vérifié : %s\n' "$pkg"
)
```

Relever le SHA-256 du PKG, puis utiliser cette copie exacte dans
la VM de recette pour confirmer le titre natif, le résumé d’Installer,
le reçu `1.0.999` et `clisati --version` au tag et SHA stables.
Approuver ensuite `publish` pour cette tentative, avec l’autorisation
du canal `github`. Après publication, confirmer les huit noms et
les digests publics contre l’inventaire vérifié. Si une reprise
change le lot ou relance l’attestation, relever de nouveau l’artefact,
sa provenance et la tentative avant approbation. Si le lot signé
doit être remplacé, suivre la [procédure de reprise](#release-pipeline-recovery).
[Revue des déploiements GitHub](https://docs.github.com/en/actions/how-tos/deploy/configure-and-manage-deployments/review-deployments).

### Qualification des canaux publics

Sur chacune des quatre cibles, télécharger les fichiers depuis le tag
publié, vérifier `checksums.txt` et les attestations de `release.yml`,
puis contrôler l’installation, la version, le SHA et un premier usage
hors ligne. Sur macOS, consigner le premier lancement avec Gatekeeper et
la quarantaine normale, ainsi que l’OS. Sur Linux, vérifier les deux
paquets publics, l’installation et la désinstallation et, lorsqu’une
version précédente existe, la montée de version. Compléter la preuve
sur Debian ARM64 en plus des runners Ubuntu.

Le module Go reste `github.com/benabot/clisati`. Dans un environnement
isolé, résoudre puis installer
`github.com/benabot/clisati/cmd/clisati@v1.0.0-rc.2` pour la RC2, avec le proxy et
les sommes Go publics. Comparer le module, sa version, son origine
au SHA attendu et les métadonnées du binaire via `go version -m`.
Le binaire obtenu par le proxy peut afficher `SHA unknown` si Go ne
dispose pas de `vcs.revision`. Le tag Git public devient accessible
au canal Go dès son push. Réserver ce push à la campagne autorisée.
[Installation Go par version](https://go.dev/ref/mod#go-install).

Produire le [Cask à partir des quatre archives attestées](#p53b5-tap)
avec `release.yml` pour les deux OS. Le canal candidat utilise
`benabot/clisati-rc` et une autorisation `homebrew-rc` distincte.
Le Cask stable utilise `benabot/tap` et une autorisation
`homebrew-stable` après publication stable. La création du tap
candidat et l’écriture dans les taps restent des opérations du
mainteneur. Avant d’ouvrir le canal PKG, qualifier le véritable paquet
signé sur un volume de démarrage macOS propre et documenter les
[réserves P5.3b](#p53b-recette).

<a id="qualification-publique-rc2"></a>

#### Résultats de v1.0.0-rc.2, 15 décembre 2026

Les sept fichiers ont été téléchargés par leurs URL publiques sans
identifiants. Leurs tailles et SHA-256 concordent avec les données
de GitHub. Les six artefacts binaires concordent avec `checksums.txt`.
Les sept fichiers sont identiques aux entrées correspondantes du ZIP
qualifié `16866060755`, dont le digest a été revérifié auprès de GitHub.
L’attestation commune couvre aussi le PKG conservé hors dépôt. Les huit
sujets proviennent de `release.yml` pour `refs/tags/v1.0.0-rc.2` au
SHA `6139de00920f6e5a03ba39ddb8b5d50b281993c3`, dans la tentative 1
du run Release (12/12 jobs).
[Prérelease](https://github.com/benabot/clisati/releases/tag/v1.0.0-rc.2) ·
[Run Release](https://github.com/benabot/clisati/actions/runs/49511843367/attempts/1) ·
[Attestation](https://github.com/benabot/clisati/attestations/81532417).

| Canal | Qualification et limites |
| --- | --- |
| Archives GitHub | Exécution native des quatre cibles dans le run. Installation isolée et séance hors ligne depuis les octets publics sur macOS 27.2.1 ARM64 et Debian 13.8 ARM64 sur ext4. Le 15 décembre, le mainteneur a lancé l’exécutable de l’archive Darwin ARM64 téléchargée puis extraite avec Keka. L’attribut `com.apple.quarantine` était présent et la sortie était `clisati version v1.0.0-rc.2 (SHA 6139de00920f6e5a03ba39ddb8b5d50b281993c3)`. La propreté du système utilisé n’a pas été établie. |
| Paquets Debian directs | Cycle natif sur Ubuntu 24.04 dans le run pour ARM64 et AMD64. Installation, réinstallation et retrait APT du fichier public sur Debian 13.8 ARM64, avec séance hors ligne et progression synthétique préservée. La version Debian est `1.0.0~rc.2`. |
| Go et sources | `go install github.com/benabot/clisati/cmd/clisati@v1.0.0-rc.2` depuis le proxy et les sommes Go publics sur macOS et Debian ARM64, avec Go 1.27.5. Métadonnées du module, origine du tag au SHA attendu et recette hors ligne vérifiées. `--version` affiche `v1.0.0-rc.2 (SHA unknown)`. Build du checkout du tag et recette hors ligne réussis sur macOS ARM64. |
| Tap candidat | Cask publié sur autorisation distincte. Les quatre téléchargements et les cycles natifs du tap public sont qualifiés sur macOS et Linux, ARM64 et AMD64. La mise à niveau reste à vérifier lors de la prochaine publication du canal. [Détail des preuves](#publication-homebrew-rc2). |
| PKG macOS | Attestation, signature, notarisation et ticket vérifiés. Sous macOS 27.3 ARM64 dans UTM, installation CLI sur démarrage propre, reçu `1.0.2`, réinstallation, lancement, coexistence, collisions et retraits préservant les données validés. Installation graphique et lancement dans Terminal.app confirmés par le mainteneur. Cycle natif Intel validé sur APFS isolé. [Résultats UTM](RECETTE-PKG.md#resultats-utm-rc2) · [Preuves Intel](#p5-rc2-intel-49609962281). |

Le relevé des environnements GitHub confirme l’absence des secrets
temporaires, des variables d’activation et des déploiements en attente.
Le retrait de la règle temporaire du tag dans `apple-signing` est
confirmé à la clôture du 16 décembre. La signature des snapshots reste
inactive selon FD-05.
[Clôture P5](#cloture-p5) · [Remédiation](FINAL_AUDIT_REMEDIATION.md).

<a id="publication-homebrew-rc2"></a>

#### Publication du tap Homebrew RC2, 15 décembre 2026

L’autorisation `homebrew-rc` porte sur le tag `v1.0.0-rc.2` de Clisati,
au SHA `6139de00920f6e5a03ba39ddb8b5d50b281993c3`. Avant publication,
le garde, les octets publics, l’attestation commune des quatre archives
et du manifeste ont été revérifiés. Le Cask généré est identique à
celui servi publiquement au
[commit e456385](https://github.com/benabot/homebrew-clisati-rc/commit/e4563859fd873a49489337dd2d5fd67d7b2b440c).
Le [ruleset Protect main](https://github.com/benabot/homebrew-clisati-rc/rules/29575905)
est actif sans dérogation. Il interdit la suppression de `main` et les
force pushes et exige un historique linéaire.

```sh
brew install --cask benabot/clisati-rc/clisati-rc
```

Le tap public a été cloné dans des installations Homebrew 7.0.21 de
test séparées sur macOS 27.2.1 ARM64 et Debian 13.8 ARM64. La confiance
par Cask a été accordée. Le téléchargement, l’installation avec
contrôle du binaire et des notices, la première séance hors ligne et le
retrait ont réussi. L’attribut de quarantaine posé par Homebrew était
présent avant le lancement sur macOS. `brew fetch --all-platforms` a
validé les sommes des quatre cibles.

Le [run 49543462147, tentative 1](https://github.com/benabot/homebrew-clisati-rc/actions/runs/49543462147/attempts/1)
du tap, au commit `159b92e7a78d207fe8dd36e82ab00a2ab0d47a55`, a
réussi 2/2 jobs. Les journaux confirment l’installation depuis le Cask
public et son archive épinglée, la version et le SHA RC2, la première
séance hors ligne et le retrait préservant les données synthétiques.

| Cible | Système et Homebrew | Résultat |
| --- | --- | --- |
| `darwin_amd64` | macOS 15.8.3 Intel, Homebrew 7.0.19 | Cycle réussi avec quarantaine Homebrew avant le premier lancement. [Job 152538466695](https://github.com/benabot/homebrew-clisati-rc/actions/runs/49543462147/job/152538466695). |
| `linux_amd64` | Ubuntu 24.04.5 AMD64, Homebrew 7.0.17 | Cycle réussi. [Job 152538467307](https://github.com/benabot/homebrew-clisati-rc/actions/runs/49543462147/job/152538467307). |

La qualification publique RC2 est complète sur les quatre cibles.
La mise à niveau sera vérifiable lors de la prochaine publication du canal.

<a id="release-pipeline-recovery"></a>

### Reprise

- Avant publication, une divergence ou une qualification incomplète
  bloque le job. Pour un échec aval, relancer uniquement les jobs
  nécessaires dans le même run tant que les artefacts correspondants
  existent. Si le job d’attestation ne redémarre pas, le job de
  publication attend toujours l’invocation attestée par ce job.
  Comparer les IDs et empreintes. Le job de signature refuse
  les relances d’un run. Si une nouvelle signature devient nécessaire,
  appliquer la procédure Apple de nettoyage et demander une nouvelle
  autorisation. Quand le lancement manuel est disponible sur GitHub,
  lancer un nouveau run sur le même tag immuable. Pour la toute
  première RC, tant que la branche par défaut ne contient pas le
  workflow, prévoir une candidate suivante si le run signé ne peut
  être repris.
- Un brouillon existant doit porter le même run, le même SHA et le même
  manifeste. La reprise charge uniquement les assets manquants. Un
  asset absent, divergent ou en état incomplet bloque la publication.
  Si GitHub a renvoyé un résultat ambigu, inspecter d’abord le brouillon
  et la release. Le mainteneur peut retirer un asset incomplet du
  brouillon après diagnostic, avant relance. Éviter les modifications
  manuelles concurrentes.
- Si la release est publique, vérifier son inventaire et ses digests.
  En cas d’écart, consigner l’incident et préparer une nouvelle
  candidate ou un correctif stable. Conserver le tag et les assets
  publiés.
  [Releases immuables](https://docs.github.com/en/repositories/releasing-projects-on-github/about-immutable-releases).

### Vérifications locales du 14 décembre 2026

Actionlint, ShellCheck, `goreleaser check`, `git diff --check`,
92 tests Python des scripts GitHub et 15 tests du générateur de Cask
ont réussi. Un clone temporaire du SHA de départ a produit les quatre
archives pour chacun des tags de fixture `v1.0.0-rc.1` et `v1.0.0`.
Les binaires macOS ARM64 extraits ont affiché le tag et le SHA attendus.
Les quatre archives d’un snapshot ordinaire ont également été vérifiées.
nFPM a produit les quatre `.deb` de fixture. L’inspection a comparé
les champs de version et d’architecture, le garde `preinst` et les
octets des binaires incorporés. Deux PKG non signés de fixture ont
passé l’inspection du payload universel, du bordereau et de la
version du garde. La notarisation et la publication ont été exercées
via des doublures locales. Les runs privilégiés, le dpkg natif du
tag, les téléchargements publics et le test Installer sur macOS
propre restent à qualifier.
