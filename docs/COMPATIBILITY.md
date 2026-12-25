# Compatibilité de Clisati

Clisati est en développement prérelease. Résultats P5.1 du 11 décembre 2026,
sur `feat/p51-license-platforms`, base `4ba82ab`. Les preuves ci-dessous
portent sur des binaires locaux et ont été acceptées dans ce périmètre.
P5.1 est intégrée et publiée sur `dev` à `e6334c4` et `13a1019`.
Le mainteneur a accepté la qualification locale P5.1.1 le 11 décembre 2026
et a intégré et publié le lot sur `dev` à `cae098d`.
Le support officiel dépend de la qualification des artefacts candidats
et de leurs canaux de distribution.

## Go et binaires

Le module `github.com/benabot/clisati` déclare **Go 1.26.0**. Go maintient
les deux branches les plus récentes. **Go 1.26.12** et **Go 1.27.5**,
disponibles le 8 décembre 2026, sont les correctifs testés. La directive
`go` fixe le plancher. La campagne utilise le correctif maintenu de la
branche minimale, et le maximum déclaré par les dépendances est 1.23.0.
Le correctif initial exact 1.26.0 n’a pas été exécuté.
Les preuves avec Go 1.23.0 dans la transition Clisati sont historiques.
P5.2.1 retient Go 1.27.5 pour produire les snapshots. P5.2.2 utilise
1.26.12 et 1.27.5 en CI. Les planchers système restent à qualifier
sur des environnements correspondant à ces versions minimales.
[Politique et historique Go](https://go.dev/doc/devel/release) ·
[Versions téléchargeables](https://go.dev/dl/) ·
[Directive go](https://go.dev/ref/mod#go-mod-file-go).

| Cible envisagée | Résultat local avec Go 1.26.12 et 1.27.5 | Qualification restante |
| --- | --- | --- |
| macOS ARM64 | Build et exécution natifs sur macOS 27.2.1 Apple Silicon. Tests Go, CLI/TUI et capture sous PTY réussis. | Tester le plancher macOS retenu et les artefacts signés et installés. |
| macOS AMD64 | Compilation croisée et inspection Mach-O. | Exécution native sur Intel, incluant la qualification des artefacts et de l’installateur. |
| Linux ARM64 | Compilation croisée et inspection ELF. | Exécution native, CLI/TUI, capture et stockage sur un volume retenu pour le support. |
| Linux AMD64 | Compilation croisée et inspection ELF. | Exécution native, CLI/TUI, capture et stockage sur un volume retenu pour le support. |

FreeBSD, NetBSD, OpenBSD et DragonFly restent **expérimentaux**. Aucune
qualification BSD native n’a été réalisée pendant P5.1. Windows et les
autres cibles sont hors du périmètre initial.

Les huit binaires ont été construits avec `CGO_ENABLED=0`, `GOAMD64=v1`
pour x86-64 et `GOARM64=v8.0` pour ARM64, sans extension obligatoire
ajoutée au paramètre ARM64. `file`, `go version -m`, `otool` et
`llvm-readelf` ont confirmé le format, l’architecture et les paramètres
applicables. Les ELF Linux sont statiques, sans interpréteur ELF ni entrée
`DT_NEEDED`. Les Mach-O macOS chargent les bibliothèques système
`/usr/lib/libSystem.B.dylib` et `/usr/lib/libresolv.9.dylib` même avec
CGO désactivé. Le contrôle `-race` est une validation Go distincte des
builds de ces binaires. L’[inventaire P5.1.1](#p511-execution) détaille les
dépendances d’exécution.
[Niveaux CPU Go](https://go.dev/wiki/MinimumRequirements#architectures) ·
[Critères P5.1.1](#criteres-artefacts) · [Qualification Go P6.6c.2](#p66c2).

### Prérequis système et parcours

- **macOS.** Le plancher de Go 1.26 est Monterey 12 et celui de Go 1.27
  est Ventura 13. Les Mach-O inspectés déclarent respectivement `minos
  12.0` et `13.0` pour les deux architectures. Ces planchers n’ont pas
  fait l’objet d’une exécution locale.
  [Minimums Go](https://go.dev/wiki/MinimumRequirements#macos-ne-os-x-aka-darwin) ·
  [Go 1.26](https://go.dev/doc/go1.26#darwin) ·
  [Go 1.27](https://go.dev/doc/go1.27).
- **Linux.** Go indique un minimum générique de noyau 3.2. La première
  sauvegarde de Clisati exige en plus `renameat2(RENAME_NOREPLACE)` sur le
  volume qui reçoit les données. Le support amont commence à 3.15 pour
  ext4, 3.17 pour btrfs et tmpfs, et 4.0 pour XFS. Le noyau et le volume
  effectivement pris en charge restent à qualifier nativement avec la
  candidate. Une publication non disponible est signalée comme un refus.
  [Minimum Linux de Go](https://go.dev/wiki/MinimumRequirements#linux) ·
  [rename(2)](https://man7.org/linux/man-pages/man2/rename.2.html).
- **Stockage.** Utiliser un répertoire local de confiance et un seul
  processus écrivain par fichier. Le chemin par défaut exige une base
  absolue `XDG_DATA_HOME`, ou un `HOME` absolu pour le repli. Les écritures
  préservent les règles de reconnaissance JSON v1 et de métadonnées.
  Les limites par système de fichiers sont précisées ci-dessous.
  [Règles XDG](CLISATI_TRANSITION.md#compatibilite-p432) ·
  [Contrat S2](STORAGE_WRITE_SAFETY.md).
- **Terminal.** La TUI et la capture ont besoin d’un terminal compatible
  en entrée et en sortie. Le mode textuel reste disponible sans capture
  et `NO_COLOR=1` désactive les couleurs. L’émulateur, son réglage et le
  clavier conditionnent les octets reçus. La campagne PTY injecte des
  octets et simule des capacités terminal.
  [Spécification des parcours](SPEC.md#8-terminal-sécurité-et-fonctionnement-local).

<a id="p511-execution"></a>

## P5.1.1 — Autonomie du binaire local

Campagne du 11 décembre 2026 sur `audit/shell-compatibility`, base
`13a1019fc7f62760adada38ad3684aec7c207c04`. Binaire natif local sur macOS
27.2.1 (26B131), Apple Silicon, construit avec Go 1.27.5.

```sh
CGO_ENABLED=0 GOOS=darwin GOARCH=arm64 GOARM64=v8.0 \
  go build -mod=readonly -o /chemin/temporaire/clisati ./cmd/clisati
```

`file`, `go version -m` et `otool -L` confirment l’architecture, la révision,
les options et les deux bibliothèques système mentionnées pour P5.1.
Les inspections des autres binaires sont reprises de P5.1.

### Dépendances d’exécution

| Rôle | Constat |
| --- | --- |
| Nécessaire | Un système et une architecture compatibles. Pour enregistrer, un répertoire de données accessible en écriture sur un volume compatible. Les Mach-O utilisent `libSystem.B.dylib` et `libresolv.9.dylib` de macOS. Les ELF Linux P5.1 sont statiques. |
| Incorporé au binaire | Le runtime Go et 23 modules Go tiers, dont huit directs. Cobra/pflag pilotent la CLI, YAML charge les données, Bubble Tea/Bubbles et les bibliothèques d’affichage, de largeur et d’ANSI animent la TUI, et les interfaces Unix fournissent les contrôles TTY et de stockage. Le corpus YAML bilingue est intégré par `go:embed`, et le dessin textuel par le code de la TUI. [Modules et versions](../THIRD_PARTY_NOTICES.md#composants-go-des-binaires-inspectés) · [Embarquement](../data/defaults.go). |
| Facultatif | Un terminal avec TTY en entrée et sortie pour la TUI et la capture dédiée, et les capacités de couleur ou de collage transmises par ce terminal. tmux peut transporter cette interaction. Cobra peut émettre les scripts de complétion des shells pris en charge à la demande. |
| Compilation et tests | Une toolchain Go et les modules pour compiler depuis les sources. Python pilote les PTY, Node et `@xterm/headless` rejouent les trames de rendu, et l’outillage C de l’hôte sert à la validation `-race`. Un test Darwin invoque `/bin/chmod` pour préparer une ACL synthétique. [Notices pour l’outillage](../THIRD_PARTY_NOTICES.md#compilation-développement-et-tests). |
| Enseignement | Les commandes Unix et shell et les modules tels que Git, fd, fzf, rg ou micro servent de sujets d’exercice. L’activation d’un module sélectionne les leçons correspondantes. |

`go list -deps -json` sous `CGO_ENABLED=0` sélectionne 191 paquets pour
Darwin ARM64 et 192 pour Linux ARM64, avec les mêmes 23 modules tiers et
aucun fichier CGO sélectionné. Les sources sélectionnées et les symboles
du Mach-O ont été examinés. Le code de production de Clisati n’appelle
ni `os/exec`, ni `exec.Command`, `exec.CommandContext` ou `exec.LookPath`.
Les usages transitifs se répartissent ainsi.

- **Presse-papiers.** `bubbles/textinput` importe `atotto/clipboard` v0.1.4.
  Le Mach-O contient encore son chemin de lecture qui pourrait appeler
  `pbpaste`. S3 a retiré les appels applicatifs et désactivé les
  raccourcis Bubbles qui déclenchaient ce chemin. Le test PTY à sentinelles
  est de nouveau passé dans le filtre et la réponse. Sur Linux, la
  source sélectionnée montre que l’initialisation d’`atotto/clipboard`
  consulte éventuellement `WAYLAND_DISPLAY` et cherche des utilitaires
  avec `exec.LookPath`. Leur absence est tolérée et la recherche
  n’exécute aucun utilitaire. Les chemins de lecture et d’écriture de
  la bibliothèque pourraient en lancer sur appel. La recette Linux
  reste à faire sur la candidate. [Preuves S3](CLIPBOARD_SAFETY.md).
- **Terminal.** Bubble Tea fournit `ExecProcess`, que Clisati n’utilise
  pas. `colorprofile` contient une sonde facultative `tmux info` appelée
  depuis sa propre détection de profil. Le chemin de rendu Clisati utilise
  Lip Gloss/termenv, et la sonde `colorprofile` est absente des symboles
  du Mach-O local. La TUI a fonctionné dans un vrai tmux avec `PATH` vide.
- **Réseau.** Aucun appel applicatif de connexion, écoute, résolution DNS
  ou client HTTP relevé. `net` est dans le graphe via pflag, dont les
  types réseau analysent des adresses, et `net/url` est notamment utilisé
  par ANSI pour construire des URI de terminal. Ni ces imports ni la
  présence de `libresolv` n’établissent une connexion. Le test hors ligne
  ci-dessous éprouve ce comportement par l’exécution.

Clisati utilise `XDG_DATA_HOME`, ou `HOME` pour le repli, pour les
données locales. `TERM` et `NO_COLOR` pilotent des choix applicatifs.
Le rendu tient aussi compte de variables héritées telles que `COLORTERM`,
`TERM_PROGRAM`, `COLORFGBG` et `CLICOLOR*`. La chaîne de largeur Unicode
peut lire `LC_ALL`, `LC_CTYPE`, `LANG` et `RUNEWIDTH_EASTASIAN`.
Les sources transitives offrent aussi la consultation de terminfo
système ou utilisateur et de `TERMINFO`/`TERMINFO_DIRS`. La TUI locale
avec `TERM` absent a fonctionné en monochrome. La langue des leçons et de
l’interface suit la préférence Clisati, même avec `LANG=C`. Les
commandes de complétion Cobra ont leurs propres variables facultatives,
dont `BASH_COMP_DEBUG_FILE` pour leur journal de débogage.
Aucun chemin applicatif de lecture des profils shell ou de Readline
n’a été relevé, et `SHELL` ne sélectionne aucun comportement Clisati.

### Lancement et fonctionnement hors ligne

Chaque essai CLI utilise un dossier de travail vide hors du dépôt, un
`HOME` et des répertoires XDG synthétiques. Le parcours commun vérifie
l’aide, les 13 chapitres et leurs 446 exercices, la première réponse
`pwd`, un QCM Readline, le JSON v1 et les statistiques, ainsi que la
persistance d’une préférence française suivie d’une réponse en français.

| Lancement | Mode et environnement | Résultat |
| --- | --- | --- |
| Direct, par chemin absolu | Aucun shell intermédiaire. `PATH` vide, `SHELL` absente. | Parcours commun réussi. |
| Direct sous confinement macOS | `PATH` vide, `SHELL` pointe sur un chemin inexistant. | Parcours commun, module facultatif fd, TUI et capture PTY réussis hors ligne. |
| Bash 3.2.57 macOS | Non interactif, `--noprofile --norc`, `PATH` vide, `SHELL` absente. | Parcours commun réussi. |
| Bash 5.3.20 | Non interactif, `--noprofile --norc`, `PATH` vide, `SHELL` cohérente. | Parcours commun réussi. |
| Zsh 5.9 | Non interactif, `-f`, `PATH` vide, `SHELL` invalide. | Parcours commun réussi. |
| POSIX `/bin/sh` | Non interactif, `PATH` vide, `SHELL` absente. Sur cet hôte, `/bin/sh` délègue à Bash. | Parcours commun réussi. |
| Dash système et Dash 0.5.13.6 | Non interactifs. `PATH` vide pour le premier et limité à `/usr/bin:/bin` pour le second. `SHELL` cohérente puis réglée sur Zsh. | Deux parcours communs réussis. |
| Fish | Indisponible dans les emplacements vérifiés. | Essai reporté à P5.2. |

L’absence de profils personnels, de frameworks shell, de thèmes de
prompt et d’outils enseignés dans les parcours a été établie par le
lancement direct, l’environnement vierge et le confinement. Les Bash et
Dash de Homebrew ont servi de lanceurs. Le contrôle distinct du binaire
sous confinement exclut toute nécessité de Homebrew pour les parcours
testés. Le rendu PTY et les suites existantes utilisent du texte UTF-8 et
des séquences ANSI, sans dépendance de Clisati à Nerd Fonts. Le dessin
de glyphes et leur largeur apparente restent du ressort de l’émulateur
et de la police choisie.

Le profil par processus `sandbox-exec` interdit `network*`, les
exécutables autres que Clisati et la lecture sous `/opt/homebrew` et
`/usr/local`. Le témoin TCP sur la boucle locale accepte la connexion
en IPv4 et IPv6 hors confinement et la refuse avec `EPERM` sous le
même filtrage réseau. Des témoins séparés confirment le refus d’un
exécutable externe et d’une lecture sous Homebrew. Sous ce profil,
Clisati réussit le parcours CLI complet, la TUI, la capture et la
sauvegarde, ainsi que l’activation et un QCM fd. Le test porte sur
l’usage après acquisition du binaire. Les réglages réseau de l’hôte
n’ont pas été modifiés.

### Compatibilité terminal

| Environnement | Résultat et niveau de preuve |
| --- | --- |
| PTY macOS, deux TTY | Sous confinement, accueil TUI, premier exercice français, UTF-8, correction et progression réussis. `TERM` absent et `vt100` donnent un rendu sans couleur. `xterm` et `xterm-256color` avec `COLORTERM=truecolor` donnent des couleurs. `NO_COLOR=1` les désactive, avec conservation des séquences de contrôle de l’interface. |
| Pipes ou TTY d’un seul côté | Les trois combinaisons sans double TTY refusent la TUI et indiquent `clisati train`. Les réponses textuelles sur flux redirigés sont corrigées sans ANSI. |
| Deux TTY, `TERM=dumb` | Diagnostic TUI avec repli textuel vérifié. La capture CLI peut fonctionner en mode sobre avec ses deux TTY sur Unix, d’après le code et les preuves PTY P2.6. |
| Capture PTY macOS | `Ctrl+B` injecté, reconnu et enregistré. `SIGTERM` donne le statut 143 et restaure termios, avec la réponse sauvegardée. P5.1 couvre aussi les autres signaux traités, le collage et la restitution après capture. [Suite PTY](../testdata/capture_pty.py). |
| Terminal.app, Ghostty, iTerm2 sur macOS | Recettes physiques historiques acceptées. Le mainteneur a validé le rendu sur fond blanc dans Terminal.app, sur fonds colorés dans Ghostty et sur fond noir dans iTerm2 en P4.3.3. Les parcours physiques Ghostty et Terminal.app et les preuves PTY de redimensionnement, de pagination et de collage sont réutilisés. [Rendu P4.3.3](DECISIONS.md#acceptation-p433) · [Recette P2.6](P26_FINAL_ACCEPTANCE.md). |
| tmux 3.8a, macOS | Vrai serveur isolé, socket propre, configuration `/dev/null`, `tmux-256color`, `PATH` vide dans le panneau. Accueil, réponse `pwd`, progression et sortie Ctrl+C vérifiés. La capture dédiée dans tmux et les combinaisons émulateur/client restent à qualifier selon le support annoncé. |
| Kitty, Alacritty, GNOME Terminal, Konsole, Warp, SSH | Aucun essai natif ou distant dans la campagne. Les tests Go pour les flèches incluent des octets du protocole Kitty et démontrent le décodage correspondant. Aucun service SSH de recette n’était disponible. Un SSH avec PTY peut transporter la TUI si les capacités arrivent intactes. Sans PTY, le mode textuel reste le parcours attendu. |

Alt, Meta et Option dépendent des réglages clavier et de l’émulateur.
Ils peuvent produire un préfixe Échap, un caractère Unicode ou être
interceptés localement. La capture ne garantit pas les combinaisons
modifiées et ignore notamment des séquences de flèche modifiée et des
préfixes Meta dans les scénarios couverts. Les octets de flèches simples
CSI, SS3 et de certains appuis étendus Kitty sont reconnus dans les
exercices correspondants. [Capture et limites](../internal/app/capture_input.go) ·
[Preuves existantes](P26_FINAL_ACCEPTANCE.md#h08--flèches-gauche-et-droite).

### Compatibilité pédagogique

Les tests Go ciblés de corpus, de projection bilingue, de métadonnées,
de séances, de correction et de non-exécution ont réussi. Les champs
`family`, `learning_order`, `difficulty` et `tools` portent la
classification et les conditions du filtre. Les règles de portabilité
sont exprimées dans les consignes et les explications.

| Exemples revus | Contexte établi |
| --- | --- |
| `00-premiers-pas/pwd` et `glob-no-match-shells` | Socle POSIX simulé et différence Bash/Zsh conditionnée par les options de glob nommées dans le QCM. Fish figure dans la règle éditoriale. Aucun contexte Fish explicite relevé dans les chapitres courants. |
| `ctrl-b-character-left`, `readline-unexpected-vi-mode`, `ctrl-u-zle-readline-scope` | Readline et ZLE, liaisons Emacs et mode commande vi précisés selon l’exercice. La capture vérifie un octet reçu, tandis que le déplacement ou l’édition dans le shell reste le comportement décrit par la leçon. |
| `terminal-consumed-editing-key` | Le QCM attribue l’interception à l’émulateur quand la touche ne parvient pas à l’éditeur. |
| `copy-exact-destination-gnu`, `stat-mode-macos`, `readlink-stored-target` | Les variantes GNU et macOS/BSD sont annoncées dans l’énoncé. |
| `02-navigation-shell/fd-find-dir` | Activation manuelle et QCM réussis pendant le blocage des exécutables externes. Le moteur compare les réponses aux valeurs intégrées. |

[Règles éditoriales](SPEC.md#règles-éditoriales-communes) ·
[Références Bash, Zsh et émulateurs](CORPUS_P25_WAVE3.md).

### Verdict local et suite pour les artefacts

Le mainteneur a accepté les preuves locales d’autonomie, de fonctionnement
hors ligne sous confinement macOS, d’indépendance du shell, de
non-exécution des outils enseignés et de compatibilité terminal.
Aucun écart bloquant sur le binaire local macOS ARM64. Le lot local a
été intégré et publié sur `dev` à `cae098d`. Les
limitations acceptables couvrent l’adaptation des couleurs, les touches
modifiées et les sondes facultatives des dépendances. Les qualifications
de plateforme restent ouvertes. S2-PORT-01 et les autres réserves de
stockage ci-dessous restent applicables.

**Plan initial P5.2/P5.3.** La première prérelease publiée a été la
[RC2](RELEASE.md#qualification-publique-rc2). Pour la stable, appliquer les
[critères de qualification](#criteres-artefacts) en tenant compte des résultats
ci-dessous et des [limites acceptées](DECISIONS.md#decision-cloture-p5).

Mutualiser les contrôles suivants en P5.2/P5.3. La qualification
définitive de l’autonomie des artefacts destinés à la distribution
est obligatoire avant la diffusion de `v1.0.0-rc.1`. Tracer le SHA,
la version de Go, le système, l’architecture et le canal pour chaque résultat.

1. Refaire l’inventaire et l’inspection des binaires exacts, de leurs
   liens, des options CGO/CPU et des notices. Exécuter nativement les
   artefacts macOS ARM64 et Intel AMD64 et Linux ARM64/AMD64, sur les
   planchers OS retenus. Rosetta, si utilisé, constitue une preuve distincte.
2. Sur les quatre cibles, appliquer une isolation réseau effective
   avec témoin de refus et un environnement vierge sans outil tiers.
   Vérifier aide, corpus EN/FR, réponse textuelle et QCM, préférences,
   statistiques, capture et restauration TTY. Sous Linux, vérifier
   la recherche éventuelle d’utilitaires à l’initialisation du
   presse-papiers transitif et le fonctionnement en leur absence.
   Inclure la première
   création et la mise à jour des fichiers sur les volumes Linux
   annoncés, avec le contrôle d’ACL applicable.
3. Compléter le lancement avec Fish et les contextes shell absents des
   hôtes de recette. Couvrir un terminal représentatif par plateforme,
   puis SSH avec et sans PTY et les environnements annoncés à mesure
   qu’ils deviennent disponibles. BSD reste expérimental et Windows
   hors périmètre.
4. Éprouver les archives, le `.pkg` macOS signé et notarisé et le canal
   Homebrew de test si retenu. Vérifier intégrité, installation, premier
   lancement hors ligne, mise à jour et désinstallation en préservant
   les données. Contrôler les artefacts avant toute autorisation
   de publication et éprouver les canaux effectifs avec la candidate
   avant la stable. [Cycle de distribution](../TODO.md#p51-premiere-candidate).

Les futurs README EN/FR reprendront les prérequis établis sur ces
artefacts. Le Wiki détaillera les modes textuel et interactif, les
variables de terminal, les touches modifiées et les environnements
effectivement qualifiés.

<a id="criteres-artefacts"></a>

## Critères P5.1.1 applicables aux artefacts de distribution

Les coches indiquent les critères examinés pour le logiciel Go dans
[le périmètre ci-dessous](#p66c2). Les limites acceptées en P5 restent acquises.

- [x] **Dépendances et autonomie.** Pour chaque artefact candidat, inventorier
  les dépendances obligatoires et facultatives. Distinguer les dépendances
  d’exécution, de compilation, de développement et de tests, les
  fonctionnalités facultatives et les outils uniquement enseignés. Examiner
  les usages directs et transitifs de `os/exec`, notamment `exec.Command` et
  `exec.LookPath`, les modules Go directs et transitifs, les liens dynamiques,
  CGO, les exécutables externes, les variables d’environnement et la
  détection ou lecture de configurations shell. Valider le lancement et un
  premier entraînement avec le binaire candidat, réseau indisponible,
  sans Homebrew ni outils CLI tiers installés.
- [x] **Contextes de lancement.** Exécuter le candidat depuis Bash 3.2 natif
  de macOS, Bash 5.x, Zsh, Fish, POSIX `sh` et Dash, ainsi qu’en lancement
  direct, avec `SHELL` absente ou incohérente. Utiliser des environnements
  vierges sans dotfiles, profils, plugins ni réglages Readline personnels.
  Vérifier que le fonctionnement de base reste disponible sans Oh My Zsh,
  Oh My Bash, Prezto, Zinit, Zim, Antidote, Fisher, Starship, Pure,
  Powerlevel10k, Spaceship et Nerd Fonts.
- [x] **Terminaux et solutions de repli.** Prioriser Terminal.app et Ghostty.
  Couvrir iTerm2, Kitty, Alacritty, GNOME Terminal, Konsole et Warp selon
  disponibilité, ainsi que tmux et les sessions SSH. Vérifier la présence
  et l’absence de TTY en entrée et en sortie, `TERM`, `COLORTERM`,
  `NO_COLOR`, UTF-8 et ANSI, les thèmes clairs et sombres, les polices
  standards, Alt, Meta et Option, le redimensionnement, le collage,
  les interruptions et la restauration du terminal. Valider l’accès
  au mode textuel lorsque la TUI est indisponible.
- [x] **Plateformes et preuves.** Qualifier nativement macOS et Linux sur
  ARM64 et AMD64 avec les artefacts candidats. Consigner les essais BSD
  comme expérimentaux et Windows comme hors du périmètre initial.
  Identifier, pour chaque scénario, la plateforme, l’architecture, les
  versions utiles, l’artefact, le résultat et les limites. Distinguer
  tests unitaires, PTY, exécutions natives, recettes physiques et
  compilations croisées. Rendre visibles les combinaisons non essayées.
  Réutiliser les preuves locales P5.1 et P5.1.1 ainsi que les recettes
  natives P5.2 et les parcours d’installation P5.3 si applicables.
- [x] **Livrables et clôture.** Produire un inventaire des dépendances
  obligatoires et facultatives, une matrice de compatibilité réelle et un
  rapport des validations et limites. Publier la synthèse dans
  `docs/COMPATIBILITY.md`, reporter les prérequis établis dans les sections
  **Requirements** et **Prérequis** des README EN/FR, et détailler les
  environnements et le dépannage dans le Wiki. Lever les écarts
  bloquants avant diffusion et limiter les engagements publics aux
  résultats établis sur la version distribuée.

Privilégier les vérifications automatisées et les corrections proportionnées.
Toute installation de logiciel ou modification des dotfiles, du shell par
défaut ou des préférences personnelles du mainteneur requiert son
autorisation.

<a id="p66c2"></a>

## P6.6c.2 — Qualification Go du 25 décembre 2026

**Avis favorable pour le logiciel** à `e71f05f512a2d61dce236702b4f55f3747baf383`.
P6.6c.1 a établi que les sources Go, le corpus et les dépendances sont
inchangés depuis la [RC2 publique](RELEASE.md#qualification-publique-rc2)
à `6139de0`. Ses installations natives restent des preuves de cette version.

**Sur le SHA testé.** macOS 27.3 (26C62) ARM64, Go 1.27.5, données
synthétiques isolées. Succès de `go test -count=1 ./...` avec et sans
`-race`, `go vet ./...`, `go build -mod=readonly ./...`, `go mod verify`,
aide et version. Aucun fichier signalé par `gofmt -l`.
[Scanners CI](../.github/scripts/quality.py) Linux et Darwin AMD64 conformes
à la [base revue](RELEASE.md#scanners-et-diagnostics-revus). govulncheck
v1.10.0 (base du 16 décembre), complété sur les deux cibles ARM64 et le
binaire RC2 local, ne signale aucun symbole vulnérable. En source,
GO-2026-5024 reste limité au module x/sys v0.30.0 pour Windows.

**Preuves GitHub au même SHA.** Statuts vérifiés par API, tentative 1.
[CI #58](https://github.com/benabot/clisati/actions/runs/51764966743)
sur la branche temporaire, 4/4 (Linux AMD64 Go 1.26.12 et 1.27.5,
macOS ARM64 1.27.5 et qualité). Le minimum déclaré 1.26.0 reste non testé.
[Snapshot dev #73](https://github.com/benabot/clisati/actions/runs/51770344021),
6/6, production Go 1.27.5, quatre qualifications natives et attestation.
[Lien d’attestation des quatre archives fourni par le mainteneur](https://github.com/benabot/clisati/attestations/86715957),
sans nouvelle vérification cryptographique.

| Critère | Preuve et portée |
| --- | --- |
| Dépendances et autonomie | [Inventaire](#dépendances-dexécution) confirmé par `go list -deps` sans CGO sur les quatre cibles et métadonnées RC2 ARM64 macOS. Mêmes 23 modules tiers, huit directs. Aucun appel applicatif au shell ni lecture de profils. Imports directs d’os/exec limités à clipboard, Bubble Tea et colorprofile dans le graphe. ELF statiques contrôlés par Snapshot, libSystem et libresolv observées sur les deux Mach-O locaux. |
| Lancement | [Recette Snapshot](../.github/scripts/qualify.py) sur archives extraites, lancement direct, sh et Bash sur les quatre cibles, Zsh sur macOS, Fish sur Linux. Premier entraînement direct hors ligne avec témoins IPv4/IPv6 et PATH vide. Bash 3.2 couvert historiquement, Bash 5 et Dash complétés ci-dessous. PATH vide ne prouve pas l’absence de logiciels installés sur l’hôte. |
| Terminal et repli | Snapshot couvre PTY, collage, capture, interruptions et restauration, SSH en boucle locale sur Linux AMD64. [Matrice historique](#compatibilité-terminal) conservée pour couleurs, UTF-8, redimensionnement, tmux et essais physiques Terminal.app, Ghostty et iTerm2. Replis complétés ci-dessous. |
| Portabilité | Snapshot natif sur macos-15, macos-15-intel, ubuntu-24.04-arm et ubuntu-24.04. Stockage, modes et progression vérifiés sur les volumes des runners. S2-PORT-01, autres volumes et planchers OS restent distincts. BSD expérimental sans nouvel essai natif, Windows hors cible. |
| Livrables | Prérequis des README EN/FR et dépannage des FAQ du Wiki à `d6ad946` cohérents avec les limites constatées. Aucun élargissement du support. |

**Compléments macOS ARM64.** Binaire local `CGO_ENABLED=0 go build -trimpath`
de `./cmd/clisati` (SHA-256 `c3c8a4cf065488693930a73ae199476f6eaffe85a89a3b24030b57586483fff0`)
et exécutable extrait de la RC2 publique (SHA-256
`8ba06f72f9bcaab9dbc4e01cc4ec8f3cc3fd917fae0070182acf6f245cc2b32d`,
archive Darwin ARM64 conforme au digest GitHub
`dd7c963b3c7cb7a16575bb2f606290e7f798ebeb3700cd9b8499cd19182cd7e2`).
Sous sandbox-exec sans réseau (témoins TCP vérifiés sur le build local),
HOME et XDG vierges, PATH vide, les deux passent les mêmes contrôles.

- Bash 5.3.20 et Dash 0.5.13.6 sans profils, SHELL omise puis invalide
  au lancement du shell. Liste sans écriture, première réponse correcte
  et progression 1/1 persistée.
- Deux flux redirigés, entrée ou sortie seule en TTY, puis deux TTY avec
  `TERM=dumb`. Refus du menu avec code 1, indication de `clisati train`,
  termios et données intacts. Repli sur flux redirigés avec `NO_COLOR=1`,
  réponse correcte sans ANSI.

Aucune nouvelle recette physique bloquante identifiée pour le logiciel.
Kitty, Alacritty, GNOME Terminal, Konsole, Warp, SSH externe, capture
sous tmux et combinaisons physiques Alt/Meta/Option restent non garantis.
Voir le [bilan de distribution P6.6c.3](RELEASE.md#p66c3) et le [suivi FD-02](../TODO.md#p51-banniere-webp).
La recette du PKG stable exact relève de P6.6d.

## Portabilité du stockage sécurisé

**S2-PORT-01 reste une réserve de portabilité.** Les tests locaux sur Apple
Silicon incluent la fixture qui vérifie le refus d’un fichier muni d’une
ACL étendue. La qualification P5.2 doit confirmer le comportement sur les
volumes et systèmes annoncés, notamment leur création exclusive,
le remplacement, les permissions et la restauration du terminal.

| Système | Contrôle actuel et suite |
| --- | --- |
| macOS | Le contrôle d’ACL interroge `fgetattrlist` sur descripteur via `unix.Syscall6` et le numéro déprécié `SYS_FGETATTRLIST`. Le code refuse une ACL ou une réponse incertaine. Dans `x/sys` v0.30.0, aucun wrapper public pour cet appel sur descripteur n’a été trouvé. Un futur remplacement devrait garder le descripteur et le refus prudent, par exemple via une interface libc si son coût et son mode de construction sont acceptés. Aucun besoin de correction n’a été établi sur Apple Silicon. |
| Linux | `Fgetxattr` vérifie les attributs d’ACL POSIX et NFSv4 pour les remplacements. La première sauvegarde dépend de la publication exclusive du noyau et du volume. Les résultats après exécution native restent à établir. |
| FreeBSD | Le contrôle d’ACL s’applique aux sauvegardes, y compris au fichier temporaire de première création. Il refuse si `fpathconf` signale la prise en charge d’ACL POSIX.1e ou NFSv4, y compris si l’ACL serait triviale, ou si le résultat est indéterminé. La libc fournit `acl_get_fd_np` et `acl_is_trivial_np` (depuis FreeBSD 8.0 pour ce dernier), sans wrapper public correspondant trouvé dans le `x/sys` retenu. Avant tout assouplissement, vérifier nativement les ACL triviales et étendues des deux familles, les retours indéterminés et l’applicabilité de la solution aux builds sans CGO. |
| NetBSD | Sauvegarde limitée à FFS avec confirmation explicite que les ACL POSIX.1e et NFSv4 sont désactivées. Les réponses et erreurs sont couvertes par des tests simulés propres à NetBSD, sans exécution dans cette campagne. La recette native devra vérifier FFS avec et sans chacune des options d’ACL, ainsi qu’un volume non FFS. |
| OpenBSD et DragonFly | Les sauvegardes passent par les listes conservatrices de systèmes de fichiers à mode Unix dans les adaptateurs existants. |

[Source Apple de `fgetattrlist`](https://github.com/apple-oss-distributions/xnu/blob/main/bsd/man/man2/getattrlist.2) ·
[FreeBSD `acl_get_fd_np`](https://github.com/freebsd/freebsd-src/blob/main/lib/libc/posix1e/acl_get.3) ·
[FreeBSD `acl_is_trivial_np`](https://github.com/freebsd/freebsd-src/blob/main/lib/libc/posix1e/acl_is_trivial_np.3) ·
[NetBSD `fpathconf`](https://man.netbsd.org/fpathconf.2) ·
[Adaptateurs de stockage](../internal/storage/) ·
[Réserves S2](STORAGE_WRITE_SAFETY.md).

### Évaluation d’`os.Root`

Depuis Go 1.24, `os.Root` ancre les opérations sous un répertoire ouvert
sur Unix et restreint la résolution des liens symboliques à cet arbre.
Go 1.25 ajoute notamment `Rename`, `Link`, `MkdirAll`, `ReadFile` et
`WriteFile`. Les versions étudiées n’ajoutent aucun équivalent à un
remplacement conditionné par l’identité du fichier. `Root.Rename` peut
remplacer la destination. `Root.Link` peut servir de primitive dans un
protocole de publication, avec vérification et gestion du second nom.
`Root` peut suivre un lien symbolique interne, traverser un point de
montage et accéder à des fichiers spéciaux. Certaines mutations de
métadonnées gardent des fenêtres de concurrence documentées sur Unix.
[Conception Go 1.24](https://go.dev/blog/osroot) ·
[Ajouts Go 1.25](https://github.com/golang/go/blob/go1.27.5/api/go1.25.txt) ·
[Contrat d’`os.Root`](https://pkg.go.dev/os@go1.27.5#Root).

`internal/storage` ouvre déjà le parent et combine des opérations relatives
à son descripteur avec le refus des liens terminaux, les contrôles
d’identité et de liens physiques, la comparaison des métadonnées, le
contrôle des ACL, la lecture bornée et la publication exclusive. Les
paquets appelants conservent la reconnaissance stricte des JSON.
`os.Root` ne réunit pas ces garanties et n’élimine pas la fenêtre entre
la dernière vérification d’identité et une mutation de l’entrée. Le
modèle local à un écrivain justifie de conserver l’architecture actuelle.
[Architecture du stockage](ARCHITECTURE.md#règles-partagées-et-données).

## Preuves et étapes restantes

- **Go 1.27.5, macOS ARM64.** Réussis : `go test -count=1 ./...`,
  `go test -race -count=1 ./...`, `go vet ./...`,
  `go build -mod=readonly ./...` et `go mod verify`.
- **Go 1.26.12, macOS ARM64.** Réussis : `go test -count=1 ./...`,
  `go build -mod=readonly ./...` et contrôle du minimum déclaré et du graphe.
- **PTY natif sur les deux versions.** Les suites existantes de capture
  et de rendu ont réussi, dont huit variantes de rendu par version.
  Elles couvrent l’aide EN/FR, l’entraînement textuel, la progression
  synthétique, la capture et la restauration après les signaux, le collage,
  le redimensionnement et la pagination. Les binaires et les données XDG
  ont été isolés. Aucune exécution sous émulation ni nouvelle recette
  physique dans cette campagne.
  [Capture PTY](../testdata/capture_pty.py) ·
  [Rendu PTY](../testdata/tui_render_pty.py).
- **P5.1.1.** Build local ciblé, tests Go de corpus et de terminal,
  matrice CLI, PTY et tmux et blocage réseau vérifié. Qualification
  locale acceptée par le mainteneur, intégrée et publiée sur `dev`
  à `cae098d`.
  [Autonomie et tests restant sur la candidate](#p511-execution).
- **P5.2 et P5.3.** Qualifier nativement les cibles destinées au support,
  définir les planchers annoncés, intégrer les notices et éprouver les
  binaires, archives, installateurs et canaux avec la candidate obligatoire
  `v1.0.0-rc.1`. Une exécution Rosetta, si utilisée plus tard, est une
  validation sous émulation distincte d’une exécution native Intel.
  [Suivi de la candidate](../TODO.md#p51-premiere-candidate).

<a id="snapshot-p521"></a>

## P5.2.1 — Compatibilité des snapshots

Campagne du 11 décembre 2026, sur `build/p521-goreleaser` à partir de
`cae098d`. Les quatre binaires du snapshot `-dirty` ont été inspectés
avec `file` et `go version -m`. Les réglages Go 1.27.5, CGO désactivé,
`GOAMD64=v1` et `GOARM64=v8.0` concordent avec la configuration. Les
23 modules et versions présents dans chacun concordent avec les
[notices tierces](../THIRD_PARTY_NOTICES.md#composants-go-des-binaires-inspectés).

| Cible | Inspection et exécution P5.2.1 | Qualification restante |
| --- | --- | --- |
| macOS ARM64 | Mach-O ARM64, `minos 13.0`, `libSystem.B.dylib` et `libresolv.9.dylib`. Exécution native depuis l’archive, sur macOS 27.2.1 (26B131), sous confinement. | Tester le plancher macOS et qualifier le binaire et l’installateur signés. |
| macOS AMD64 | Mach-O x86-64, `minos 13.0` et les mêmes bibliothèques macOS. Compilation croisée. | Exécution native sur Intel et qualification du plancher. |
| Linux ARM64 | ELF AArch64 statique, sans `PT_INTERP` ni `DT_NEEDED`. Compilation croisée. | Exécution native, plancher, autonomie et stockage sur les volumes retenus. |
| Linux AMD64 | ELF x86-64 statique, sans `PT_INTERP` ni `DT_NEEDED`. Compilation croisée. | Exécution native, plancher, autonomie et stockage sur les volumes retenus. |

Le binaire ARM64 extrait a réussi l’aide, `chapters` (13 chapitres,
446 exercices), l’exercice `pwd`, les statistiques et la sauvegarde
JSON v1. Sous PTY, la capture `Ctrl+B` puis `SIGTERM` a conservé la
réponse enregistrée et restauré les paramètres du terminal. Le test
a réutilisé le confinement par processus de P5.1.1 et des témoins de
refus TCP IPv4/IPv6, d’exécution externe et de lecture sous Homebrew.
Il a utilisé un `HOME` et des répertoires XDG de recette.

Le mainteneur a accepté ces résultats sur le snapshot local `-dirty`.
Le proxy Go a servi à la compilation. L’exécution depuis l’archive a
été vérifiée séparément avec le réseau bloqué.

P5.2.2 a qualifié les quatre snapshots sur les runners ci-dessous.
P5.2.3a ajoute les preuves sur les artefacts macOS signés du snapshot
local. S2-PORT-01 reste ouverte.
[Distribution](RELEASE.md) · [Snapshot signé](#snapshot-signe-p523a).

<a id="p522-native"></a>

## P5.2.2 — Qualification native GitHub Actions

| Archive | Runner standard GitHub | Troisième run à `6764150` |
| --- | --- | --- |
| macOS ARM64 | `macos-15` | Qualification native réussie sur macOS 15.8.3. |
| macOS AMD64 | `macos-15-intel` | Qualification native réussie sur macOS 15.8.3. |
| Linux ARM64 | `ubuntu-24.04-arm` | Qualification native réussie sur Ubuntu 24.04.5 LTS. |
| Linux AMD64 | `ubuntu-24.04` | Qualification native réussie sur Ubuntu 24.04.5 LTS, avec SSH local. |

Les quatre jobs natifs ont également réussi sur `dev` au même SHA,
puis sur le commit de clôture `8fb7371` après deux annulations liées
à la disponibilité des runners macOS ARM64.
[Clôture définitive et attestation](RELEASE.md#cloture-p522).
Les deux premiers runs de la branche et la validation locale Linux sont conservés
dans le journal de qualification.
[Preuves distantes](RELEASE.md#qualification-p522) ·
[Historique du deuxième run](RELEASE.md#deuxieme-run-p522).

Les labels sont documentés pour les runners standard des dépôts publics.
Chaque qualification compare l’architecture du runner, celle du processus
et celle attendue, relève l’OS et refuse la traduction Rosetta observée.
Les essais GitHub portent sur des VM de l’architecture cible. La campagne
locale macOS ARM64 a utilisé une machine Apple Silicon. Le PTY injecte des
octets et contrôle notamment les signaux, la sauvegarde et la restitution
de `termios`. L’émulateur terminal, les touches physiques, les planchers
OS et la candidate restent à qualifier dans leur périmètre de diffusion.
[Documentation des runners](https://docs.github.com/en/actions/reference/runners/github-hosted-runners).

Sur chaque cible, le binaire est extrait de l’archive transférée par le
job de production. Le contrôle utilise des données temporaires sur le
volume du runner, avec corpus EN/FR, première réponse, préférences,
progression et permissions. Le parcours CLI tourne avec un `PATH` vide.
Le hors-ligne repose sur `sandbox-exec` (macOS) ou un espace réseau Linux
distinct avec boucle locale seule. Dans les deux cas, des témoins TCP
IPv4 et IPv6 doivent réussir depuis le processus parent et échouer dans
le confinement. Sous Linux, la recette vérifie d’abord que le namespace
est distinct et que `lo` est sa seule interface. Elle accepte
`EADDRNOTAVAIL` en IPv6 dans ce contexte. Les essais PTY se déroulent
dans le même confinement avec un `PATH` limité aux sentinelles de
presse-papiers.

Linux vérifie aussi le lancement sous Fish sans profils. Le shell
reçoit un emplacement XDG de fixture distinct. Avant l’`exec`, il
transmet à Clisati le répertoire dont la recette vérifie qu’il reste
vide après les commandes de lecture seule. La recette utilise
`strace` pendant `--version` pour relever les recherches `xclip`,
`wl-copy` et `wl-paste`, l’absence d’exécution d’un auxiliaire et
l’absence d’accès aux données Clisati. Des sentinelles X11 et Wayland
couvrent également le collage sous PTY. Les deux jobs Linux ont
confirmé que les recherches d’utilitaires se font sans exécution
d’auxiliaire. La recette SSH du runner Linux AMD64 a validé
l’entraînement textuel sans PTY, la progression persistée et l’aide
avec PTY, via la boucle locale et des clés de fixture. Elle avait aussi
réussi dans la VM locale ARM64.
[Log Linux AMD64](https://github.com/benabot/clisati/actions/runs/48826934735/job/150131344368) ·
[Log Linux ARM64](https://github.com/benabot/clisati/actions/runs/48826934735/job/150131344701).

Les témoins IPv4/IPv6, les parcours hors ligne et le stockage ont
réussi sur les quatre runners, avec validation des modes des fichiers
et répertoires créés. Les tests PTY ont confirmé la capture, la
sauvegarde, les protections S4 et la restitution de `termios`.
Les lancements avec `PATH` vide ont réussi sous sh et Bash sur les
quatre runners, sous Zsh sur macOS et sous Fish sur Linux. Fish sur
macOS, les terminaux graphiques, les serveurs SSH externes et leurs
réglages restent hors de cette campagne. Les versions minimales et
les artefacts définitifs de la candidate signée restent à qualifier.

<a id="snapshot-signe-p523a"></a>

## P5.2.3a — Snapshot macOS signé en local

Recette du 12 décembre 2026 sur macOS 27.2.1 (26B131) ARM64,
Xcode 27.2 (27B52), Go 1.27.5 et GoReleaser OSS 2.20.6. SHA
`8fb7371dacb89cf855fb61cc3d5e0fbbef4e7fc5`, snapshot `-dirty`.
Le mainteneur a accepté cette recette locale le 12 décembre 2026.
[Réserves maintenues](DECISIONS.md#acceptation-p523a).

| Artefact | Validation effectuée | Qualification restante |
| --- | --- | --- |
| macOS ARM64 `.tar.gz` | Extraction, signature et ticket, version et SHA, aide et corpus EN/FR, séance et persistance avec réseau bloqué et `PATH` vide. | Première ouverture depuis une distribution sous quarantaine sur un système propre. |
| macOS AMD64 `.tar.gz` | Inspection croisée de Mach-O x86_64, métadonnées Go, signature et ticket. | Exécution native Intel. La traduction Rosetta est indisponible sur le Mac de test. |
| PKG universel | Signature Installer, notarisation, stapling et évaluation Gatekeeper en mode installation. Extraction, bordereau et contrôle des deux tranches. Version lancée en ARM64 depuis le payload extrait. | Installation propre, réinstallation, mise à jour, désinstallation et coexistence avec Homebrew en P5.3. |

`LC_BUILD_VERSION` annonce `minos 13.0` sur les deux architectures.
Cela décrit l’en-tête Mach-O. Le macOS minimum pris en charge dépend d’une
recette sur système correspondant. Les quatre cibles du build restent
présentes dans la configuration. Les preuves Linux et macOS Intel de
P5.2.2 concernent les snapshots des workflows à leurs SHA documentés.
La qualification de `v1.0.0-rc.1` reste à faire.
[Signatures, UUID et digests](RELEASE.md#preuves-p523a).
La réserve d’exécution native Intel est levée pour le snapshot distant
`1552d65` de P5.2.3b. [Qualification distante](RELEASE.md#cloture-p523b).

<a id="apple-ci-tests"></a>

## P5.2.3b — Contrôles sans identités Apple, 12 décembre 2026

La [clôture de P5.2.3a à `6b64060`](RELEASE.md#cloture-p523a) confirme
dix jobs sur `dev` et la provenance des snapshots ordinaires. La recette
des trois fichiers signés figure séparément ci-dessous.

| Contrôle local sur macOS ARM64 | Résultat et portée |
| --- | --- |
| Bash, ShellCheck 0.12.0, actionlint 1.7.12 | Les quatre scripts Apple et les workflows passent. Le label GitHub `xcode-27` est déclaré au linter. |
| `python3 -B .github/scripts/test_apple_ci.py` | 11 tests initiaux rejoués avant correction. Refus des autorisations, sources, identités et architectures inattendues, altération des transferts et du manifeste, secrets absents, échec de signature simulé et restauration simulée du trousseau. Vérification statique des frontières du workflow et jetons synthétiques de 40, 520 et 1 024 caractères ignorés par le garde. |
| Notarisation simulée dans cette suite | Rejet, attente, expiration avec relecture, reprise sans deuxième envoi, avertissement, mauvais digest, ticket manquant et échec du stapling bloquent la sortie. Le témoin de diagnostic privé a décelé une sortie de stapler, désormais neutralisée en CI. |
| `python3 -B .github/scripts/test_release_guard.py` | 4 tests réussis dans des dépôts synthétiques. |
| `goreleaser check` et snapshot isolé | GoReleaser OSS 2.20.6, Go 1.27.5, `GOPROXY=off` avec cache disponible. Sur une copie propre de la **base** `6b64060`, quatre archives vérifiées par `snapshot.py`, 23 modules, puis deux transferts Darwin simulés localement avec réextraction et contrôle des métadonnées. Aucun build du futur commit et aucune preuve de reproductibilité. |
| Assemblage local simulé | Avec clients Apple simulés et entrées factices, le vrai tar de macOS a produit deux archives. Réextraction, modes, documents, égalité des octets et manifeste des trois fichiers vérifiés. |
| Outils Apple sans clé | `csreq` accepte l’exigence G2 à empreinte synthétique. Un composant PKG factice non signé a confirmé après expansion les attributs PackageInfo attendus. L’intermédiaire G2 public a été contrôlé par SHA-256. |

### Revue indépendante et non-régression SEC-01 à SEC-07

Verdict **ACCEPTABLE SOUS CONDITIONS**. Les corrections locales du 12 décembre
ont passé 24 tests Apple sous Python 3.9.6 et 3.15.3, les 4 tests du release guard dans des dépôts temporaires,
la syntaxe des quatre scripts Bash, ShellCheck 0.12.0, actionlint 1.7.12 avec
et sans intégrations, `goreleaser check` et `git diff --check HEAD`.
Les tests analysent aussi le YAML avec la bibliothèque standard de Ruby.
Le check qualité existant exécute la suite Apple. Le parcours simulé utilise
le tar macOS local. Sur Linux, la fixture adapte les options au tar GNU.

| Constat | Preuve différentielle locale |
| --- | --- |
| SEC-01 | Avant, trois appels interrompus, zéro appel au faux trousseau. Après, erreurs persistantes sur chacun des trois fichiers, suppression du trousseau, restauration et erreurs simultanées. Reprise, idempotence et échec propagé. |
| SEC-02 | Manifeste de v2.20.6 vérifié hors ligne avec Sigstore 4.6.0 et identité exacte. SHA-256 de l’archive officielle conforme. ELF x86-64 extrait et module v2.20.6 inspecté avec `go version -m`, sans exécution Linux. Tests d’archive conforme, altérée, empreinte absente ou invalide, réseau indisponible et mauvaise version. Aucune exécution simulée avant intégrité. |
| SEC-03 | Jobs exclusifs et refus du gestionnaire privé même avec cinq valeurs synthétiques. Avance de dev simulée avant signature et avant soumission. La prévalidation distante complète a été acceptée sur `2e191be` avec les réserves documentées ci-dessous. |
| SEC-04 | Avant, référence et SHA de workflow incohérents acceptés. Après, refus du mauvais fichier, de la mauvaise branche, du SHA divergent et des valeurs absentes. |
| SEC-05 | Avant, `./bin/._fixture` et notice déplacée acceptés par le filtre. Après, refus de ces cas, doublons, modes, propriétaires, liens, scripts et composant supplémentaire. Produit non signé construit et développé sur macOS avec huit chemins et sept entrées de métadonnées BOM sans fichiers supplémentaires extraits. |
| SEC-06 | Vérification structurelle du nom provisoire, de la dépendance de l’attestation au succès de la matrice et du résumé final après attestation. Les échecs ARM64 et Intel se propagent dans les deux parcours simulés. |
| SEC-07 | Deux UUID, SHA-256 et journaux distincts, quatre CDHash distincts. Succès simulé avec seul PKG staplé, manifeste final et binaires comparés. Inversion, statut incohérent, avertissement, UUID, SHA-256, architecture ou CDHash erronés et échec du stapling refusés. |

La [première prévalidation](RELEASE.md#p523b-premiere-prevalidation) a confirmé
l’approbation de `apple-signing`, la lecture de la confirmation et le transfert
sur l’image `20261123.0387.2`, avec macOS 27.0.1 (26A434) et Xcode 27.2 (27B52).
L’absence de Go dans le `PATH` a interrompu le job avant le garde Python.
Le test structurel de préparation de Go échouait sur les trois définitions
de jobs macOS avant la correction. Après l’ajout de Go 1.27.5, 25 tests Apple,
4 tests du release guard, actionlint 1.7.12 et `git diff --check HEAD` passent.

La [prévalidation distante terminée le 12 décembre](RELEASE.md#p523b-prevalidation-acceptee)
a confirmé Go 1.27.5, Xcode 27.2 (27B52), `notarytool`, `stapler`, la
confirmation tardive du SHA et l’intégrité des archives. Le rerun a vérifié
le comportement combiné après retrait des trois variables. Le numéro de
tentative seul, la confirmation absente ou divergente et l’avance de `dev`
restent couverts en local. Le mainteneur a accepté ce périmètre et clôturé SEC-03.

### Qualification signée sur GitHub Actions

Le 12 décembre, le mainteneur a accepté la
[campagne avec les identités Apple](RELEASE.md#cloture-p523b) sur `1552d65`.
Les deux qualifications ont réussi sur les runners macOS ARM64 et Intel
natifs. Le PKG universel a été staplé et validé. L’attestation Apple
porte sur les trois fichiers finaux, distincts des quatre archives du
Snapshot ordinaire. Le contrôle local confirme les trois empreintes du
manifeste et les preuves publiques de `tickets.json`.

La qualification couvre ce snapshot sur les runners utilisés. Les versions
minimales de macOS, la première ouverture sous quarantaine sur système
propre, l’installation, la réinstallation, la mise à jour, la désinstallation,
la coexistence avec Homebrew et `v1.0.0-rc.1` restent à qualifier.

<a id="p53-installation"></a>

## P5.3a — Canaux d’installation, 13 décembre 2026

| Cible | Binaire et archive sélectionnée | Homebrew P5.3a | PKG et Go P5.3a |
| --- | --- | --- | --- |
| macOS ARM64 | Mach-O signé et attesté de `1552d65`. Exécution native depuis le Cask. | Homebrew 7.0.21 sur macOS 27.2.1, en préfixe temporaire. Installation, réinstallation, révisions de recette 1 → 2, désinstallation et refus des collisions réussis. Préfixe standard `/opt/homebrew` à exercer sur machine propre. | PKG d’origine inspecté et binaire universel extrait exécuté. `go install` distant du SHA `37f5df9` réussi avec Go 1.27.5. |
| macOS AMD64 | Mach-O signé et attesté de `1552d65`. Exécution native antérieure en P5.2.3b sur macOS 15.8.3. | Archive Intel et empreinte choisies par `brew fetch` depuis ARM64. Cycle natif et chemin partagé `/usr/local` encore à qualifier. Rosetta indisponible sur l’hôte de recette. | Tranche présente dans le PKG et inspectée. Installation PKG et `go install` Intel à exercer. |
| Linux ARM64 | ELF statique attesté de `1552d65`, architecture et métadonnées relues. La qualification native antérieure porte sur le Snapshot ordinaire. | Lecture du bloc Linux ARM64 par `brew fetch` et empreinte vérifiée. Installation native sous `/home/linuxbrew/.linuxbrew` à exercer. | `go install` natif à exercer. |
| Linux AMD64 | ELF statique attesté de `1552d65`, architecture et métadonnées relues. La qualification native antérieure porte sur le Snapshot ordinaire. | Lecture du bloc Linux Intel par `brew fetch` et empreinte vérifiée en P5.3a. Le cycle natif au préfixe standard a ensuite réussi en [P5.3b.2](#p53b2-native). | `go install` natif par SHA qualifié en [P5.3b.2](#p53b2-native). |

| Canal | Prérequis et portée |
| --- | --- |
| Binaire précompilé macOS | Les deux tranches du snapshot déclarent `minos 13.0` avec Go 1.27.5. La validation native signée sur macOS 15.8.3 date de P5.2.3b et macOS 27.2.1 a été utilisé ici. Tester macOS 13 avant d’annoncer ce plancher. |
| PKG macOS | Le produit déclare ARM64 et x86-64. Le code contenu exige au moins macOS 13 selon ses métadonnées. Le plancher Installer, l’installation avec reçu et l’ouverture en quarantaine restent à qualifier. Aucune VM macOS jetable appropriée n’a été identifiée pour ce lot. |
| Homebrew macOS | Prérequis du gestionnaire distincts. La documentation actuelle demande macOS 15 ou ultérieur sur matériel Apple Silicon officiellement pris en charge. Intel relève du Tier 3. La recette complète utilise le Cask Homebrew 7.0.21. |
| Homebrew Linux | Préfixe standard `/home/linuxbrew/.linuxbrew`. Le sélecteur d’archive fonctionne en simulation sur les deux architectures. Les prérequis Homebrew du système hôte s’ajoutent aux contraintes noyau et volume de Clisati. |
| `go install` | Le module déclare Go 1.26.0. La version effective de Go détermine en partie les contraintes du binaire produit. Réseau et Go servent à l’installation. Qualification distante sur macOS ARM64 avec Go 1.27.5. Rejouer avec le SHA publié du correctif puis au tag candidat. |

[Prérequis de Homebrew](https://docs.brew.sh/Installation) ·
[Homebrew sur Linux](https://docs.brew.sh/Homebrew-on-Linux) ·
[Contraintes du binaire et du stockage](#prérequis-système-et-parcours).

Le parcours d’installation Go, le binaire du Cask et le binaire extrait
du PKG ont passé la recette sous `sandbox-exec` sans réseau. Les contrôles
couvrent version et SHA affichés, aide et corpus anglais/français,
première réponse en CLI et en TUI sous PTY, persistance, relance et
repli sur l’ancien dossier `cli-drill` dans un HOME isolé. Le Cask a
préservé les octets des deux JSON v1 entre réinstallation, mise à jour et
retrait. Les trois documents de l’archive Homebrew étaient présents. Le
garde du PKG de recette a refusé fichier tiers, liens actif et pendant,
collision de notice et répertoire redirigé. La présence d’un reçu réel,
la montée et le retour arrière dans Installer et la première ouverture
sous quarantaine restent à éprouver.
[Recettes locales et suite](RELEASE.md#p53a-installation).

Le durcissement ajoute une condition au canal PKG. Le volume doit
appliquer la propriété et les chemins du payload et du reçu doivent
rester sous des répertoires root, sans écriture de groupe ou des autres
et sans ACL. Un préfixe Homebrew Intel ou Rosetta ouvert en écriture à
un non-root entraîne un refus. Les essais sur macOS 27.2.1 ont utilisé
un PKG de recette et des modes Unix et ACL réels d’une arborescence
temporaire. Le test d’installation privilégiée avec reçu réel reste
à mener en P5.3b.
[Frontières et limites du garde](RELEASE.md#p53-pkg-trust).

<a id="p53b1-native"></a>

## P5.3b.1 — Installation native sur Debian ARM64, 13 décembre 2026

VM ARM64 dédiée, Debian 13.8 Trixie, noyau `6.12.121+deb13-arm64`,
ext4, glibc 2.41. Homebrew prend en charge AArch64 sur Linux. Ses
conditions Tier 1 ciblent Ubuntu en support standard et les images
Homebrew prévues à cet effet. La qualification Clisati décrit cette
VM Debian. [Niveaux de support](https://docs.brew.sh/Support-Tiers).

| Canal | Installation et preuve native |
| --- | --- |
| Homebrew 7.0.21 | Préfixe `/home/linuxbrew/.linuxbrew`. Le Cask local `clisati-test` installe l’ELF AArch64 statique du snapshot ordinaire `1ef437e`, identique à l’exécutable de l’archive attestée. Version de snapshot et SHA complet affichés. Les notices accompagnent le binaire dans le Caskroom. La réinstallation, l’upgrade de recette 1 → 2, le retrait et les contrôles de collisions ont réussi. |
| `go install` avec Go 1.27.5 | Installation par SHA dans un `GOBIN` dédié. Le binaire Linux ARM64 affiche `v0.0.0-20261213140613-1ef437e1254a (SHA unknown)`. La pseudo-version et la somme de module figurent dans `go version -m`. Cette compilation ne contient pas de champ `vcs.revision`. |

Les deux canaux passent `install_smoke.py` en espace réseau Linux isolé
avec témoins TCP IPv4 et IPv6, sous le compte sans privilèges. Le contrôle
couvre l’aide, le corpus anglais/français, l’entraînement textuel et
la TUI sous PTY, la sortie et la restauration du terminal, les données
héritées et les préférences. Les deux JSON communs restent identiques
après les opérations d’installation et de retrait. L’upgrade de Cask
exerce deux révisions de recette contenant le même snapshot.

Qualification acceptée, relevé et générateur intégrés et publiés sur
`dev` à `1fa05f1`. Le contrôle final de la VM confirme l’absence
de Clisati dans les emplacements de recette et la conservation des deux
JSON, des attestations et des journaux. La VM reste accessible par SSH
avec Homebrew et Go installés.

La qualification Linux AMD64 est consignée en [P5.3b.2](#p53b2-native).
Les autres distributions ou planchers Linux, le cycle Homebrew et Installer
sur macOS propre et les canaux par tag candidat ou stable restent à qualifier.
[Procédure et preuves](RELEASE.md#p53b1-linux-arm64) ·
[Intégration sur dev](RELEASE.md#p53b1-integration).

<a id="p53b2-native"></a>

## P5.3b.2 — Ubuntu 24.04.5 LTS AMD64, qualification native acceptée

La qualification du 13 décembre 2026 sur
`5b065f541ac1a27ae282d4c9ce3cf4f2c03e9f37` a réussi 20/20 scénarios.
Runner GitHub hébergé AMD64 natif, Ubuntu 24.04.5 LTS et noyau
`7.0.0-1020-azure`.

| Canal | Preuve native |
| --- | --- |
| Homebrew 7.0.17 | Cask local `clisati-test` au préfixe `/home/linuxbrew/.linuxbrew`, avec l’archive AMD64 attestée du snapshot `1fa05f11b065970bac89fb9311f55b4ffec51055` (artefact `16686895520`). Confiance ciblée, refus du checksum erroné, installation, réinstallation, upgrade 1 → 2, collisions et retrait vérifiés. |
| `go install` avec Go 1.27.5 | Installation de ce même SHA dans un `GOBIN` dédié. ELF AMD64, pseudo-version `v0.0.0-20261213165944-1fa05f11b065` et somme du module vérifiés. |
| Exécution des deux canaux | Témoins IPv4/IPv6, trace `execve`, corpus EN/FR, TUI et restauration du terminal sous PTY, progression et préférences. Préservation des JSON synthétiques et nettoyage vérifiés. |

Les correctifs du parseur Go et du diagnostic Homebrew sont validés sur le
runner. P5.3b.2 est intégrée dans `dev` à `850aa08`. Les recettes ont utilisé
un tap local et un SHA Go précis. Les canaux publics par tag, les autres
distributions et les planchers Linux restent à qualifier.
[Run 49146306248, job 151182675224](https://github.com/benabot/clisati/actions/runs/49146306248/job/151182675224) ·
[Attestation 80612715](https://github.com/benabot/clisati/attestations/80612715) ·
[Procédure et bilan](RELEASE.md#p53b2-linux-amd64).

<a id="p53b3-native"></a>

## P5.3b.3 — macOS ARM64 et AMD64, qualification native acceptée

Le commit `6fa8a5c9b5258d62e7d32cdd997421d160e7b18d` a validé 20/20
scénarios par architecture au premier run. Les deux runners utilisaient
macOS 15.8.3 (24H241), Homebrew 7.0.19 et Go 1.27.5. La clôture est intégrée et
publiée sur `dev` à `c832a94`.
[Run 49154410145](https://github.com/benabot/clisati/actions/runs/49154410145).

| Cible native | Homebrew local | Go par SHA |
| --- | --- | --- |
| [ARM64, job 151208472888](https://github.com/benabot/clisati/actions/runs/49154410145/job/151208472888) | Cask `clisati-test` à `/opt/homebrew`, archive ARM64 signée de `1552d65`. | `go install` depuis `850aa08` dans un `GOBIN` dédié. |
| [Intel AMD64, job 151208473072](https://github.com/benabot/clisati/actions/runs/49154410145/job/151208473072) | Cask `clisati-test` à `/usr/local`, archive AMD64 signée de `1552d65`. | `go install` depuis `850aa08` dans un `GOBIN` dédié. |

La pseudo-version Go est `v0.0.0-20261213183327-850aa0803e65`. Le cycle
Homebrew, la signature et la notarisation, les collisions, la préservation des
fichiers et données synthétiques et le nettoyage ont été vérifiés sur les deux
cibles. Les deux canaux ont passé les parcours hors ligne sous `sandbox-exec`
avec témoins IPv4/IPv6 et TUI sous PTY. Les binaires Homebrew ont été exécutés
avec l’attribut `com.apple.quarantine` présent sur les runners.

Les deux archives Apple déclarent `minos 13.0` dans les Mach-O. La campagne
établit la compatibilité des recettes sur macOS 15.8.3. La compatibilité
effective avec macOS 13 reste à qualifier. Au 13 décembre 2026, Homebrew
classe les Mac Intel en Tier 3. Son Tier 1 sur Apple Silicon commence à
macOS 15 et exige du matériel Apple physique.
[Niveaux de support Homebrew](https://docs.brew.sh/Support-Tiers).

Le cycle PKG, Gatekeeper après téléchargement utilisateur, les collisions
PKG/Homebrew et les canaux publics relevaient de la qualification de la
candidate. Le bilan RC2 précise les environnements effectivement exercés.
[Procédure historique](RELEASE.md#p53b3-macos) ·
[Bilan RC2](RELEASE.md#qualification-publique-rc2).

<a id="p53b4-native"></a>

## P5.3b.4 — PKG macOS, état du 14 décembre 2026

| Environnement et objet | Résultat observé | Qualification ouverte |
| --- | --- | --- |
| macOS 27.2.1 (26B131) ARM64, PKG de `1552d65` | Attestation, signature Installer G2, notarisation, ticket staplé et évaluation Gatekeeper en mode installation vérifiés. Universel signé extrait exécuté hors ligne. Aucune quarantaine sur le PKG issu du ZIP récupéré par API. | Installation et retrait confirmés ensuite sur APFS isolé. |
| Même hôte, recettes de `c832a94` | Deux archives Darwin attestées, Go 1.27.5, tranches comparées après assemblage. Cinq produits non signés inspectés, cinq gardes sur fixtures. Universel extrait exécuté en ARM64 hors ligne. | Cycle avec reçus et BOM réels confirmé ensuite sur APFS isolé. |
| [macOS 15.8.3 ARM64](https://github.com/benabot/clisati/actions/runs/49257576546/job/151543037497) | Sur `cf1873d`, Installer a refusé la recette sur `/` à cause de `/usr/local/bin` en mode 0775. Job en échec. | Cycle sur préfixe fiable, coexistence réelle avec `/opt/homebrew` et retraits indépendants. |
| [macOS 15.8.3 Intel](https://github.com/benabot/clisati/actions/runs/49257576546/job/151543037966) | Même refus sur `/` avant et après installation du Cask. Cask préservé. Job en échec. | Cycle positif, collision au niveau du fichier et ordre PKG puis Homebrew si le préfixe le permet. |
| macOS 15.8.3, image APFS [ARM64](https://github.com/benabot/clisati/actions/runs/49264081312/job/151565176119) et [Intel](https://github.com/benabot/clisati/actions/runs/49264081312/job/151565175800) | Sur `e576c27`, les deux jobs échouent sur `hdiutil create -format UDRW` avant montage. | Création corrigée et vérifiée au run suivant. |
| macOS 15.8.3, image APFS [ARM64](https://github.com/benabot/clisati/actions/runs/49272947254/job/151595632665) et [Intel](https://github.com/benabot/clisati/actions/runs/49272947254/job/151595632242) | Sur `1805750`, création UDIF, montage, identification, propriétaires actifs, racine initialisée `root:wheel 0755`, détachement et suppression réussis. Échec de `--pkgs` avec code 1 avant `-volinfo`. | Admission et inventaire vérifiés au quatrième run. |
| macOS 27.2.1 ARM64, dossier temporaire vide | En lecture seule, `--pkgs` renvoie 1 sans sortie et `--pkgs-plist` renvoie 0 avec une liste vide. | Inventaire structuré vide confirmé ensuite sur APFS isolé sous macOS 15.8.3. |
| macOS 15.8.3 (24H241), image APFS [ARM64](https://github.com/benabot/clisati/actions/runs/49279931834/job/151619804453) et [Intel](https://github.com/benabot/clisati/actions/runs/49279931834/job/151619803810) | Sur `c91b309`, 27/27 scénarios par architecture. Les six PKG sont admis. Installations, cycle de versions, reçus et BOM réels, refus, exécution hors ligne, données synthétiques, retraits et nettoyage validés. Volume de démarrage préservé. | Qualification APFS clôturée et [intégrée dans `dev` à `8e379fc`](RELEASE.md#p53b4-integration). |

Les quatre campagnes ont validé les références et construit les cinq recettes
sur chaque architecture. Lors de la première, les volumes de démarrage
System et Data avaient un `st_dev` cohérent et la gestion
des propriétaires active. Le refus du préfixe non fiable et la
préservation du Cask Intel sur le volume de démarrage complètent les
[preuves sur APFS isolé](RELEASE.md#p53b4-cloture-apfs).

### Couverture du véritable PKG RC2 au 16 décembre 2026

| Environnement | Couverture établie |
| --- | --- |
| macOS 27.3 (26C62) ARM64, démarrage propre dans UTM | Téléchargement Safari avec quarantaine, Gatekeeper, installation, reçu, lancement, coexistence Homebrew à `/opt/homebrew`, refus ciblés et retraits préservant les données. Le mainteneur a confirmé l’installation graphique et le lancement dans Terminal.app. [Résultats UTM](RECETTE-PKG.md#resultats-utm-rc2). |
| macOS 15.8.3 (24H241) Intel, APFS isolé sur runner GitHub | Provenance, installation, reçu, lancement natif, retrait et détachement APFS validés. Le parcours sur démarrage Intel propre et la coexistence dans `/usr/local` restent hors de cette preuve. [Résultats Intel](RELEASE.md#p5-rc2-intel-49609962281). |
| Rosetta et macOS Ventura | L’exécution traduite et le cycle Installer sur macOS 13 n’ont pas été exercés. Les deux tranches du binaire déclarent `minos 13.0`. [Limites acceptées](DECISIONS.md#decision-cloture-p5). |

Les résultats historiques de 27/27 scénarios sur chaque architecture
restent acquis. La recette RC2 clôt P5 dans le périmètre ci-dessus.
Le véritable PKG stable sera vérifié avant l’approbation en P6.6.
[Clôture P5](RELEASE.md#cloture-p5) ·
[Vérification du PKG stable](RELEASE.md#verification-pkg-stable).

<a id="p53b5-checks"></a>

## P5.3b.5 — Préparation des taps Homebrew, 14 décembre 2026

| Environnement ou contrôle | Résultat |
| --- | --- |
| Homebrew local 7.0.21 | Version relevée, identique à la recette [Debian ARM64](#p53b1-native) et à la recette macOS ARM64 en préfixe isolé [P5.3a](#p53-installation). La syntaxe de confiance ciblée et les options de téléchargement sont disponibles. |
| Homebrew déjà qualifié en natif | 7.0.17 sur [Linux AMD64](#p53b2-native), 7.0.19 sur [macOS ARM64 et Intel](#p53b3-native), 7.0.21 sur [Linux ARM64](#p53b1-native). Les références de ces trois versions confirment la confiance ciblée, les blocs OS/CPU, le retrait du lien déclaré et les options de téléchargement. |
| GoReleaser OSS 2.20.6 | Exécutable local ARM64 identifié comme fourni par `homebrew/core`. `goreleaser check` réussit avec la publication désactivée. |
| Contrôles locaux sur fixtures | 15 tests du générateur et 5 tests du garde réussis. Les quatre URL versionnées sont contrôlées pour chaque tag synthétique stable et candidat. Couverture des archives manquantes ou altérées, de la provenance divergente, du refus des snapshots et des autorisations de canal. Les trois rendus synthétiques passent `ruby -c` avec Ruby 4.0.10. |

Les URL, attestations et installations natives du tap public candidat
ont été vérifiées sur les quatre cibles. Le tap stable suit sa propre
procédure à la publication de `v1.0.0`.
[Preuves Homebrew RC2](RELEASE.md#publication-homebrew-rc2) ·
[Procédure et critères de publication](RELEASE.md#p53b5-tap).

Le 14 décembre 2026, le tap stable public était initialisé et protégé sur
`main`. Les preuves CI et Snapshot du SHA de clôture et le ruleset du tap
sont consignés avec la [clôture de la préparation P5.3](RELEASE.md#p53-cloture-preparation).

<a id="p54-debian-native"></a>

## P5.4 — Paquets Debian directs, 14 décembre 2026

| Cible | Construction et inspection | Qualification native du paquet |
| --- | --- | --- |
| Debian 13.8 Trixie ARM64 | nFPM 2.49.2 sur macOS ARM64. Les quatre `.deb` de recette ont été inspectés avec dpkg 1.22.22 sur Debian. ELF AArch64 statique et octets du binaire attesté vérifiés. | Réussie dans la VM UTM `clisati-linux-arm64`, noyau `6.12.121+deb13-arm64`, glibc 2.41, APT 3.0.4. |
| Ubuntu 24.04.5 LTS AMD64 | Les quatre `.deb` inspectés en croisé sur Debian ARM64 ont ensuite été reconstruits à l’identique et inspectés nativement avec dpkg 1.22.6, readelf et Go 1.27.5. ELF x86-64 statique vérifié. | Réussie dès la première tentative sur runner GitHub hébergé, noyau `7.0.0-1018-aws`, glibc 2.39. |

Pour les deux architectures, `dpkg-deb` a lu l’enveloppe et le contrôle
et a extrait les fichiers. Les vérifications couvrent les membres exacts,
les propriétaires, les modes, l’absence de relations de dépendance et
l’égalité de chaque fichier avec sa référence. Les quatre versions ont
été relues dans le champ `Version` et comparées par `dpkg --compare-versions`.
Un second build macOS ARM64 à partir des mêmes entrées a reproduit les huit
fichiers octet pour octet. Les cinq tests ciblés couvrent notamment les
refus d’archives et d’attestations non conformes et le contrôle
d’autorisation du workflow. `actionlint` et la vérification de syntaxe
du `preinst` ont réussi.
[Provenance, métadonnées et SHA-256](RELEASE.md#p54-debian).

Sur Debian ARM64, installation directe avec `dpkg -i`, réinstallation
identique avec APT, trois montées successives, refus APT en mode `-y`
sans `--allow-downgrades`, rétrogradation APT avec accord explicite et
rétrogradation directe dpkg avec avertissement. `apt-get remove`, la
réinstallation avec APT et la purge ont réussi. APT a lu le fichier
local sans transfert réseau ni installation de dépendance. Chaque
version installée a été vérifiée contre le statut dpkg et le payload
attesté. La recette de collision a préservé un fichier étranger et un
lien symbolique après refus du `preinst`. Le conflit avec un autre paquet
a été exercé avec une base dpkg privée.

Le test hors ligne du binaire Debian installé a réussi sous un utilisateur
non privilégié, avec témoins TCP IPv4 et IPv6 accessibles hors de l’espace
réseau et inaccessibles dedans. L’aide et le corpus EN/FR, l’entraînement,
la progression, les préférences, la TUI sous PTY et la restauration du
terminal ont été vérifiés. La réponse incorrecte n’a créé aucun marqueur
et la trace `execve` ne montre que Clisati. Les canaux Debian, Homebrew
local et Go ont été lancés par chemin absolu et sélectionnés en permutant
le `PATH`. Ils ont relu les mêmes fichiers de progression et de
préférences synthétiques, qui ont gardé leurs empreintes. Le retrait
Debian a préservé les deux autres exécutables. Le retrait Homebrew a
laissé le binaire Go utilisable jusqu’à son propre retrait.

Le contrôle final a relevé l’absence de Clisati dans dpkg et dans les
emplacements Debian, Homebrew et Go testés, ainsi que l’absence du Cask
et du tap temporaires. La VM reste disponible avec Homebrew 7.0.21, Go
1.27.5 et les outils de recette. Les relevés P5.3b.1 sont toujours présents.
P5.4 conserve ses journaux et ses données synthétiques dans
`/home/tioneb/clisati-p54-debian.DRz3F6nG/final/`.

Sur Ubuntu AMD64, le runner a vérifié nFPM 2.49.2 par SHA-256, puis
l’archive du snapshot attesté de `1f31318`. Le SHA-256 du binaire est
`2831dc5c8f77b9a5c262cec951f51f92633ca652810cf8054910b319668c1e25`.
Les journaux confirment les métadonnées Go et les notices des 23 modules,
ainsi que l’ordre des versions Debian de recette et des exemples de
release. Dans une base privée, dpkg a remplacé un fichier non géré
et refusé un fichier appartenant à un autre paquet. Le `preinst` a
refusé sans les modifier un fichier non géré et un lien symbolique
occupant tour à tour `/usr/bin/clisati`.

Le cycle AMD64 a couvert l’installation avec `dpkg -i`, la
réinstallation identique avec APT, les trois mises à niveau, le refus
de rétrograder en mode APT `-y` sans `--allow-downgrades`, puis le
succès avec cet accord explicite et le succès direct avec dpkg,
avec avertissement. Le retrait, l’installation à nouveau depuis
le fichier local avec APT et la purge ont réussi. APT a indiqué zéro
octet à télécharger. Sous réseau isolé, le binaire installé a passé
l’aide et le corpus EN/FR, l’entraînement, la progression, les
préférences, la TUI sous PTY et la restauration du terminal. Les
témoins TCP IPv4 et IPv6 confirmaient l’isolement. La réponse
incorrecte n’a créé aucun marqueur et la trace `execve` ne montre
que Clisati. Les empreintes des deux JSON synthétiques ont été
préservées. Les essais de coexistence avec Homebrew et Go relèvent
de la recette ARM64. [Journaux du job AMD64](https://github.com/benabot/clisati/actions/runs/49333216324/job/151807820869).

Lintian était indisponible sur la VM ARM64. La page de manuel et le
changelog du paquet restent hors des preuves acquises. La validation
native couvre Debian 13.8 sur ARM64 et Ubuntu 24.04.5 LTS sur AMD64.
Les paquets issus du tag candidat restent à construire, attester et
qualifier. [Clôture technique](RELEASE.md#p54-cloture-native).
