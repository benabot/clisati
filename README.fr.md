[English](README.md) · **Français**

<h1>
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="docs/assets/brand/clisati-readme-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="docs/assets/brand/clisati-readme-light.svg">
    <img src="docs/assets/brand/clisati-readme-light.svg" alt="Clisati — Make your terminal second nature." width="640">
  </picture>
</h1>

**Apprenez le terminal par la pratique.** Entraînez-vous aux commandes Unix,
aux raccourcis Bash et Zsh, à Git et aux outils CLI modernes dans des séances
courtes et guidées. Clisati corrige les commandes saisies comme du texte et
explique la réponse. Les leçons et l’interface sont disponibles en français
et en anglais.

[![Licence MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
[Version candidate publique v1.0.0-rc.2](https://github.com/benabot/clisati/releases/tag/v1.0.0-rc.2) ·
[Installer](#installation) · [Première séance](#première-séance)

[![Un exercice corrigé dans Clisati, avec la réponse pwd et son explication.](docs/assets/demo/clisati-corrected-exercise.png)](docs/assets/demo/clisati-corrected-exercise.png)

<details>
<summary>Lancer la démonstration RC2 de 19 secondes</summary>

[![Clisati ouvre Premiers pas Unix, corrige les réponses pwd et ls, puis explique chacune.](docs/assets/demo/clisati-demo.gif)](docs/assets/demo/clisati-demo.gif)

</details>

## Prérequis

- **macOS ou Linux**, sur ARM64 ou AMD64 (x86-64). La
  [matrice de compatibilité](docs/COMPATIBILITY.md) détaille les systèmes
  testés, le comportement du terminal et les conditions de sauvegarde
  liées au système de fichiers.
- **Un terminal compatible** pour l’interface à menus et la capture réelle
  des raccourcis. La capture dépend de ce que transmettent le clavier et le
  terminal. Utilisez `NO_COLOR=1` pour désactiver les couleurs et
  `clisati train` pour vous entraîner en mode textuel.
- **Un répertoire local accessible en écriture** pour les préférences et la
  progression. Clisati s’appuie sur les bibliothèques système et son corpus
  embarqué. Le binaire précompilé fonctionne hors ligne, sans shell
  particulier, sans installation de Go, sans les outils enseignés et sans
  télémétrie.

## Installation

La version candidate publique est **v1.0.0-rc.2**. Les exemples ci-dessous
utilisent cette version. La
[page de la prérelease](https://github.com/benabot/clisati/releases/tag/v1.0.0-rc.2)
fournit les téléchargements et le manifeste SHA-256.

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

## Première séance

1. Lancez `clisati` (ou `./clisati` si vous l’avez gardé dans le dossier courant).
   Pour afficher l’interface en français, utilisez d’abord
   `clisati prefs --language fr`.
2. Choisissez **Commencer** et appuyez sur Entrée. Clisati ouvre le premier
   chapitre textuel éligible. Saisissez une commande et validez pour lire la
   correction et l’explication. Appuyez de nouveau sur Entrée pour continuer.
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
binaire local hors de votre `PATH`. Dans **Préférences**, choisissez la langue,
le niveau par défaut et les modules CLI optionnels. Les séances courtes
proposent jusqu’à six exercices. **Apprendre** cible les exercices encore à
acquérir. **Réviser** mélange les exercices éligibles. Votre progression est
enregistrée localement et partagée entre les deux langues.

## Parcours d’apprentissage

Le corpus embarqué propose **446 exercices bilingues en 13 chapitres**,
dont **99 QCM** et **18 exercices de capture réelle de raccourcis**.

| Famille | Chapitres |
| --- | --- |
| Fondamentaux Unix et shell | Premiers pas Unix · Git essentiel · Flux du shell · Fichiers et permissions · Processus et environnement · Recherche et traitement de texte Unix |
| Raccourcis clavier | Édition de ligne dans Bash et Zsh |
| Outils CLI modernes et macOS | Navigation avec les outils CLI · Historique et interface Git · Rechercher et sélectionner · Lire et inspecter des fichiers · Éditer des fichiers dans le terminal · Markdown pratique dans le terminal |

## Documentation et contribution

Le [Wiki bilingue](TODO.md#p63-wiki) est en préparation. Consultez le
[programme pédagogique](docs/CURRICULUM.md) pour les parcours et la
[galerie de démonstrations](docs/DEMONSTRATIONS.md) pour les GIF de
raccourcis et de progression, ainsi que les captures de chapitres, de QCM et
de préférences.

Pour signaler un problème ou proposer un changement, ouvrez un
[ticket](https://github.com/benabot/clisati/issues) avec la version de Clisati,
votre plateforme et les étapes de reproduction. Pour un signalement de
sécurité, suivez la [politique de sécurité](SECURITY.md).

## Licence

Clisati est distribué sous [licence MIT](LICENSE), © 2026 Benoît Abot.
Les composants tiers conservent leurs licences. Consultez les
[notices tierces](THIRD_PARTY_NOTICES.md).
