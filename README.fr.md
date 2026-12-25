<h1 align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="docs/assets/brand/clisati-readme-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="docs/assets/brand/clisati-readme-light.svg">
    <img src="docs/assets/brand/clisati-readme-light.svg" alt="Clisati — Make your terminal second nature." width="640">
  </picture>
</h1>

<p align="center">
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-blue.svg" alt="Licence MIT"></a>
  <a href="https://github.com/benabot/clisati/releases/tag/v1.0.0-rc.2"><img src="https://img.shields.io/badge/version-v1.0.0--rc.2-0969da" alt="Version candidate publique v1.0.0-rc.2"></a>
  <br>
  macOS · Linux · Conçu pour le hors-ligne
</p>

<h2 align="center">Apprenez le terminal par la pratique.</h2>

<p align="center">
  <strong>Ne mémorisez plus simplement les commandes.<br>
  Développez de véritables automatismes.</strong>
</p>

<p align="center">
  Un outil d’entraînement interactif et hors ligne pour les
  développeurs et les passionnés du terminal. Pratiquez les commandes
  Unix, les raccourcis Bash et Zsh, Git et les outils CLI modernes
  à travers des exercices concrets.
</p>

<p align="center">
  <strong>446 exercices · 13 chapitres · 3 niveaux · EN/FR</strong>
  <br>
  Open source · Sans compte · Sans télémétrie
</p>

<p align="center">
  <a href="#installation"><strong>Installer</strong></a> · <a href="#démarrage-rapide">Démarrage rapide</a> · <a href="#documentation-et-feuille-de-route">Documentation</a>
  <br>
  <a href="README.md" hreflang="en">English</a> · <strong>Français</strong>
</p>

![Une séance d’entraînement Clisati dans le terminal, avec un exercice et sa correction.](docs/assets/demo/signature/clisati-demo.gif)

*Les démonstrations montrent l’interface anglaise de la RC2 publique.*

## Pourquoi Clisati ?

Connaître une commande et la retrouver au bon moment sont deux choses
différentes. Avec Clisati, vous répétez des tâches courantes, obtenez une
correction immédiate et comprenez vos erreurs. Vous progressez à votre
rythme, directement dans le terminal.

## Fonctionnalités

- **Commandes en situation** dans des scénarios simulés, avec une correction et une explication après chaque réponse.
- **Capture réelle des raccourcis.** Tapez les raccourcis Bash et Zsh compatibles dans un terminal capable de transmettre les touches. [Voir la capture d’un raccourci](docs/assets/demo/signature/clisati-keyboard-shortcuts.gif).
- **QCM** pour vérifier votre compréhension des commandes, des notions et des outils.
- **Apprendre et Réviser.** Travaillez les exercices encore à acquérir ou retrouvez les exercices éligibles dans un ordre aléatoire.
- **Trois niveaux de difficulté** du débutant à l’avancé, en passant par l’intermédiaire.
- **Suivi local.** Retrouvez vos acquis et le nombre de chapitres pratiqués. [Voir le suivi de progression](docs/assets/demo/signature/clisati-learning-progress-short.gif).
- **Modules CLI facultatifs** pour des outils comme `fd`, `fzf` et `zoxide`.
- **Entraînement hors ligne**, sans connexion, sans compte et sans télémétrie.
- **Interface et exercices en français et en anglais**, avec une progression commune.

<p align="center">
  <a href="docs/assets/demo/signature/clisati-quiz.webp">
    <img src="docs/assets/demo/signature/clisati-quiz.webp" alt="Un QCM de Clisati demande quelle touche fait avancer d’un écran dans less." width="640">
    <br>
    Voir le QCM en taille réelle
  </a>
</p>

## Ce que vous pouvez apprendre

- **Unix, shell et Git.** Manipulez les fichiers et leurs permissions, les tubes et redirections, les processus et l’environnement. Apprenez à rechercher et traiter du texte, ainsi que les bases de Git.
- **Raccourcis Bash et Zsh.** Déplacez le curseur, retouchez une ligne de commande et retrouvez une saisie dans l’historique.
- **Outils CLI modernes.** Naviguez, recherchez et sélectionnez des résultats, lisez et éditez des fichiers, pratiquez Markdown et explorez les outils d’historique du shell et d’interface Git.

