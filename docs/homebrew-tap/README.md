# Clisati Homebrew tap

Clisati is an offline terminal trainer for shell commands and keyboard
shortcuts. This tap is for stable releases from the
[official Clisati source repository](https://github.com/benabot/clisati).

**The stable Cask is not available yet.** The commands below apply once the
first stable version appears in [GitHub Releases](https://github.com/benabot/clisati/releases)
and this tap contains `Casks/clisati.rb`.

## Install and manage Clisati

The Cask targets macOS and Linux on ARM64 and x86-64. The
[compatibility matrix](https://github.com/benabot/clisati/blob/dev/docs/COMPATIBILITY.md)
covers tested environments and Homebrew requirements.

```sh
brew install --cask benabot/tap/clisati
brew upgrade --cask benabot/tap/clisati
brew uninstall --cask benabot/tap/clisati
```

Use the fully qualified name so [Homebrew Tap Trust](https://docs.brew.sh/Tap-Trust)
grants trust only to this Cask. Homebrew checks each download against the
SHA-256 recorded in the Cask. Run Homebrew as your regular user.

Release candidates are tested in the separate `benabot/clisati-rc` tap when
available. Both channels install the `clisati` command, so uninstall one
before switching channels in the same Homebrew prefix.

## Report a problem

Use [Clisati issues](https://github.com/benabot/clisati/issues) for installation
and usage problems. Include your OS, architecture, Homebrew version and the
error message. Report vulnerabilities through the
[Clisati security policy](https://github.com/benabot/clisati/security/policy).
