# Git, versions et protections

[Index des décisions](../DECISIONS.md) · [Ordre validé le 24 décembre](../DECISIONS.md#ordre-publication)

<a id="decision-politique-git-releases"></a>

## 2026-12-11 — Politique Git et publication des versions stables de Clisati

Le mainteneur désigne `main` comme branche officielle des versions
stables destinées à la distribution. `dev` reste la branche de
développement. Le travail continue sur des branches temporaires
intégrées par fast-forward dans `dev`.

P5.0 définira la protection de `main`, les tags SemVer, la préparation des
candidats et préreleases et le déclenchement contrôlé de la chaîne de
distribution. Les essais de distribution en mode snapshot ou prérelease
précéderont la publication définitive. Le numéro de la première release
reste à déterminer.

En P6.6, après validation finale et autorisation explicite, le mainteneur
fusionnera `dev` vers `main` puis créera le tag SemVer validé sur le commit
destiné à être distribué. La publication de ce tag déclenchera GitHub
Actions et GoReleaser pour publier les artefacts et mettre à jour le tap
Homebrew. Un push de branche ne déclenche aucune release publique. Toute
publication officielle reste soumise à l’autorisation explicite du mainteneur.

La décision est documentaire à ce stade. Sa mise en œuvre relève de
[P5.0](../../TODO.md#p50-politique-git-versionnement) et de
[P6.6](../../TODO.md#p66-publication-officielle).
Le [complément P5.0](#decision-p50-versionnement) fixe depuis le numéro de
la première release et précise le fonctionnement opérationnel.

<a id="acceptation-p434"></a>

## 2026-12-11 — Acceptation locale de P4.3.4

Le mainteneur accepte l’harmonisation documentaire de Clisati et le
complément sur la [politique de release](#decision-politique-git-releases).
[P5.0](../../TODO.md#p50-politique-git-versionnement) et
[P6.6](../../TODO.md#p66-publication-officielle) sont inscrites dans la feuille
de route. Leur mise en œuvre reste planifiée.

Le mainteneur accepte trois réserves non bloquantes :

- Le lien historique cassé vers l’ancien point d’entrée dans le
  [rapport P3.1](../P31_I18N_ARCHITECTURE_AUDIT.md).
- L’absence de sélection par famille dans la TUI. Le navigateur propose
  une recherche par chapitre. [Revue P4.2](../P42_RELEASE_CONSISTENCY.md#écart-fonctionnel).
- La validation visuelle humaine de la bannière sombre sur GitHub reste
  ouverte après le contrôle du balisage et du SVG.
  [Charte](../BRAND.md#bannières-du-readme-sur-github).

Après cette acceptation, le mainteneur a intégré et publié le lot sur
`dev` à `d32f68b`. La campagne locale P4.3.5 a vérifié la concordance
de ce commit avec la branche distante.
[Validation de la transition](../CLISATI_TRANSITION.md#validation-p435).

<a id="acceptation-p435"></a>

## 2026-12-11 — Acceptation locale de P4.3.5

Le mainteneur accepte P4.3.5 et l’ensemble des résultats de validation de
la transition Clisati. L’acceptation conserve les limites documentées,
dont l’absence d’essai interactif des complétions, la qualification native
limitée à macOS ARM64 et les trois réserves non bloquantes héritées de
P4.3.4. [Résultats et limites](../CLISATI_TRANSITION.md#validation-p435) ·
[Réserves P4.3.4](#acceptation-p434).

P4.3 sera définitivement clôturée après intégration et publication de
P4.3.5 sur `dev`. La prochaine mission est
[P5.0 — Politique Git et versionnement des releases](../../TODO.md#p50-politique-git-versionnement).
L’[intégration ultérieure](#cloture-p4) clôture cette étape.

<a id="cloture-p4"></a>

## 2026-12-11 — Intégration de P4.3.5 et clôture de P4

Le mainteneur a intégré et publié P4.3.5 sur `dev` à
`7a95d2a1b4e7f43401e98ef725618ae956ec9fe2`, puis supprimé la branche de
travail. La référence distante a été vérifiée. P4 et la transition Clisati
sont clôturées avec les limites déjà acceptées.

<a id="decision-p50-versionnement"></a>

## 2026-12-11 — P5.0, versionnement de Clisati

Le mainteneur adopte [SemVer](https://semver.org/lang/fr/) pour la distribution.
La première stable sera `v1.0.0`. P5.0 a retenu `v1.0.0-rc.1` pour la
première candidate, initialement envisagée comme optionnelle. Le
[complément du mainteneur](#cycle-v1) la rend obligatoire. Le relevé du
11 décembre ne montre ni
tag local ou distant ni release GitHub. La roadmap historique évoquait
`v0.1.0` comme exemple et la V2 fonctionnelle désignait l’évolution de
CLI-Drill. Le versionnement public de Clisati débute donc en `v1`.

Le module racine conserve `github.com/benabot/clisati`. Les deux versions
retenues sont compatibles avec ce chemin. Pour une future version Go
`v2` ou supérieure, préparer le suffixe majeur correspondant (`/v2`,
`/v3`, etc.) et la migration du chemin d’installation.
[Référence Go](https://go.dev/ref/mod#major-version-suffixes).

Incrémenter le correctif pour une correction compatible, la mineure pour
une fonctionnalité rétrocompatible et la majeure pour une rupture du
contrat public documenté, notamment les commandes, options et formats
pris en charge. Conserver les tags publiés à leur emplacement et publier
les corrections sous une nouvelle version.

### Politique Git de distribution

- `main` porte les versions stables. `dev` reçoit le développement et la
  préparation des releases. Le mainteneur intègre les branches `feat/`,
  `fix/`, `refactor/`, `docs/`, `test/` et `audit/` par fast-forward dans
  `dev`, sans pull request obligatoire. Une branche `release/` se justifie
  si un candidat doit être stabilisé pendant que `dev` avance.
- Le mainteneur supprime une branche temporaire après avoir vérifié
  l’intégration de tous ses commits, la publication de la branche cible
  et l’absence de worktree associé. Conserver `main` et `dev`.
- Réserver l’intégration de `dev` vers `main` aux releases validées et
  utiliser un fast-forward lorsque l’ascendance le permet. L’autorisation
  explicite identifie la version et le commit exact. Aucun force push,
  aucune réécriture destructive et aucune suppression ou modification de
  tag publié.
- Si `dev` peut être publiée, y intégrer le correctif urgent puis suivre
  le cycle stable. Sinon, partir de la tête stable de `main` sur une
  branche `fix/`, valider le correctif seul, avancer `main` par fast-forward
  et publier la corrective selon le même cycle. Réintégrer ensuite
  `main` dans `dev` par fast-forward si possible. Si les branches ont divergé,
  préparer et valider sur une branche temporaire issue de `dev` un commit
  de merge de `main`, puis avancer `dev` par fast-forward. Ce merge conserve
  les deux historiques et permet le fast-forward de la prochaine stable.
  Les protections contre la suppression et les force pushes restent
  actives pendant cette réintégration. Consigner le merge exceptionnel.

[Cycle stable et reprise](../../TODO.md#p66-publication-officielle).

<a id="acceptation-p50"></a>

## 2026-12-11 — Acceptation locale de P5.0 et protections GitHub actives

Le mainteneur accepte définitivement P5.0 et confirme `v1.0.0` pour la
première stable et retient `v1.0.0-rc.1` pour la première candidate.
Le [complément au cycle initial](#cycle-v1) impose cette candidate. Il a
configuré manuellement les trois rulesets de `benabot/clisati` et vérifié
leur configuration directement via l’API GitHub le 11 décembre 2026.

| Ruleset actif | ID | Cibles | Règles API | Exception |
| --- | --- | --- | --- | --- |
| Protect permanent branches | `29276561` | `refs/heads/main`, `refs/heads/dev` | `deletion`, `non_fast_forward` | Aucune |
| Protect release tags | `29276628` | `refs/tags/v*` | `deletion`, `non_fast_forward`, `update` | Aucune |
| Restrict release tag creation | `29276729` | `refs/tags/v*` | `creation` | Permanente pour le rôle `Repository admin` |

Cette configuration est conforme à la politique retenue. Aucune pull
request n’est obligatoire. L’absence de règle d’historique linéaire permet
le merge exceptionnel de réintégration d’un correctif urgent. La politique
de travail réserve les mises à jour de `main` au mainteneur. Les rulesets
actuels ne limitent pas ces mises à jour à un acteur particulier.

Les contrôles CI obligatoires et les contrôles exécutables de publication
restaient planifiés à cette date. Voir la [décision P5.2.2](ci.md#protections-p522).
Le mainteneur a intégré et publié P5.0 sur
`dev` à `4ba82ab` le 11 décembre 2026. P5.0 est clôturée.

<a id="decision-p51"></a>

## 2026-12-11 — P5.1, licence, minimum Go et qualification des plateformes

Le mainteneur retient MIT avec la mention de copyright 2026 Benoît Abot.
Le texte officiel est à la racine. Le README actuel affiche le badge lié
à ce texte et les README EN/FR de P6.1 reprendront le badge et la section
de licence. P5.2 intégrera la licence et les notices tierces aux archives
et installateurs, après vérification sur les artefacts effectivement produits.
[Licence](../../LICENSE) · [Notices tierces](../../THIRD_PARTY_NOTICES.md).

Le module déclare Go 1.26.0, minimum de la branche maintenue au 11 décembre.
Les contrôles locaux couvrent les correctifs 1.26.12 et 1.27.5. Le module
conserve son chemin et ses versions de dépendances, sans nouvelle directive
`toolchain`. La version de production sera épinglée en P5.2. Les preuves
historiques avec Go 1.23.0 restent applicables à leurs bases respectives.

Les quatre cibles envisagées restent macOS et Linux ARM64/AMD64. La
qualification locale réussie porte sur macOS ARM64. Les autres cibles
ont été compilées et inspectées. Les preuves natives requises seront
mutualisées entre P5.1.1 et P5.2. Les BSD restent expérimentaux. P5.1 conserve le stockage relatif
au descripteur et le modèle local à un écrivain après examen d’`os.Root`
et des ACL. Les refus conservateurs et les qualifications restantes sont
consignés dans la [matrice de compatibilité](../COMPATIBILITY.md).

<a id="acceptation-p51"></a>

### 2026-12-11 — Acceptation locale de P5.1

Le mainteneur accepte la licence MIT, les notices tierces, le passage à
Go 1.26.0, les validations avec Go 1.26.12 et 1.27.5 et la conservation de
l’architecture du stockage avec la réserve S2-PORT-01. Les qualifications
natives macOS AMD64 et Linux ARM64/AMD64 restent obligatoires avant toute
annonce de prise en charge officielle de ces cibles. Le mainteneur a
clôturé P5.1 après intégration et publication sur `dev` de `e6334c4`
pour la licence, Go et les plateformes, puis de `13a1019` pour la
clarification de la provenance graphique.

Le kit graphique original confirme la provenance du symbole, du lettrage
et du slogan en DejaVu Sans Mono vectorisé. L’ancienne bannière WebP reste
à vérifier et est exclue des futurs artefacts de distribution.
[Notices tierces](../../THIRD_PARTY_NOTICES.md) ·
[Suivi de la bannière WebP](../../TODO.md#p51-banniere-webp).

<a id="cycle-v1"></a>

## 2026-12-11 — Prérelease obligatoire avant v1.0.0

Clisati reste en développement prérelease. Le mainteneur rend
`v1.0.0-rc.1` obligatoire à la convergence de P5.2 et P5.3. La candidate
sera publiée avec le statut **Pre-release** sur GitHub après qualification
définitive de l’autonomie des artefacts destinés à la diffusion et
autorisation explicite du tag et du SHA. Elle sert ensuite à vérifier les
artefacts, installateurs et canaux effectivement publiés. Un canal
Homebrew de test distinct pourra servir à la recette. Le tap stable est
réservé aux versions stables.

`main` est réservée aux versions stables. En P6.6, après validation
de la candidate et autorisation explicite, le mainteneur intégrera
`dev` dans `main`, puis publiera `v1.0.0` sur le commit autorisé.
[Candidate](../../TODO.md#p51-premiere-candidate) ·
[Publication stable](../../TODO.md#p66-publication-officielle).
