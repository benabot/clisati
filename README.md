**English** · [Français](README.fr.md)

<h1>
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="docs/assets/brand/clisati-readme-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="docs/assets/brand/clisati-readme-light.svg">
    <img src="docs/assets/brand/clisati-readme-light.svg" alt="Clisati — Make your terminal second nature." width="640">
  </picture>
</h1>

**Learn the terminal by doing.** Practice Unix commands, Bash and Zsh shortcuts,
Git and modern CLI tools in short, guided sessions. Clisati checks typed commands
as text and explains the answer. The lessons and interface are available in
English and French.

[![MIT License](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
[Public release candidate v1.0.0-rc.2](https://github.com/benabot/clisati/releases/tag/v1.0.0-rc.2) ·
[Install](#installation) · [First session](#first-session)

[![A corrected Clisati exercise showing the pwd answer and its explanation.](docs/assets/demo/clisati-corrected-exercise.png)](docs/assets/demo/clisati-corrected-exercise.png)

<details>
<summary>Play the 19-second RC2 demo</summary>

[![Clisati opens Unix first steps, checks pwd and ls, and explains each answer.](docs/assets/demo/clisati-demo.gif)](docs/assets/demo/clisati-demo.gif)

</details>

## Requirements

- **macOS or Linux**, on ARM64 or AMD64 (x86-64). See the
  [compatibility matrix](docs/COMPATIBILITY.md) for tested systems, terminal
  behavior and filesystem requirements for saving progress.
- **A compatible terminal** for the menu interface and live shortcut capture.
  Capture depends on what your keyboard and terminal transmit. Use
  `NO_COLOR=1` for monochrome output and `clisati train` for text training.
- **A writable local data directory** for preferences and progress. Clisati
  uses the system runtime and its built-in corpus. The prebuilt binary runs
  offline, requires no specific shell, Go installation or CLI tool from the
  lessons, and sends no telemetry.

## Installation

The public candidate is **v1.0.0-rc.2**. The steps below use that version.
The [release page](https://github.com/benabot/clisati/releases/tag/v1.0.0-rc.2)
provides the downloads and their SHA-256 manifest.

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

## First session

1. Run `clisati` (or `./clisati` if you kept it in the current directory).
2. Choose **Start training** and press Enter. Clisati opens the first eligible
   text chapter. Type a command answer and press Enter to see the correction
   and explanation. Press Enter again to continue.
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
local binary outside your `PATH`. In **Preferences**, choose a language, a
default difficulty and optional CLI modules. Short sessions contain up to six
exercises. **Learn** focuses on exercises you have yet to master. **Review**
shuffles eligible exercises. Your progress is saved locally and shared across
both languages.

## What you can practice

The built-in corpus contains **446 bilingual exercises in 13 chapters**,
including **99 multiple-choice questions** and **18 live shortcut exercises**.

| Family | Chapters |
| --- | --- |
| Unix & Shell Fundamentals | Unix first steps · Git Essentials · Shell Streams · Files and Permissions · Processes and Environment · Unix Search and Text Processing |
| Keyboard Shortcuts | Line editing in Bash and Zsh |
| Modern CLI & macOS | Navigating with CLI tools · Shell history and Git interfaces · Searching and selecting · Read and Inspect Files · Edit Files in the Terminal · Practical Markdown in the Terminal |

## Documentation and contributions

The [bilingual Wiki](TODO.md#p63-wiki) is in preparation. See the
[curriculum](docs/CURRICULUM.md) for the learning paths and the
[media gallery](docs/DEMONSTRATIONS.md) for shortcut and progress demos,
chapter screenshots, multiple-choice questions and preferences.

To report a problem or propose a change, open an
[issue](https://github.com/benabot/clisati/issues) with your Clisati version,
platform and reproduction steps. Use the [security policy](SECURITY.md) for
security reports.

## License

Clisati is licensed under the [MIT License](LICENSE), © 2026 Benoît Abot.
Third-party components retain their licenses. See the
[third-party notices](THIRD_PARTY_NOTICES.md).
