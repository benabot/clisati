# Recette du PKG Clisati RC2

## Produit et preuves acquises

La recette porte exclusivement sur
`clisati_v1.0.0-rc.2_darwin_universal.pkg`, conservé sous
`artifact/qualification-only/` dans le dossier local du
[run Release 49511843367, tentative 1](https://github.com/benabot/clisati/actions/runs/49511843367/attempts/1).
Il provient du [ZIP qualifié 16866060755](https://github.com/benabot/clisati/actions/runs/49511843367/artifacts/16866060755)
et figure dans l’[attestation 81532417](https://github.com/benabot/clisati/attestations/81532417).

| Contrôle | Attendu |
| --- | --- |
| SHA-256 du PKG | `494baaf9017006a11e9d3872dea9bd6bd7fecc345450fdbc6334b6b4041c8753` |
| Reçu | `io.github.benabot.clisati`, version Installer `1.0.2`, emplacement `/usr/local` |
| `clisati --version` | `clisati version v1.0.0-rc.2 (SHA 6139de00920f6e5a03ba39ddb8b5d50b281993c3)` |

Le 15 décembre 2026, sur l’hôte ARM64, l’empreinte, la signature Developer ID
Installer, le ticket agrafé et l’acceptation `Notarized Developer ID` ont été
revérifiés. Le bundle local et sa racine de confiance ont permis à
`gh attestation verify` de confirmer le sujet exact, le workflow
`release.yml`, la référence `refs/tags/v1.0.0-rc.2`, le SHA et l’invocation
ci-dessus sur runner hébergé. Les deux tranches du binaire signé déclarent
`minos 13.0`. L’exécutable extrait a servi à vérifier la commande de
séance synthétique ci-dessous, sans installation sur l’hôte.

La [campagne P5.3b.4 sur APFS isolé](RELEASE.md#p53b4-cloture-apfs)
reste acquise à **27/27 scénarios sur ARM64 et 27/27 sur Intel**. Elle a
validé le PKG signé historique et cinq produits de recette avec garde.
Les preuves de montée de version et de refus de rétrogradation restent
celles de P5.3b.4. La procédure ci-dessous documente la recette du seul
PKG RC2, clôturée le 16 décembre 2026.
[Clôture P5](RELEASE.md#cloture-p5).

<a id="resultats-utm-rc2"></a>

## Résultats UTM du 15 décembre 2026

Codex a créé l’invité `Clisati PKG RC2` dans UTM 5.0.9 à partir de
l’IPSW Apple vérifié, avec 4 vCPU, 6 Gio de RAM, un disque virtuel de
64 Gio et un compte local `recette-pkg`. macOS **27.3 (26C62) ARM64**
a démarré sur `Macintosh HD`, volume APFS `/` avec propriété active.
Avant le test, Gatekeeper était actif et le reçu, les trois destinations
Clisati et les exécutables Homebrew étaient absents. Les commandes
privilégiées de la recette ont été exécutées dans cet invité via sa
connexion SSH de test.

| Scénario | Résultat observé |
| --- | --- |
| Téléchargement et parcours graphique | Copie reçue dans Safari via le réseau privé UTM. SHA-256 exact, `com.apple.quarantine` posé par Safari, signature Developer ID Installer reconnue et Gatekeeper `Notarized Developer ID`. Installer graphique a affiché son introduction avec le titre générique « Install ». Le mainteneur a confirmé l’installation graphique du véritable RC2 et a transmis une capture de Clisati ouvert dans Terminal.app. La capture montre le lancement. Le succès de l’installation est rapporté par le mainteneur. |
| Installation positive et réinstallation | `installer -target /` a installé puis réinstallé le PKG à version égale. Reçu `1.0.2` sur `/`, emplacement `usr/local`, inventaire complet. Les trois fichiers installés étaient identiques au payload, ordinaires à lien unique, `root:wheel`, en `755` pour le binaire et `644` pour les notices. |
| Lancement et données | Version RC2 et SHA Git attendus. Chapitres accessibles, première réponse `1/1`, progression acquise et préférences enregistrées avec HOME/XDG synthétiques. Le profil de déni réseau était vérifié par des témoins TCP IPv4 et IPv6. Les deux empreintes JSON sont restées identiques après réinstallation et retrait. |
| Coexistence Homebrew ARM64 | Homebrew installé depuis le paquet officiel de la release 7.0.21, Cask public `1.0.0-rc.2` installé dans `/opt/homebrew` depuis le tap à `e4563859fd873a49489337dd2d5fd67d7b2b440c`. Les deux chemins ont affiché la RC2 au SHA attendu. Après retrait ciblé du PKG, le Cask a relu la progression. Après réinstallation du PKG avec le Cask présent, le retrait du Cask a préservé le reçu, les trois fichiers du PKG et la progression. Après retrait final, les deux chemins Clisati et le reçu étaient absents et les JSON identiques. |
| Collisions | Après retrait du reçu, Installer a refusé le fichier ordinaire tiers puis le lien pendant au chemin `/usr/local/bin/clisati`. Le journal identifie `Cannot replace unowned path` pour chacun. Les témoins sont restés intacts, sans création de notice ni de reçu. |
| Rosetta et Ventura | Le témoin `arch -x86_64 /usr/bin/true` dans la VM a échoué avec `Bad CPU type in executable` avant activation. Le test après activation et le démarrage sous Ventura n’ont pas été effectués. Les 15 Gio libres sur l’hôte en fin de recette ne permettaient pas de conserver l’IPSW Ventura et son nouveau disque sur le même espace. |

Les journaux locaux du cycle CLI se trouvent sous
`~/Clisati-qualification/utm-rc2-27.3/`. À l’issue de ce cycle, le Cask
et le PKG avaient été retirés et le SSH de test arrêté. L’installation
graphique du mainteneur a ensuite remis le PKG en place dans l’invité.

## 1. Créer et démarrer un invité UTM propre

Au 15 décembre, le Mac M2 exécute macOS 27.2.1, dispose de 16 Gio de RAM
et d’environ 78 Gio libres, et UTM 5.0.9 est présent. La seule VM
inventoriée au départ est Debian ARM64. L’appel au catalogue de
Virtualization a renvoyé `The restore image catalog failed to load`.
L’IPSW Apple de macOS 27.3 (26C62) a été récupéré par son URL directe
et son SHA-256 a été vérifié. La copie locale se trouve sous
`~/Clisati-qualification/utm-rc2-27.3/`.

1. Dans UTM, créer une **nouvelle** VM **Virtualiser → macOS 12+**.
   Essayer le téléchargement intégré pour obtenir un macOS stable récent
   compatible. Si le catalogue échoue dans l’assistant, choisir un
   **IPSW universel macOS provenant d’Apple** avec **Parcourir**.
   [IPSW Apple macOS 27.3 (26C62), 24,2 Gio](https://updates.cdn-apple.com/2026FallFCS/4686dae0-e307-41d0-91de-505318423d84/UniversalMac_27.3_26C62_Restore.ipsw).
   L’assistant attend un fichier `.ipsw`, distinct de l’installateur
   `Install macOS.app` ou `InstallAssistant.pkg`. Retenir la version
   réellement proposée ou démarrée. Le SHA-256 de l’image 27.3 est
   `4a7db30fe135832b8955753c21722894324640f6cf772a5cb7522cda31d9cb87`.
2. Nommer la VM `Clisati PKG RC2`. Pour ce M2, partir sur 4 vCPU, 8 Gio
   de RAM, un disque virtuel dynamique de 64 Gio et le réseau partagé
   UTM. Vérifier l’espace de l’IPSW et du disque virtuel avant de
   lancer l’installation. Sélectionner uniquement le nouveau disque
   virtuel. Éviter les disques physiques passés à la VM.
3. Créer le compte local administrateur `recette-pkg`, sans migration ni
   connexion iCloud. Laisser Gatekeeper actif. Commencer sans Homebrew
   et sans outils invités. Éteindre proprement et garder un point de
   retour par instantané si UTM le propose, ou par clone de la VM à
   l’arrêt si l’espace le permet. Pour Ventura, prévoir un invité
   distinct ou réutiliser l’espace après archivage des résultats.

[Installation et fonctions disponibles dans l’invité macOS UTM](https://docs.getutm.app/guest-support/macos/) ·
[Images de restauration Apple](https://developer.apple.com/documentation/virtualization/running-macos-in-a-virtual-machine-on-apple-silicon).

## 2. Télécharger le PKG dans l’invité et vérifier son admission

Dans Terminal **dans la VM**, passer dans `/bin/bash` pour les blocs
ci-dessous et conserver cette session. Relever l’environnement et le
volume de démarrage avant de déposer un fichier. Le reçu et les trois
destinations doivent être absents. Tout chemin existant ou lien doit être
examiné avant de continuer avec la recette positive.

```bash
test "$(id -un)" = recette-pkg && sw_vers && uname -m
diskutil info /
spctl --status
pkg_id=io.github.benabot.clisati
pkgutil --pkg-info "$pkg_id"             # Attendu : aucun reçu.
paths=(bin/clisati share/doc/clisati/LICENSE share/doc/clisati/THIRD_PARTY_NOTICES.md)
for rel in "${paths[@]}"; do
  p="/usr/local/$rel"
  if [ -e "$p" ] || [ -L "$p" ]; then ls -ld "$p"; fi
done
for p in /usr/local /usr/local/bin /usr/local/share /usr/local/share/doc; do
  if [ -e "$p" ] || [ -L "$p" ]; then ls -lde "$p"; fi
done
```

Pour obtenir la quarantaine par téléchargement, servir le seul fichier
PKG au navigateur de l’invité. Dans l’invité, `route -n get default`
donne la passerelle du réseau partagé. Sur l’hôte, vérifier avec
`ifconfig` que cette adresse appartient à l’interface virtuelle UTM.
Dans le bloc **hôte** ci-dessous, saisir cette adresse quand elle est
demandée. Ne pas utiliser une adresse du LAN ni une écoute sur toutes les
interfaces. Aucun privilège n’est nécessaire.

```bash
rc2_dir="$HOME/Clisati-qualification/v1.0.0-rc.2-49511843367.cFIPFTQ5"
name=clisati_v1.0.0-rc.2_darwin_universal.pkg
printf 'Adresse de l’hôte sur le réseau UTM : '
read -r utm_host_ip
transfer_dir="$(mktemp -d "${TMPDIR:-/tmp}/clisati-transfer.XXXXXXXX")"
[ -n "$utm_host_ip" ] && [ -d "$transfer_dir" ] &&
  cp "$rc2_dir/artifact/qualification-only/$name" "$transfer_dir/$name" &&
  python3 -m http.server 8765 --bind "$utm_host_ip" --directory "$transfer_dir"
```

Dans Safari **dans l’invité**, désactiver l’ouverture automatique des
fichiers téléchargés, puis ouvrir
`http://ADRESSE_UTM:8765/clisati_v1.0.0-rc.2_darwin_universal.pkg`.
Arrêter le serveur sur l’hôte avec Ctrl+C dès le transfert terminé. Si le
réseau partagé ne permet pas ce transfert, le partage UTM VirtioFS en
lecture seule d’un dossier contenant seulement le PKG permet de poursuivre
les contrôles après copie sur le disque invité. Relever dans ce cas si la
quarantaine est absente et laisser le parcours de téléchargement normal
ouvert. Utiliser uniquement une quarantaine produite par le téléchargement.
[Partage de fichiers UTM](https://docs.getutm.app/guest-support/macos/#shared-directories).

Dans l’invité, comparer la somme de la copie avant toute ouverture dans
Installer. La signature et Gatekeeper doivent accepter le même fichier.
En cas de copie VirtioFS, remplacer le chemin Safari ci-dessous par
celui de la copie sur le disque de démarrage de l’invité.
`stapler` n’est pas requis dans un invité sans outils développeur, car le
ticket a été validé sur l’hôte pour cette somme exacte.

```bash
pkg="$HOME/Downloads/clisati_v1.0.0-rc.2_darwin_universal.pkg"
expected=494baaf9017006a11e9d3872dea9bd6bd7fecc345450fdbc6334b6b4041c8753
printf '%s  %s\n' "$expected" "$pkg" | shasum -a 256 -c
xattr -p com.apple.quarantine "$pkg"
pkgutil --check-signature "$pkg"
spctl --assess --type install -vv "$pkg"
```

Une empreinte différente, un refus Gatekeeper ou un parcours qui exige
une dérogation arrête le scénario positif.

## 3. Installer, vérifier le reçu et lancer

Dans Finder, ouvrir le PKG vérifié. Sélectionner le **disque de démarrage
de l’invité**, poursuivre dans Installer et consigner son résultat et son
journal. En cas de refus, relever la première ligne `Clisati Installer:`
du journal, le chemin en cause et ses droits. Garder les permissions
d’origine pour caractériser le refus.

Pour reproduire le contrôle CLI déjà effectué, utiliser la même copie
quarantainée dans le compte de l’invité et confirmer le volume `/` dans
`installer -volinfo -plist -pkg "$pkg"`. Exécuter ensuite dans l’invité
`sudo installer -dumplog -verbose -pkg "$pkg" -target /` et conserver
le journal et le code de sortie. L’écran de résumé de la procédure
graphique fait l’objet de son propre relevé.

Dans la session Bash de l’invité, exiger un reçu `1.0.2` pour `/` avec
`location: usr/local` (éventuellement précédé de `/`). Contrôler son
inventaire et comparer le payload. Attendre `root:wheel`, un seul lien et
les modes `755` pour l’exécutable et `644` pour chacune des notices.

```bash
work="$(mktemp -d "${TMPDIR:-/tmp}/clisati-rc2.XXXXXXXX")"
pkgutil --expand-full "$pkg" "$work/expanded"
payload="$work/expanded/component.pkg/Payload"

verify_install() (
  pkgutil --volume / --pkg-info "$pkg_id" || exit 1
  receipt="$work/receipt.plist"
  pkgutil --volume / --pkg-info-plist "$pkg_id" > "$receipt" || exit 1
  test "$(plutil -extract pkg-version raw -o - "$receipt")" = 1.0.2 || exit 1
  test "$(plutil -extract volume raw -o - "$receipt")" = / || exit 1
  location="$(plutil -extract install-location raw -o - "$receipt")" || exit 1
  test "${location#/}" = usr/local || exit 1
  pkgutil --volume / --files "$pkg_id" > "$work/receipt-files.txt" || exit 1
  cat "$work/receipt-files.txt"
  for rel in "${paths[@]}"; do
    grep -Fxq -e "$rel" -e "./$rel" "$work/receipt-files.txt" || exit 1
    p="/usr/local/$rel"
    test -f "$p" && test ! -L "$p" || exit 1
    mode=644
    if [ "$rel" = bin/clisati ]; then mode=755; fi
    test "$(stat -f '%Su:%Sg:%OLp:%l' "$p")" = "root:wheel:$mode:1" || exit 1
    cmp "$payload/$rel" "$p" || exit 1
    stat -f '%Su:%Sg %OLp %l %N' "$p" || exit 1
  done
)

verify_install
type -a clisati
/usr/local/bin/clisati --version
```

Déconnecter le service Ethernet dans les réglages Réseau de l’invité
pour la séance. Relever l’absence de route par défaut avec
`route -n get default` et `route -n get -inet6 default`. Conserver
ce réseau coupé jusqu’à la fin de la séance. Utiliser exclusivement
le HOME et le XDG synthétiques du bloc.
Attendre `Correct answers: 1/1` et un exercice acquis dans `stats`.

```bash
mkdir -p "$work/home" "$work/data"
run_local() {
  /usr/bin/env -i HOME="$work/home" XDG_DATA_HOME="$work/data" PATH= \
    TERM=dumb NO_COLOR=1 "$@"
}
bin=/usr/local/bin/clisati
run_local "$bin" chapters
printf 'pwd\n' | run_local "$bin" train
run_local "$bin" prefs --language en
run_local "$bin" stats
data="$work/data/clisati"
(cd "$data" && shasum -a 256 progress.json preferences.json) > "$work/data.sha256"
cat "$work/data.sha256"
```

Rouvrir le même PKG dans Installer et rejouer l’installation à version
égale. Attendre le succès, puis relancer `verify_install` et
`(cd "$data" && shasum -a 256 -c "$work/data.sha256")`. Conserver
les sorties et le journal séparément pour les deux installations.

## 4. Vérifier la coexistence et les retraits indépendants

Sur l’invité ARM64 récent, une fois la recette positive obtenue, rétablir
le réseau. Installer [Homebrew dans son préfixe ARM64 officiel](https://docs.brew.sh/Installation.html)
dans la VM seulement. Garder l’environnement du shell temporaire. Employer
les chemins absolus pour différencier le lien Cask du binaire PKG.

```bash
brew_bin=/opt/homebrew/bin/brew
cask=benabot/clisati-rc/clisati-rc
"$brew_bin" tap benabot/clisati-rc
"$brew_bin" trust --cask "$cask"
HOMEBREW_NO_AUTO_UPDATE=1 "$brew_bin" install --cask "$cask"
"$brew_bin" list --cask --versions clisati-rc
PATH="/opt/homebrew/bin:/usr/local/bin:$PATH" type -a clisati
/opt/homebrew/bin/clisati --version
/usr/local/bin/clisati --version
ls -ld /opt/homebrew/bin/clisati /usr/local/bin/clisati
verify_install
```

Attendre exactement la RC2 pour les deux exécutables. Si le tap a évolué,
utiliser son Cask RC2 [au commit de publication](https://github.com/benabot/homebrew-clisati-rc/commit/e4563859fd873a49489337dd2d5fd67d7b2b440c)
dans un clone de tap isolé. Relever la version du Cask et de Homebrew
utilisées. Ne pas attribuer un résultat RC2 à un autre Cask.

Retirer d’abord le PKG pendant que le Cask est présent. Reprendre le
[contrôle de propriété](RELEASE.md#retrait-ciblé-du-pkg) et examiner
avec `ls -lde` chaque parent des trois destinations. Chacun doit être
un répertoire réel, appartenir à root et être protégé des écritures
de groupe/autres et des ACL. Vérifier le volume et l’emplacement du reçu,
ses trois fichiers et les octets avec `verify_install`. Au moindre
écart, arrêter le retrait. Une fois les contrôles acquis, dans le compte
`recette-pkg` de la VM uniquement :

```bash
if [ "$(id -un)" = recette-pkg ] && verify_install; then
  sudo rm -- /usr/local/bin/clisati \
    /usr/local/share/doc/clisati/LICENSE \
    /usr/local/share/doc/clisati/THIRD_PARTY_NOTICES.md &&
  sudo pkgutil --volume / --forget "$pkg_id"
fi
```

Vérifier l’absence du reçu et des trois fichiers, sans retirer les
répertoires. Vérifier que le Cask démarre encore
(`run_local /opt/homebrew/bin/clisati stats`), puis vérifier les deux SHA-256
du fichier `data.sha256`. Pour couvrir l’autre retrait, installer une
dernière fois le RC2 via Installer en présence du Cask, confirmer
`verify_install`, puis exécuter `"$brew_bin" uninstall --cask "$cask"`.
Attendre la disparition de son lien, le reçu PKG intact, `verify_install`
réussi et `run_local "$bin" stats` réussi. Comparer à nouveau les deux
sommes, puis appliquer le même retrait ciblé du PKG. Si Homebrew est
indisponible dans la VM, réaliser le retrait du PKG seul et laisser la
coexistence ouverte.

## 5. Vérifier les collisions sans rejouer la campagne historique

Utiliser l’invité jetable après retrait du reçu ou repartir de son point
de retour. Tous les parents doivent satisfaire les droits du scénario
positif. Si `/usr/local/bin` manque, le créer dans la VM avec
`sudo install -d -o root -g wheel -m 0755 /usr/local/bin`. Confirmer
l’absence du reçu et des trois destinations avant chaque essai.

1. Créer uniquement un témoin ordinaire avec
   `printf 'temoin tiers\n' | sudo /bin/bash -c 'set -C; cat > /usr/local/bin/clisati'`. Relever
   son SHA-256 et ses métadonnées. Présenter le même PKG à Installer.
   Attendre un refus du garde sur `/usr/local/bin/clisati`, un témoin
   identique et aucune notice ni reçu nouvellement posés. Retirer
   uniquement le témoin vérifié ou revenir au point de retour.
2. Créer uniquement un lien pendant avec
   `sudo ln -s /usr/local/bin/clisati-cible-absente /usr/local/bin/clisati`.
   Vérifier préalablement que la cible est absente. Présenter le PKG,
   relever le même refus et vérifier avec `readlink` que le lien
   subsiste. Contrôler l’absence de la cible, du reçu et des deux notices.
   Retirer uniquement le lien vérifié ou revenir au point de retour.

Le scénario est probant si le journal identifie précisément la collision.
Un refus antérieur dû au préfixe ne couvre que ce préfixe.

## Compléments Intel, Rosetta et macOS 13

Le mainteneur a accepté les limites de cette couverture le 16 décembre
2026. Les protocoles de la table décrivent la portée des essais et les
conditions qui auraient été nécessaires pour étendre les résultats.
[Décision de clôture](DECISIONS.md#decision-cloture-p5).

| Environnement | Contrôle effectué ou possible | Portée à retenir |
| --- | --- | --- |
| Runner GitHub hébergé `macos-15-intel`, job jetable dédié | Le job a vérifié la provenance du PKG d’origine et validé Installer, le reçu, le lancement natif, le retrait et le détachement d’une image APFS privée à propriété active. [Job Intel](https://github.com/benabot/clisati/actions/runs/49614855051/job/152793847968). | Un ancien essai sur la racine du runner a rencontré `/usr/local/bin` en `0775`. Le cycle réussi cible exclusivement l’image. Le parcours Safari/Finder et le démarrage propre Intel restent hors de cette preuve. [Qualification APFS historique](RELEASE.md#p53b4-cloture-apfs). |
| Intel avec Homebrew, ou Homebrew x86_64 sous Rosetta | Sur un environnement jetable avec un préfixe Homebrew confirmé à `/usr/local`, essayer **Cask puis PKG**. Attendre un refus du garde et un Cask préservé. Dans un état jetable initialement compatible, essayer **PKG puis Cask**, sans forçage, avec reçu et trois fichiers du PKG vérifiés avant et après. | Si Homebrew requiert un préfixe inscriptible par un autre compte, cette réserve précède la collision. Si l’installation de Homebrew elle-même modifie le préfixe, relever son effet séparément. N’attribuer une collision au fichier que si le journal le montre. La coexistence dans ce préfixe partagé n’a pas été qualifiée. |
| Invité macOS ARM64 et Rosetta | Dans une branche jetable de la VM, relever `arch -x86_64 /usr/bin/true`. Si nécessaire, tenter `softwareupdate --install-rosetta` **dans l’invité seulement**, puis rejouer le témoin. En cas de succès, exécuter `arch -x86_64 /usr/sbin/sysctl -in sysctl.proc_translated` (attendu `1`) et `arch -x86_64 /usr/local/bin/clisati --version` pendant que le PKG est installé. | Le lancement traduit vérifierait la tranche x86_64 dans cet invité. Le témoin a échoué avant activation dans la VM. L’exécution de Clisati sous Rosetta n’a pas été qualifiée. |
| Invité Ventura 13 ARM64 distinct | Choisir un IPSW Apple Ventura compatible M2, démarrer et relever le `13.x` et le build exacts. Effectuer l’admission Gatekeeper, l’installation du même RC2, le contrôle du reçu, le lancement, la sauvegarde et le retrait ciblé. | `minos 13.0` est une indication du binaire. Un test prouve seulement le build Ventura essayé et son architecture. Le Cask et les garanties de support de Homebrew sont hors de ce contrôle du PKG. Pour Ventura Intel natif, utiliser un Mac Intel ou un invité Intel dédié réellement démarré sous Ventura. |

[Restauration Apple Ventura 13.0 (22A380)](https://updates.cdn-apple.com/2022FallFCS/fullrestores/012-92188/2C38BCD1-2BFF-4A10-B358-94E8E28BE805/UniversalMac_13.0_22A380_Restore.ipsw)
et [13.6 (22G120)](https://updates.cdn-apple.com/2023FallFCS/fullrestores/042-55833/C0830847-A2F8-458F-B680-967991820931/UniversalMac_13.6_22G120_Restore.ipsw)
répondent sur le CDN. Leur admission par UTM et leur démarrage sur cet
hôte restent à vérifier.

[Runners hébergés et images GitHub](https://docs.github.com/en/actions/reference/runners/github-hosted-runners) ·
[Limites de la virtualisation imbriquée](https://docs.github.com/en/actions/reference/runners/larger-runners) ·
[Rosetta selon Apple](https://support.apple.com/en-us/102527) ·
[Niveaux de support Homebrew](https://docs.brew.sh/Support-Tiers).

Le fichier `Distribution` du RC2 autorise les deux architectures et
ne déclare aucun domaine d’installation. Installer a proposé le volume
APFS privé du runner et a accepté l’installation sur ce volume.
Le [job Release Intel](https://github.com/benabot/clisati/actions/runs/49511843367/job/152432410979)
a déjà qualifié le paquet et le binaire extrait sous macOS 15.

Le workflow historique P5.3b.4 fabrique ses produits de recette. Le
complément final reprend le même confinement avec le seul PKG signé
RC2. Le transfert du ZIP et la vérification d’attestation ont réussi
localement. Le [cycle Intel 49609962281](RELEASE.md#p5-rc2-intel-49609962281)
a validé l’artefact, l’installation, le reçu, le lancement et le retrait.
Le seul échec de ce run a été le détachement APFS. La première
tentative du run `49614855051` sur le SHA correctif intégré à `dev`
a validé le cycle complet et le nettoyage du disque privé sous
macOS 15.8.3 (24H241) Intel. `minos 13.0` reste une métadonnée
Mach-O. Installer et le binaire n’ont pas été exercés sous Ventura.
[Preuves de clôture](RELEASE.md#cloture-p5).

## Conclusion du 16 décembre 2026

Pour chaque scénario, relever date, opérateur, version UTM ou image de
runner, version et build macOS, architecture native ou traduite, volume,
SHA-256 du PKG, quarantaine, journal Installer, reçu, version affichée
et empreintes des données avant et après. Attribuer un résultat
`réussi`, `refus attendu`, `échec` ou `non exécuté`, avec le diagnostic
ou la limite de l’environnement.

Le cycle CLI positif sur le démarrage propre ARM64 et la confirmation
graphique du mainteneur sont acquis. Le titre natif `Clisati` figure
dans la Distribution d’une fixture stable non signée, avec garde et
payload vérifiés. Le rendu du titre et le résumé d’Installer seront
contrôlés sur le véritable paquet stable avant publication. Le
complément Intel sur le RC2 est validé, nettoyage APFS compris.
Les réserves acceptées clôturent la recette RC2 pour P5 et permettent
de passer à P6.1.
L’[assemblage](../.github/scripts/release_ci.py) inclut désormais le PKG
stable dans les huit fichiers publics et le manifeste.
[Décision de distribution](DECISIONS.md#decision-p5-pkg-stable) ·
[Approbation du PKG stable](RELEASE.md#verification-pkg-stable).
