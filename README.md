<h1 align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="docs/assets/brand/clisati-readme-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="docs/assets/brand/clisati-readme-light.svg">
    <img src="docs/assets/brand/clisati-readme-light.svg" alt="Clisati — Make your terminal second nature." width="640">
  </picture>
</h1>

<p align="center">
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-blue.svg" alt="MIT License"></a>
  <a href="https://github.com/benabot/clisati/releases/tag/v1.0.0-rc.2"><img src="https://img.shields.io/badge/release-v1.0.0--rc.2-0969da" alt="Public prerelease v1.0.0-rc.2"></a>
  <br>
  macOS · Linux · Offline-first
</p>

<h2 align="center">Learn the terminal by doing.</h2>

<p align="center"><strong>Stop memorizing commands. Start building muscle memory.</strong></p>

<p align="center">
  An interactive, offline terminal trainer for developers and
  command-line enthusiasts. Practice Unix commands, Bash and Zsh
  shortcuts, Git, and modern CLI tools through hands-on exercises.
</p>

<p align="center">
  <strong>446 exercises · 13 chapters · 3 difficulty levels · EN/FR</strong>
  <br>
  Open source · No account · No telemetry
</p>

<p align="center">
  <a href="#installation"><strong>Install</strong></a> · <a href="#quick-start">Quick start</a> · <a href="#documentation-and-roadmap">Documentation</a>
  <br>
  <strong>English</strong> · <a href="README.fr.md" hreflang="fr">Français</a>
</p>

![A Clisati training session in the terminal, with an exercise and its correction.](docs/assets/demo/signature/clisati-demo.gif)

*The demonstrations show the English interface of the public RC2.*

## Why Clisati?

Knowing what a command does is one skill. Recalling it when you need it is
another. Clisati gives you a place to practice both. Work through familiar
tasks, get immediate feedback, and learn from your mistakes. Every session
takes place in your terminal, at your own pace.

## Features

- **Hands-on command practice** in simulated scenarios, with feedback and an explanation after each answer.
- **Live shortcut capture.** Press compatible Bash and Zsh shortcuts in a terminal that can send the keys. [Watch shortcut capture](docs/assets/demo/signature/clisati-keyboard-shortcuts.gif).
- **Multiple-choice questions** to check your understanding of commands, concepts, and tools.
- **Learn and Review.** Focus on exercises you haven't mastered, or revisit eligible exercises in a shuffled session.
- **Three difficulty levels** from beginner through intermediate to advanced.
- **Local progress tracking.** See what you've mastered and how many chapters you've practiced. [Watch progress tracking](docs/assets/demo/signature/clisati-learning-progress-short.gif).
- **Optional CLI modules** for tools such as `fd`, `fzf`, and `zoxide`.
- **Offline by design.** Train without an internet connection, an account, or telemetry.
- **English and French** interface and exercises, with shared progress.

<p align="center">
  <a href="docs/assets/demo/signature/clisati-quiz.webp">
    <img src="docs/assets/demo/signature/clisati-quiz.webp" alt="A Clisati quiz asks which key advances one screen in less." width="640">
    <br>
    View the full-size quiz
  </a>
</p>

## What you can learn

- **Unix, shell, and Git.** Get comfortable with files and permissions, pipes and redirections, processes and environment variables, text search and processing, and Git essentials.
- **Bash and Zsh shortcuts.** Move the cursor, edit a command line, and find earlier commands in your history.
- **Modern CLI tools.** Navigate directories, search and select results, read and edit files, work with Markdown, and explore tools for shell history and Git.