[Parcourir les 13 chapitres](docs/CURRICULUM.md#bilan-par-chapitre).

## Installation

La version candidate publique est **v1.0.0-rc.2**. Les exemples ci-dessous
utilisent cette version. La
[page de la prérelease](https://github.com/benabot/clisati/releases/tag/v1.0.0-rc.2)
fournit les téléchargements et le manifeste SHA-256.

### Prérequis

- **macOS ou Linux**, sur ARM64 ou AMD64 (x86-64). La
  [matrice de compatibilité](docs/COMPATIBILITY.md) détaille les systèmes
  testés, le comportement du terminal et les conditions de sauvegarde
  liées au système de fichiers.
- **Un terminal compatible** pour l’interface à menus et la capture réelle
  des raccourcis. La capture dépend de ce que transmettent le clavier et le
  terminal. Utilisez `NO_COLOR=1` pour désactiver les couleurs et
  `clisati train` pour vous entraîner en mode textuel.
- **Un répertoire local accessible en écriture** pour les préférences et la
  progression.

### Homebrew

Utilisez le [tap candidat](https://github.com/benabot/homebrew-clisati-rc)
sur macOS ou Linux avec Homebrew configuré pour votre plateforme.

```sh
brew install --cask benabot/clisati-rc/clisati-rc
clisati --version
```

Si Homebrew demande d’accorder la confiance, examinez le tap et utilisez la
commande affichée dans l’invite pour ce seul cask.

### Archives macOS et Linux

Téléchargez l’archive `.tar.gz` correspondant à votre système et à votre
architecture. Les archives macOS contiennent des exécutables signés et
notarisés.

| Système | ARM64 | AMD64 |
| --- | --- | --- |
| macOS | [Puce Apple](https://github.com/benabot/clisati/releases/download/v1.0.0-rc.2/clisati_v1.0.0-rc.2_darwin_arm64.tar.gz) | [Intel](https://github.com/benabot/clisati/releases/download/v1.0.0-rc.2/clisati_v1.0.0-rc.2_darwin_amd64.tar.gz) |
| Linux | [ARM64](https://github.com/benabot/clisati/releases/download/v1.0.0-rc.2/clisati_v1.0.0-rc.2_linux_arm64.tar.gz) | [AMD64](https://github.com/benabot/clisati/releases/download/v1.0.0-rc.2/clisati_v1.0.0-rc.2_linux_amd64.tar.gz) |

Avant d’extraire l’archive, comparez son SHA-256 à
[`checksums.txt`](https://github.com/benabot/clisati/releases/download/v1.0.0-rc.2/checksums.txt).
Sur un Mac à puce Apple, calculez la somme depuis le dossier de téléchargement.

```sh
shasum -a 256 clisati_v1.0.0-rc.2_darwin_arm64.tar.gz
```

Une fois la somme confirmée, extrayez l’archive et vérifiez l’exécutable.

```sh
tar -xzf clisati_v1.0.0-rc.2_darwin_arm64.tar.gz
./clisati --version
```

Adaptez le nom de fichier sur les autres systèmes. Sur Linux, `sha256sum`
calcule la somme. Lancez `./clisati` depuis le dossier d’extraction ou placez
le binaire dans un répertoire du `PATH` pour utiliser `clisati` de partout.

### Paquets Debian avec APT

Téléchargez le fichier `.deb` pour
[ARM64](https://github.com/benabot/clisati/releases/download/v1.0.0-rc.2/clisati_1.0.0-rc.2_arm64.deb)
ou [AMD64](https://github.com/benabot/clisati/releases/download/v1.0.0-rc.2/clisati_1.0.0-rc.2_amd64.deb)
et vérifiez son SHA-256 dans le manifeste de la prérelease. Depuis le dossier
de téléchargement sur Debian ou Ubuntu, passez le chemin local à APT.
Cet exemple utilise ARM64.

```sh
sudo apt install ./clisati_1.0.0-rc.2_arm64.deb
clisati --version
```

La version affichée par APT est `1.0.0~rc.2`. Les paquets sont distribués
individuellement sur GitHub Releases.

### Installation avec Go

Utilisez Go 1.26.0 ou ultérieur, de préférence le dernier correctif d’une
version maintenue. Vérifiez que le répertoire des binaires Go est dans votre
`PATH`.

```sh
go install github.com/benabot/clisati/cmd/clisati@v1.0.0-rc.2
clisati --version
```

La version affichée est `v1.0.0-rc.2`. Un binaire compilé depuis le proxy
de modules Go peut afficher `SHA unknown`.

### Compilation depuis les sources

Avec la même version minimale de Go et Git, compilez depuis le tag RC2.
La première compilation peut nécessiter le téléchargement des dépendances.

```sh
git clone --branch v1.0.0-rc.2 --single-branch https://github.com/benabot/clisati.git
cd clisati
go build -mod=readonly -o clisati ./cmd/clisati
./clisati --version
```

Une compilation directe affiche `dev` et le SHA Git si disponible. Lancez
`./clisati` depuis ce dossier.

### Installateur macOS et version stable v1.0.0

Le `.pkg` de RC2 est réservé à la qualification. La version stable **v1.0.0**
prévoit un `.pkg` public signé et notarisé pour Mac à puce Apple et Intel,
après vérification de l’installation du paquet exact de la version stable.
Vous pourrez l’ouvrir dans Installateur macOS dès sa mise en ligne. La stable
prévoit aussi des archives, des paquets Debian en téléchargement direct, le
module Go versionné, les sources et le canal Homebrew distinct `benabot/tap`.

<a id="première-séance"></a>

## Démarrage rapide

1. Lancez `clisati` (ou `./clisati` si vous l’avez gardé dans le dossier courant).
   Pour passer l’interface en français, utilisez `clisati prefs --language fr` avant
   de lancer la séance.
2. Choisissez **Commencer** et appuyez sur Entrée. Saisissez une commande et
   validez pour lire la correction et l’explication. Appuyez de nouveau sur
   Entrée pour continuer.
3. Choisissez **Parcourir les chapitres** pour changer de leçon ou **Raccourcis
   clavier** pour essayer la capture réelle dans un terminal compatible.
   Consultez vos résultats dans **Ma progression**.

```sh
clisati chapters
clisati train
clisati train 00-premiers-pas --mode review
clisati stats
clisati prefs --language fr
```

Remplacez `clisati` par `./clisati` dans ces exemples si vous utilisez un
binaire local hors de votre `PATH`.

## Confidentialité et sécurité

Clisati vérifie les réponses sous forme de texte. Il n’exécute jamais les
commandes que vous saisissez pour un exercice. Les leçons sont embarquées et
vos préférences et votre progression restent sur votre appareil.
L’entraînement ne demande aucun compte et n’envoie aucune télémétrie.

Le binaire précompilé fonctionne sans Go, sans shell particulier et sans les outils facultatifs enseignés.

## Documentation et feuille de route

[Compatibilité](docs/COMPATIBILITY.md) · [Galerie de démonstrations](docs/DEMONSTRATIONS.md) ·
[Feuille de route](TODO.md#lancement-public-p3-p6) · [Versions](https://github.com/benabot/clisati/releases)

Le [Wiki bilingue](https://github.com/benabot/clisati/wiki/Accueil) est publié.

## Contribution

Pour signaler un problème ou proposer un changement, ouvrez un
[ticket](https://github.com/benabot/clisati/issues). Pour une anomalie,
précisez la version de Clisati, votre plateforme et les étapes pour la
reproduire. Pour un signalement de sécurité, suivez la
[politique de sécurité](SECURITY.md).

## Licence

Clisati est distribué sous [licence MIT](LICENSE), © 2026 Benoît Abot.
Les composants tiers conservent leurs licences. Consultez les
[notices tierces](THIRD_PARTY_NOTICES.md).
