# Installation, distribution et qualification

[Index des décisions](../DECISIONS.md) · [Ordre validé le 24 décembre](../DECISIONS.md#ordre-publication)

> Les calendriers antérieurs sont remplacés. La stable précède la synchronisation du site et sa publication.

## 2026-12-13 — P5.3a, canaux et propriété des fichiers installés

Le canal Homebrew utilise un Cask binaire. GoReleaser OSS 2.20.6 sait
générer les blocs pour macOS et Linux et calcule les empreintes des
archives présentes à son étape de génération. Le lot Apple reconstruit
ses archives après cette étape. Un générateur local prend donc les
deux manifestes finaux en entrée et vérifie par fichier le nom attesté,
le SHA-256, le workflow et le SHA source attendu. Le Cask garde les
licences et notices dans le Caskroom.
[Casks GoReleaser](https://goreleaser.com/customization/publish/homebrew_casks/) ·
[Code de GoReleaser OSS 2.20.6](https://github.com/goreleaser/goreleaser/blob/v2.20.6/internal/pipe/cask/cask.go).

Le stable `clisati` dans `benabot/tap` accepte seulement un tag stable.
La candidate `clisati-rc` et le snapshot de recette `clisati-test` ont
des identifiants distincts. La recette locale référence les archives
présentes sur disque et peut faire évoluer le numéro de recette sans
changer la version du binaire. Les installations Homebrew utilisent le
nom pleinement qualifié et la confiance du seul Cask.

Le Cask et le PKG peuvent coexister sur des préfixes distincts. Vérifier
`type -a clisati` et utiliser le chemin voulu. Sur le même chemin,
l’étape Homebrew crée son lien atomiquement sans écrasement et retire
uniquement son propre lien. Le garde du PKG accepte un fichier existant
uniquement si le reçu correspond, si le fichier appartient à `root:wheel`
et si son contenu correspond au bordereau. Les liens et les fichiers
tiers provoquent un refus. Les opérations sur un même préfixe sont à
effectuer successivement.

Le reçu `io.github.benabot.clisati` reste commun. Un snapshot a la version
Installer `0.0.0`. La troisième composante d’une release vaut
`1000 × correctif + phase`, avec la phase `1…998` pour les RC et `999`
pour la stable. Le garde refuse un retour arrière avec un reçu plus
récent. Un retrait explicite de l’installation vérifiée précède un
retour arrière intentionnel. L’installateur et le retrait ciblé laissent
les JSON utilisateur à leur emplacement.
[Procédure, résultats et critères de P5.3b](../RELEASE.md#p53a-installation).

### Durcissement du garde PKG après revue de `14f54b4`

Le garde vérifie la chaîne de répertoires jusqu’au payload et au stockage
du reçu avant toute lecture de ce dernier. Les chemins doivent être
détenus par root, sans écriture de groupe ou d’autres utilisateurs et
sans ACL. Le refus de toute ACL évite d’avoir à interpréter les droits
effectifs, les groupes et l’héritage. Le volume doit appliquer la
propriété des fichiers. Les chemins redirigés sont refusés, à l’exception
de l’alias système `/var` vers `private/var`, dont la cible est contrôlée.

Un Homebrew Intel ou Rosetta qui rend `/usr/local` accessible en écriture
à un compte non-root est incompatible avec le PKG, même en l’absence de
`clisati`. Le garde ne répare pas le préfixe. Dans cet environnement,
les canaux adaptés sont le Cask et les archives autonomes. Apple
Installer prend ensuite en charge l’écriture privilégiée. La
prévalidation ne lui transmet aucun verrou sur ces chemins.
[Règles et qualification restante](../RELEASE.md#p53-pkg-trust).

<a id="decision-p53b4-apfs"></a>

## 2026-12-14 — Clôture de la qualification PKG sur APFS isolé

La qualification technique P5.3b.4 est acceptée sur
`c91b3097f2930b2cb07eb0fb5ce729bebbd82177`, avec intégration publiée
dans `dev` à `8e379fc`. Le périmètre accepté couvre Installer sur volume APFS isolé
en ARM64 et Intel natifs sous macOS 15.8.3 (24H241), avec le PKG historique
signé et les cinq recettes non signées intégrant le garde courant.
[Preuves de qualification](../RELEASE.md#p53b4-cloture-apfs) ·
[Preuves d’intégration](../RELEASE.md#p53b4-integration).

La qualification de la release candidate doit valider l’installation
sur un volume de démarrage macOS récent et propre avec le véritable PKG
candidat signé et notarisé contenant le garde définitif. Une qualification
satisfaisante de ce produit conditionne la publication du canal PKG.
Si nécessaire, publier les autres canaux selon leurs propres critères
et reporter le canal PKG.

La coexistence réelle PKG/Homebrew sur ARM64, les collisions Intel
complémentaires, Rosetta, la compatibilité effective macOS 13 et le
premier lancement après téléchargement utilisateur normal restent à
qualifier. Ces essais complémentaires peuvent suivre P5.3b.5 et P5.4.

<a id="decision-p53b5-taps"></a>

## 2026-12-14 — Canaux Homebrew et autorisations de publication

Le stable utilise `benabot/homebrew-tap` (`benabot/tap/clisati`). La
qualification des candidates utilise un dépôt distinct,
`benabot/homebrew-clisati-rc` (`benabot/clisati-rc/clisati-rc`), créé
ultérieurement sur autorisation explicite. Le tap de recette
`benabot/clisati-test` reste local avec des URL `file://` et une
révision de recette indépendante du binaire.

Le mainteneur publie manuellement les premiers Casks après revue du
commit du tap. Le garde exige un accord pour le tag, le SHA et le canal
exact `homebrew-rc` ou `homebrew-stable`. La stable doit correspondre
au commit publié sur `main`. Les Casks publics utilisent les quatre
archives définitives de GitHub Releases et imposent leurs SHA-256 et
leurs attestations liées à la ref du tag, au SHA et au workflow revu.
Les préfixes Homebrew utilisent la confiance par Cask. Les pushs directs
du mainteneur restent en fast-forward. Une éventuelle automatisation
utilisera une identité restreinte au dépôt du tap concerné.
[Procédure, politique de protection et reprise](../RELEASE.md#p53b5-tap).

<a id="decision-p54-debian"></a>

## 2026-12-14 — Paquets Debian pour installation locale

Distribuer directement des paquets binaires `clisati` pour ARM64 et AMD64.
nFPM 2.49.2 encapsule le binaire déjà vérifié de l’archive GoReleaser de
la même architecture. Les preuves lient le paquet aux octets du binaire,
aux textes juridiques et à la provenance de l’archive. La publication
automatique sera traitée dans la chaîne de release.

Le paquet porte une version Debian indépendante de l’affichage du binaire.
Convertir `vX.Y.Z-rc.N` en `X.Y.Z~rc.N` et `vX.Y.Z` en `X.Y.Z`, sans
epoch ni révision Debian pour les premières publications. Fournir
explicitement cette version à nFPM avec `version_schema: none`.
Les versions `~p54` servent uniquement à la qualification du cycle,
avec un même binaire snapshot par architecture.

Conserver la gestion des fichiers et des versions par dpkg. Un seul
`preinst` refuse les destinations étrangères avant déballage parce que
dpkg accepte d’écraser un fichier non enregistré. Les versions
antérieures du même paquet et les installations dans d’autres préfixes
restent compatibles avec les opérations normales d’APT et de dpkg.
[Procédure, preuves et limites](../RELEASE.md#p54-debian).

<a id="decision-ci-qualification-optimization"></a>

## 2026-12-14 — Optimisation ciblée de la qualification CI

Retirer le déclenchement de CI sur les pushs de `dev`. Les neuf contrôles
doivent réussir sur le SHA exact de la branche de travail avant le
fast-forward. Conserver CI sur `pull_request`, qui teste le résultat de
la fusion proposée, et sur les autres pushs de branche, dont `main`.
Snapshot reconstruit et qualifie sur `dev` le lot de ce SHA avant
d’attester ses quatre archives. Cela préserve la provenance du lot
construit sur cette ref.

Conserver `macos-15` sur ARM64 pour les tests Go et le Snapshot.
`macos-26` est une image standard disponible, sans indication d’une
file plus courte pour Clisati. Conserver les contrôles pour les
commits documentaires. Le SHA fait partie du binaire et les archives
incluent le README, la licence et les notices. Conserver les caches
désactivés pour ce lot. Les caches des branches de travail ne se
partagent pas entre branches sœurs et la durée de restauration reste
à comparer aux gains. Les scanners restent installés à leurs versions
épinglées et la base de vulnérabilités est consultée à chaque analyse.
[Images GitHub](https://github.com/actions/runner-images) ·
[Portée des caches](https://docs.github.com/en/actions/reference/workflows-and-actions/dependency-caching) ·
[Recette GitHub](../RELEASE.md#ci-qualification-optimization).

La qualification et la promotion de `347843209c6314548ec59cd1e277addecf1e53dc`
dans `dev` sont clôturées le 14 décembre 2026. La recette liée consigne
les neuf contrôles du SHA, les six jobs Snapshot et l’attestation des
quatre archives.

<a id="decision-release-pipeline"></a>

## 2026-12-14 — Orchestration de la release

Le workflow de tag protégé utilise le même GoReleaser et les mêmes
qualifications natives que les chaînes existantes. Il encapsule les
binaires Linux dans les paquets Debian directs et réutilise la chaîne
Apple dans un job dédié soumis à `apple-signing`. Les qualifications
et l’attestation portent sur les fichiers finaux, identifiés par leurs
SHA-256 et les IDs de transfert du même run. La publication passe par
`github-release` et un accord exact pour le canal `github`. Le job
vérifie son brouillon complet avant de le rendre public. Le format
de version, les permissions et l’accord des taps suivent les décisions
existantes.

Appliquer la possibilité de dissocier le canal Installer déjà prévue
en [P5.3b.4](#decision-p53b4-apfs). Le PKG universel du tag est
produit, vérifié et attesté pour la qualification. L’inventaire public
initial comporte les quatre archives, les deux paquets Debian et le
manifeste. Le premier exercice de la chaîne privilégiée est réservé à
la candidate après l’audit différentiel.
[Procédure de release](../RELEASE.md#release-pipeline).

<a id="roadmap-clisati-v1"></a>

## 2026-12-14 — Séquence de lancement de Clisati v1.0.0

P5.4 et l’optimisation CI sont intégrées dans `dev`. La qualification
ordinaire du lot de finalisation de la chaîne précède l’audit différentiel
final indépendant. Viennent ensuite `v1.0.0-rc.1` et sa qualification finale. En P6.1, préparer les
démonstrations CleanShot X et les GIF sur la candidate qualifiée pour
les intégrer au README bilingue en P6.2.

GitHub Pages reste le support promotionnel web principal et le Wiki la
référence documentaire EN/FR. Après publication de `v1.0.0`, P7 prévoit
une vitrine Nuxt statique en anglais uniquement, hébergée sur Netlify.
Elle complète GitHub Pages et renvoie vers le Wiki pour la documentation.
La [décision du 16 décembre](site.md#decision-site-officiel-portfolio-clisati)
remplace le périmètre web de P6.5 et P7.
[Feuille de route courante](../../TODO.md#lancement-public-p3-p6).

## 2026-12-14 — Périmètre du lot de remédiation finale

Refuser une valeur explicitement vide de `--progress` pour les
commandes qui utilisent la progression. Conserver les composants de
la base XDG ou HOME jusqu’à la résolution par le système, y compris
pour les fichiers par défaut. Le stockage S2 continue de vérifier
l’identité des fichiers et d’autoriser leurs mutations. Le lecteur
CLI rejette la ligne et suit chaque trame de collage indépendamment.

Retirer l’ancienne bannière WebP de l’arbre candidat et conserver les
exclusions de distribution. La provenance et l’accès aux anciennes
révisions font l’objet d’une décision distincte du mainteneur.

Garder la signature des snapshots inactive jusqu’à correction de FD-05.
Conserver le PKG dans les objectifs de `v1.0.0`, sous réserve de la
qualification du véritable paquet candidat et d’une adaptation contrôlée de
l’inventaire public. Vérifier manuellement l’invocation commune des quatre
archives et du manifeste avant de préparer le Cask.

Ces choix cadrent le lot de corrections. L’acceptation du mainteneur
reste attendue après la revue ciblée et les contrôles du nouveau SHA.
[Preuves et conditions de fermeture](../FINAL_AUDIT_REMEDIATION.md).

<a id="decision-p5-pkg-stable"></a>

## 2026-12-15 — PKG stable et clôture technique de P5

Après la RC2, l’inventaire des releases stables inclut le PKG macOS
universel signé, notarisé et staplé. Les sept binaires et le manifeste
sont les huit fichiers publics et les huit sujets attestés. Les RC
conservent leurs sept fichiers publics et leur PKG de qualification
séparé, lié à la même attestation. Cette décision complète
[l’orchestration du 14 décembre](#decision-release-pipeline).

Le titre `Clisati` est ajouté à la définition Distribution synthétisée
pour les stables. Installer conserve son parcours natif, le reçu,
les architectures, le payload et le garde existants. Avant l’approbation
de `github-release`, le mainteneur vérifie les octets du PKG signé
issus de l’artefact exact du run stable, avec titre, ticket, manifeste
et attestation de la tentative. Les règles de tag, de `main`, de
signature et d’approbation restent applicables.

Le complément Intel est borné au cycle du véritable RC2 sur APFS
isolé avec un runner `macos-15-intel` jetable. Le démarrage propre
mesuré est ARM64. Le fonctionnement sous Rosetta et le plancher
Ventura restent des réserves à accepter explicitement avant
de figer le périmètre supporté. Conserver les preuves APFS historiques
et les qualifications publiques Homebrew déjà acquises.
[Protocole Intel](../RELEASE.md#p5-final-intel) ·
[Contrôle de publication stable](../RELEASE.md#verification-pkg-stable).

<a id="decision-cloture-p5"></a>

## 2026-12-16 — Clôture définitive de P5

Le mainteneur clôt P5 sur
`cd90738e4b583caff3bf1a001c55953f9a5ac36a`, intégré dans `dev`.
Les 16 jobs attendus ont réussi sur ce SHA. Le Snapshot #49,
tentative 3, est validé et son attestation GitHub 82098405 couvre
les quatre archives. Le mainteneur confirme le retrait de la règle
temporaire du tag `v1.0.0-rc.2` dans `apple-signing`.
[Preuves de clôture](../RELEASE.md#cloture-p5).

Le mainteneur accepte explicitement les réserves macOS suivantes pour
la clôture de la recette RC2.

- **Intel.** Le véritable PKG a passé le cycle natif sur APFS isolé,
  nettoyage compris. Le parcours de téléchargement via Safari,
  d’ouverture depuis Finder et d’installation sur un volume de
  démarrage Intel propre n’a pas été exercé. La coexistence avec Homebrew
  dans le préfixe partagé `/usr/local` n’a pas été qualifiée sur Intel
  ni sous Rosetta.
- **Rosetta.** Le témoin x86_64 a échoué avant activation dans la VM.
  Le lancement traduit de Clisati n’a pas été qualifié.
- **Ventura.** Les deux tranches déclarent `minos 13.0`. L’admission
  Installer et le lancement sous macOS 13 n’ont pas été exercés.

La recette sur le démarrage propre ARM64, les résultats publics Homebrew
sur quatre cibles et les 27/27 scénarios APFS historiques sur chaque
architecture restent les preuves acquises. P6.1 utilise la RC2 qualifiée.
En P6.6, vérifier le véritable PKG stable issu de l’invocation attestée,
son installation dans la VM et l’inventaire des huit fichiers avant
l’approbation de publication.
[Recette PKG](../RECETTE-PKG.md) ·
[Démonstrations P6.1](../../TODO.md#p61-demonstrations) ·
[Contrôle de publication stable](../RELEASE.md#verification-pkg-stable).

<a id="p66c-identite"></a>

## 2026-12-25 — Nom et historique avant diffusion

Le mainteneur accepte l’usage du nom Clisati, confirme avoir créé
l’ancienne bannière avec ChatGPT et décide de conserver l’historique Git
public. Ces arbitrages closent le suivi humain sans constituer une
validation juridique. Les [contrôles techniques FD-02](../../TODO.md#p51-banniere-webp)
restent prévus en P6.6c.3.