[Explore all 13 chapters](docs/CURRICULUM.md#bilan-par-chapitre).

## Installation

The public candidate is **v1.0.0-rc.2**. The steps below use that version.
The [release page](https://github.com/benabot/clisati/releases/tag/v1.0.0-rc.2)
provides the downloads and their SHA-256 manifest.

### Requirements

- **macOS or Linux**, on ARM64 or AMD64 (x86-64). See the
  [compatibility matrix](docs/COMPATIBILITY.md) for tested systems, terminal
  behavior and filesystem requirements for saving progress.
- **A compatible terminal** for the menu interface and live shortcut capture.
  Capture depends on what your keyboard and terminal transmit. Use
  `NO_COLOR=1` for monochrome output and `clisati train` for text training.
- **A writable local data directory** for preferences and progress.

### Homebrew

Install from the [candidate tap](https://github.com/benabot/homebrew-clisati-rc)
on macOS or Linux with Homebrew set up for your platform.

```sh
brew install --cask benabot/clisati-rc/clisati-rc
clisati --version
```

If Homebrew prompts for trust, review the tap and grant trust to this specific
cask using the command in its prompt.

### macOS and Linux archives

Download the `.tar.gz` for your system and architecture. The macOS archives
contain signed and notarized executables.

| System | ARM64 | AMD64 |
| --- | --- | --- |
| macOS | [Apple silicon](https://github.com/benabot/clisati/releases/download/v1.0.0-rc.2/clisati_v1.0.0-rc.2_darwin_arm64.tar.gz) | [Intel](https://github.com/benabot/clisati/releases/download/v1.0.0-rc.2/clisati_v1.0.0-rc.2_darwin_amd64.tar.gz) |
| Linux | [ARM64](https://github.com/benabot/clisati/releases/download/v1.0.0-rc.2/clisati_v1.0.0-rc.2_linux_arm64.tar.gz) | [AMD64](https://github.com/benabot/clisati/releases/download/v1.0.0-rc.2/clisati_v1.0.0-rc.2_linux_amd64.tar.gz) |

Before extracting, compare the file's SHA-256 with
[`checksums.txt`](https://github.com/benabot/clisati/releases/download/v1.0.0-rc.2/checksums.txt).
For example, on Apple silicon, run these steps from the download directory.

```sh
shasum -a 256 clisati_v1.0.0-rc.2_darwin_arm64.tar.gz
```

Once the hash matches, extract and check the executable.

```sh
tar -xzf clisati_v1.0.0-rc.2_darwin_arm64.tar.gz
./clisati --version
```

Use the selected filename on other systems. On Linux, `sha256sum` computes
the hash. Run `./clisati` from the extracted directory, or put the binary in
a directory on your `PATH` to use `clisati` from anywhere.

### Debian packages with APT

Download the local `.deb` for
[ARM64](https://github.com/benabot/clisati/releases/download/v1.0.0-rc.2/clisati_1.0.0-rc.2_arm64.deb)
or [AMD64](https://github.com/benabot/clisati/releases/download/v1.0.0-rc.2/clisati_1.0.0-rc.2_amd64.deb)
and verify its SHA-256 against the release manifest. From the download directory
on Debian or Ubuntu, give APT the local path. The example uses ARM64.

```sh
sudo apt install ./clisati_1.0.0-rc.2_arm64.deb
clisati --version
```

The version shown by APT is `1.0.0~rc.2`. GitHub Releases hosts the
individual packages.

### Go install

Use Go 1.26.0 or later, preferably a current patch of a supported Go release.
Make sure your Go binary directory is on your `PATH`.

```sh
go install github.com/benabot/clisati/cmd/clisati@v1.0.0-rc.2
clisati --version
```

The version is `v1.0.0-rc.2`. A build from the Go module proxy can report
`SHA unknown`.

### Build from source

With the same Go requirement and Git, build from the RC2 tag. The first build
may need to download dependencies.

```sh
git clone --branch v1.0.0-rc.2 --single-branch https://github.com/benabot/clisati.git
cd clisati
go build -mod=readonly -o clisati ./cmd/clisati
./clisati --version
```

A direct build reports `dev` and the Git SHA when available. Run `./clisati`
from this directory.

### macOS Installer and stable v1.0.0

The RC2 `.pkg` is a private qualification artifact. Stable **v1.0.0** is
planned to offer a public signed and notarized `.pkg` for Apple silicon and
Intel, after the exact stable package passes its installation checks. Open
that package with macOS Installer once it appears on the stable release page.
The stable release is also planned to provide archives, direct Debian packages,
the versioned Go module, source and the separate `benabot/tap` Homebrew channel.

<a id="first-session"></a>

## Quick start

1. Run `clisati` (or `./clisati` if you kept it in the current directory).
2. Choose **Start training** and press Enter to begin. Type a command answer and
   press Enter to see the correction and explanation. Press Enter again to continue.
3. Choose **Browse chapters** to pick a different lesson or **Keyboard
   shortcuts** to try live capture in a compatible terminal. Review your
   results in **My progress**.

```sh
clisati chapters
clisati train
clisati train 00-premiers-pas --mode review
clisati stats
clisati prefs --language en
```

Replace `clisati` with `./clisati` in these examples if you are running a
local binary outside your `PATH`.

## Privacy & Safety

Clisati checks exercise answers as text. It never executes the commands
you submit. The lessons are built in, and your progress and preferences
stay on your device. Training requires no account and sends no telemetry.

The prebuilt app runs without Go, a specific shell, or the optional tools in the lessons.

## Documentation and roadmap

[Compatibility](docs/COMPATIBILITY.md) · [Media gallery](docs/DEMONSTRATIONS.md) ·
[Roadmap](TODO.md#lancement-public-p3-p6) · [Releases](https://github.com/benabot/clisati/releases)

The [bilingual Wiki](https://github.com/benabot/clisati/wiki/Home) is published.

## Contributing

To report a problem or propose a change, open an
[issue](https://github.com/benabot/clisati/issues). For bug reports, include
your Clisati version, platform, and the steps to reproduce the issue.
For security reports, follow the [security policy](SECURITY.md).

## License

Clisati is licensed under the [MIT License](LICENSE), © 2026 Benoît Abot.
Third-party components retain their licenses. See the
[third-party notices](THIRD_PARTY_NOTICES.md).
