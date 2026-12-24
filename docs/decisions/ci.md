# CI, snapshots et signature Apple

[Index des décisions](../DECISIONS.md) · [Ordre validé le 24 décembre](../DECISIONS.md#ordre-publication)

<a id="decision-p521-snapshots"></a>

## 2026-12-11 — P5.2.1, chaîne locale de snapshots

P5.2 est découpée en trois lots. P5.2.1 produit les snapshots avec
GoReleaser OSS 2.20.6 et Go 1.27.5. P5.2.2 traite les GitHub Actions,
les contrôles de publication et les qualifications natives. P5.2.3
traite la signature Apple, la notarisation et le PKG universel.

La configuration P5.2.1 cible Darwin et Linux ARM64/AMD64, avec les
niveaux CPU `v8.0` et `v1`, CGO désactivé et les modules en lecture
seule. Les snapshots sont nommés `0.0.0-snapshot.<SHA complet>` avec
`-dirty` si l’arbre de travail contient des changements. Les métadonnées
Go enregistrent le SHA, l’état de l’arbre et la version de Go. La
production locale est possible sans tag et la publication est désactivée
dans la configuration livrée. La candidate et la stable suivent le
[cycle de release](versions.md#cycle-v1).

Les archives binaires contiennent `clisati`, `LICENSE`,
`THIRD_PARTY_NOTICES.md` et `README.md`. La règle `export-ignore` vise
l’ancienne bannière WebP pour les archives de sources Git. L’exclusion
reste à confirmer dans les deux formats servis par GitHub et la
provenance graphique reste à établir avant diffusion.
[Procédure et validations](../RELEASE.md) ·
[Suivi des droits graphiques](../../TODO.md#p51-banniere-webp).

<a id="acceptation-p521"></a>

### 2026-12-11 — Acceptation locale de P5.2.1

Le mainteneur accepte sans réserve bloquante la configuration GoReleaser
OSS 2.20.6, les quatre archives snapshot, leurs sommes SHA-256, les
notices tierces et la validation du binaire macOS ARM64 extrait. Il
accepte l’usage du proxy Go pour compléter le cache de compilation.
L’autonomie à l’exécution repose sur l’essai séparé sous confinement.
L’intégration et la publication sur `dev` clôtureront P5.2.1.

Le snapshot provient d’un arbre modifié et porte le suffixe `-dirty`.
Restent ouvertes les exécutions natives macOS AMD64 et Linux ARM64/AMD64,
les qualifications des planchers système et de l’autonomie des artefacts
candidats, la vérification des archives de sources servies par GitHub,
la provenance de l’ancienne bannière WebP et la réserve S2-PORT-01.

P5.2.2 commencera par le correctif minimal `clisati --version`, qui
affichera la version et le SHA de compilation quand il est disponible.
Les valeurs prévues sont les suivantes.

| Build | Version affichée | SHA de compilation |
| --- | --- | --- |
| Local | `dev` | SHA issu des métadonnées Go ou `unknown` si absent |
| Snapshot | `0.0.0-snapshot.<SHA complet>` avec `-dirty` pour un arbre modifié | SHA complet de base |
| Prérelease | Tag SemVer, par exemple `v1.0.0-rc.1` | SHA complet du commit autorisé |
| Stable | Tag SemVer, par exemple `v1.0.0` | SHA complet du commit de `main` autorisé |

Le correctif fait partie de P5.2.2, avec GitHub Actions, la CI multiplateforme
et les contrôles de publication. [Backlog P5.2](../../TODO.md#p521-snapshots).


### 2026-12-11 — Intégration de P5.2.1

Le mainteneur a intégré et publié P5.2.1 sur `dev` à
`c018b74a086ff84d04bbb592c933f0164617246f`. Les archives ZIP et TAR.GZ
servies par GitHub pour ce commit ont été ouvertes et la bannière WebP
en est absente. La question des droits graphiques reste ouverte.

### 2026-12-11 — P5.2.2, CI et autorisation de publication

Deux workflows dissocient la validation des sources de la qualification
des archives produites une seule fois par GoReleaser. Les pushes de
branche permettent d’associer les checks au commit exact avant le
fast-forward. Les contributions externes passent par `pull_request`
avec un jeton en lecture. Les archives contrôlées restent dans GitHub
Actions sept jours. La provenance GitHub est isolée sur `dev`, après
qualification, avec les seules écritures d’attestation et OIDC.

Le contrôle de publication séparé exige le tag, le SHA compilé et le
canal explicitement autorisés. Le futur job autorisé utilisera un
environnement GitHub protégé et un secret propre au canal. Une stable
doit correspondre au SHA approuvé de la tête de `main` vérifiée au moment
de publier. Le cycle obligatoire `v1.0.0-rc.1` puis `v1.0.0` s’applique.
La capacité de publication GitHub et l’écriture éventuelle dans le tap
stable relèveront de jobs distincts. La mission actuelle se termine après
la préparation et les validations locales. Le mainteneur garde la main
sur le premier push et les trois rulesets.
[Procédure et contrôles](../RELEASE.md#p522-ci) ·
[Cycle des releases](versions.md#cycle-v1).

<a id="protections-p522"></a>

### 2026-12-11 — Acceptation technique P5.2.2 et neuf checks obligatoires

Le mainteneur accepte P5.2.2 sur les validations locales et distantes.
Le commit `676415055c39cc1af39d53761b2b4d8fe47d66f6` a obtenu neuf jobs
réussis sur `build/p522-github-actions`, puis dix jobs réussis sur `dev`
après intégration, avec attestation de provenance pour les quatre archives.
La clôture est définitive depuis la publication de
`8fb7371dacb89cf855fb61cc3d5e0fbbef4e7fc5` sur `dev`. Les dix jobs ont
réussi et le Snapshot a attesté les quatre archives à sa troisième
tentative. Les deux premières ont été annulées faute de runner macOS
ARM64 disponible, sans échec applicatif relevé.
[Preuves finales](../RELEASE.md#cloture-p522).
[Preuves de qualification](../RELEASE.md#qualification-p522).

L’API GitHub a confirmé le 11 décembre 2026 les trois rulesets actifs.
**Protect permanent branches** (`29276561`) cible `main` et `dev`.
Il interdit la suppression et les force pushes, sans bypass ni PR
obligatoire. Les flags `strict_required_status_checks_policy` et
`do_not_enforce_on_create` sont tous deux à `false`. Les checks
s’appliquent aussi à la création d’une ref ciblée. Les neuf checks
suivants sont associés à GitHub Actions (`integration_id: 15368`).

1. `Source and workflow quality`
2. `Go tests (Linux AMD64, Go 1.26)`
3. `Go tests (Linux AMD64, Go 1.27)`
4. `Go tests (macOS ARM64, Go 1.27)`
5. `Build and verify snapshot archives`
6. `Qualify snapshot (darwin_amd64)`
7. `Qualify snapshot (darwin_arm64)`
8. `Qualify snapshot (linux_amd64)`
9. `Qualify snapshot (linux_arm64)`

Le job `Attest qualified dev snapshot` est vérifié après le push dans
`dev`, sa seule branche d’exécution. Les rulesets de tags
`29276628` et `29276729` conservent les protections adoptées en P5.0.
Le signalement privé des vulnérabilités est actif.
[Ruleset des branches permanentes](https://github.com/benabot/clisati/rules/29276561) ·
[Procédure d’intégration](../../AGENTS.md#integration-protegee).

Restent à traiter avant diffusion les planchers système, l’artefact
définitif de `v1.0.0-rc.1`, la signature Apple, la notarisation,
le PKG universel, l’installation, la mise à jour et la désinstallation.
S2-PORT-01, la provenance et les droits de l’ancienne bannière WebP,
les antériorités du nom Clisati et l’audit différentiel final restent
ouverts. La prochaine mission est P5.2.3.

<a id="decision-p523a-apple"></a>

### 2026-12-12 — P5.2.3a, artefacts macOS signés en local

Conserver le build GoReleaser commun, puis signer les deux binaires Darwin
et le Mach-O universel avec Developer ID Application G2, Hardened Runtime
et horodatage sécurisé. Soumettre à Apple un ZIP des Mach-O individuels et
le PKG universel signé avec Developer ID Installer G2. Assembler les deux
archives `tar.gz` avec les octets exacts vérifiés par Apple. Joindre le
ticket au PKG puis calculer les digests des fichiers distribuables.

Le reçu `io.github.benabot.clisati` reste stable. Les snapshots PKG portent
la version Installer `0.0.0` et installent le binaire dans `/usr/local/bin`
avec les notices sous `/usr/local/share/doc/clisati`. La coexistence avec
Homebrew ou une installation tierce, la version Installer de la candidate
et les parcours de réinstallation, mise à jour et désinstallation restent à
qualifier en P5.3.
[Recette, preuves et réserves](../RELEASE.md#p523a-apple).

<a id="acceptation-p523a"></a>

### 2026-12-12 — Acceptation locale de P5.2.3a

Le mainteneur accepte P5.2.3a localement sans réserve bloquante. Il valide
les signatures Developer ID Application G2 et Developer ID Installer G2,
le Hardened Runtime, les horodatages sécurisés, le binaire universel, les
deux notarisations finales, le ticket joint au PKG et son évaluation
Gatekeeper. Il valide l’identifiant du paquet, les chemins d’installation,
les propriétaires et les permissions.

#### Réserves maintenues pour la qualification de la distribution

- Le snapshot accepté provient d’un arbre Git modifié.
- L’exécution native Intel des artefacts signés reste à vérifier.
- Les versions minimales de macOS restent à qualifier.
- La première ouverture sous quarantaine reste à vérifier sur un système propre.
- L’installation, la réinstallation, la mise à jour et la désinstallation relèvent de P5.3.
- La coexistence avec Homebrew reste à qualifier.
- La véritable release candidate reste à qualifier.

P5.2.3b, l’automatisation sécurisée de la signature et de la notarisation
Apple dans GitHub Actions, est la prochaine mission.
[Preuves de la validation locale](../RELEASE.md#preuves-p523a).

<a id="decision-p523b"></a>

### 2026-12-12 — Clôture de P5.2.3a et proposition P5.2.3b

Le mainteneur confirme la [clôture sur dev à `6b64060`](../RELEASE.md#cloture-p523a).
L’attestation 80254829 décrit le Snapshot ordinaire. Le lot Apple distant
reste à accepter et à qualifier séparément.

- Garder CI et Snapshot autonomes. Reconstruire sans clés dans un nouveau
  workflow sur le SHA exact du push protégé `dev`. Cette solution supprime
  le besoin de sélectionner des artefacts d’un autre run. La publication
  reste hors du workflow. Aucun nouveau check imposé aux branches.
- Croiser l’autorisation du dépôt, la confirmation propre à l’environnement,
  le code revu, le SHA de l’événement, le checkout et la tête distante.
  L’approbation du seul mainteneur reste une auto-approbation. Refuser les
  reruns de signature et séparer les permissions OIDC du job Apple.
- Utiliser une nouvelle clé API d’équipe Developer sous réserve d’acceptation
  de sa portée sur toutes les apps. Séparer trousseau temporaire, accès
  à la notarisation et vérification native sans clés. Garder la recette
  locale indépendante. [Architecture et limites](../RELEASE.md#p523b-apple).
- [Jetons GitHub Apps du 2 octobre](https://github.blog/changelog/2026-10-02-stateless-github-app-installation-tokens-rolled-out/).
  Le préfixe `ghs_` reste commun, la longueur habituelle passe de 40 à
  environ 520 caractères. L’[en-tête de transition](https://github.blog/changelog/2026-05-15-github-app-installation-tokens-per-request-override-header/)
  `X-GitHub-Stateless-S2S-Token` est déprécié depuis le 30 novembre.
  L’inspection ciblée à `6b64060` des workflows, scripts et configuration
  GoReleaser ne relève aucun traitement de jeton, en-tête d’authentification,
  motif de détection ou masque à corriger. Les contrôles de longueur de SHA
  visent Git et les certificats. Les actions gèrent le jeton opaque. Aucun
  décodage, journal, PAT ou en-tête de transition ajouté.
- Le [blocage par défaut du 2 décembre](https://blog.github.com/changelog/2026-11-02-pull_request_target-blocked-by-default-december-2/)
  renforce l’exclusion de `pull_request_target`. Aucune chaîne privilégiée
  via `workflow_run`. Les [lockfiles disponibles depuis le 28 octobre](https://blog.github.com/changelog/2026-10-28-github-actions-workflow-lockfiles-are-generally-available/)
  [couvrent aussi les dépendances transitives d’actions](https://docs.github.com/en/actions/concepts/security/workflow-dependency-lockfiles).
  Leur intérêt ne s’étend ni aux images ni aux outils téléchargés. Conserver
  les six SHA complets revérifiés auprès des dépôts officiels sans migration
  supplémentaire, dont [actions/attest v4.2.2](https://github.com/actions/attest/releases/tag/v4.2.2).

### 2026-12-12 — P5.2.3b, corrections après revue indépendante

Le mainteneur accepte le verdict **ACCEPTABLE SOUS CONDITIONS** et autorise
les sept corrections. P5.2.3b demeure ouverte. Les choix suivants précisent
la proposition initiale sans changer les protections ou la procédure locale.

- SEC-01. Continuer chaque opération de nettoyage après une erreur, conserver
  les données de restauration nécessaires et bloquer la notarisation.
- SEC-02. Pour Apple uniquement, remplacer l’action GoReleaser par le contrôle
  obligatoire du SHA-256 de l’archive OSS avant extraction. Authentifier le
  manifeste par Sigstore lors du choix de l’empreinte. Cinq actions distinctes
  restent épinglées au SHA complet dans ce workflow.
- SEC-03 et SEC-04. Deux jobs protégés mutuellement exclusifs. Le mode, le
  chemin et le SHA du workflow s’ajoutent aux gardes. Contrôler à nouveau
  `dev` avant import et soumissions. Les fenêtres de concurrence demeurent.
  La résolution de la confirmation tardive exige une première campagne
  sans secrets avant tout chargement de clés.
- SEC-05. Exiger huit chemins et un seul composant Installer. N’admettre
  dans le BOM que les métadonnées AppleDouble vides précisément délimitées
  par la [procédure](../RELEASE.md#p523b-apple).
- SEC-06 et SEC-07. Marquer le transfert en attente de qualification,
  tester séparément chaque soumission et chaque architecture. Exiger les deux
  succès natifs, le succès du run et la vérification des trois sujets attestés.

Au repos conserver les protections, aucune demande en attente, aucun mode,
aucun SHA d’autorisation ni secret Apple. Retirer les cinq secrets après
chaque campagne y compris en échec ou annulation. La révocation Apple est
distincte. Pour les campagnes espacées, envisager aussi la révocation de
la clé dédiée. Son rôle Developer sur toutes les apps doit encore être
accepté explicitement. [Recette mainteneur](../RELEASE.md#p523b-mainteneur) ·
[Preuves locales et limites](../COMPATIBILITY.md#apple-ci-tests).

### 2026-12-12 — P5.2.3b, prévalidation distante acceptée

Le mainteneur accepte la
[prévalidation sans secrets sur `2e191be`](../RELEASE.md#p523b-prevalidation-acceptee)
et clôture SEC-03. La tentative 1 a confirmé l’approbation du job protégé,
la confirmation tardive du SHA et les contrôles de `prevalidate`. La
tentative 2 a ignoré tous les jobs après retrait des trois variables.
Ce résultat couvre les gardes combinés au repos. Le numéro de tentative
isolé, les confirmations absente ou divergente et l’avance de `dev`
pendant l’attente restent couverts localement.

La prochaine qualification portera sur le SHA issu du commit de clôture
documentaire. P5.2.3b reste ouverte jusqu’à la qualification avec les
identités Apple, aux deux qualifications natives et à l’attestation des
trois artefacts finaux. Les réserves de P5.3 et de la première candidate
demeurent.

### 2026-12-12 — P5.2.3b, qualification Apple distante définitivement acceptée

Le mainteneur accepte définitivement la qualification technique du SHA
`1552d65f9cd85cdccf62277415f5f93e013fa970`. La campagne privée est terminée
après les deux acceptations Apple, les qualifications natives ARM64 et
Intel et l’attestation des trois fichiers. La réserve Intel de P5.2.3a
est levée pour ce snapshot. [Preuves de clôture](../RELEASE.md#cloture-p523b).

Le mainteneur accepte explicitement la portée de la clé d’équipe Developer
sur toutes les applications du compte. Il confirme le retrait des cinq
secrets GitHub et des trois variables temporaires. La suppression des
secrets GitHub est distincte de la révocation de la clé Apple.

La clôture documentaire a été intégrée et publiée sur `dev` à
`37f5df935d9933782947f6777b1302a21f6a1306`. Les dix jobs ordinaires ont
réussi et le workflow Apple a ignoré tous ses jobs au repos. La branche
temporaire a été supprimée. Les réserves concernent la qualification de
l’installation et de `v1.0.0-rc.1`.
[Preuves finales](../RELEASE.md#cloture-p523b).
