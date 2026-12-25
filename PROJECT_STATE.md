# Clisati — état au 25 décembre 2026

**Version publique** — [v1.0.0-rc.2](https://github.com/benabot/clisati/releases/tag/v1.0.0-rc.2),
première prérelease publiée, au SHA `6139de00920f6e5a03ba39ddb8b5d50b281993c3`.
La stable v1.0.0 et le site ne sont pas publiés. Aucune publication autorisée ici.

**P6.6c.3 — Qualification de la distribution validée par le mainteneur**
sur `dev` à `5cb9c920af17ade13378b319e07a86e8733e8f28`.
[Logiciel qualifié](docs/COMPATIBILITY.md#p66c2), [Snapshot #75 vérifié](docs/RELEASE.md#p66c3)
et [bilan FD-01 à FD-07](docs/FINAL_AUDIT_REMEDIATION.md#p66c3).
La réserve éditoriale FD-02 est levée localement depuis cette qualification.
Avant promotion, qualifier le SHA définitif, y compris les
[exports et la notice embarquée](TODO.md#p51-banniere-webp).
La [campagne stable](TODO.md#p66-publication-officielle) reste soumise aux accords du mainteneur.
L’[ordre approuvé](docs/DECISIONS.md#ordre-publication)
place la stable avant la synchronisation puis la publication du site.

## Logiciel disponible

- Module `github.com/benabot/clisati`, entrée `cmd/clisati/`, Go ≥ 1.26.0.
  [Versions testées et limites](docs/COMPATIBILITY.md).
- [446 exercices, 13 chapitres](docs/CURRICULUM.md#bilan-par-chapitre),
  trois niveaux, interface et corpus EN/FR avec progression commune.
- CLI et TUI hors ligne. Commandes comparées comme texte, QCM et capture
  de raccourcis selon le terminal. Apprentissage guidé, révision mélangée,
  filtrage par niveau et sélection manuelle des modules tiers.
- Corpus embarqué seul. Scanner, catalogue et génération retirés.
  Progression JSON v1 distincte des préférences. [Compatibilité XDG](docs/CLISATI_TRANSITION.md#compatibilite-p432)
  sans migration automatique des données héritées.
- P3, P4 et P5 clôturées. Les compléments pédagogiques et terminal
  restent au [backlog](TODO.md#suites). Pas de reprise au curseur ni de
  mise à jour de `streak`. La capture dépend des touches transmises.

## Distribution et limites de preuve

macOS et Linux sur ARM64 et AMD64. BSD expérimental, Windows hors périmètre.
Les essais ne couvrent pas tous les planchers système ni tous les volumes.

- [RC2 publique](docs/RELEASE.md#qualification-publique-rc2) — 12 jobs réussis,
  quatre archives, deux paquets Debian et manifeste conformes au lot attesté.
  [Cask RC](docs/RELEASE.md#publication-homebrew-rc2) testé sur les quatre cibles.
- [PKG RC2](docs/RECETTE-PKG.md#resultats-utm-rc2) qualifié sur démarrage
  propre UTM macOS 27.3 ARM64. [Intel](docs/RELEASE.md#p5-rc2-intel-49609962281)
  qualifié sur APFS isolé. Le PKG RC2 est réservé à la qualification.
- [Clôture P5](docs/RELEASE.md#cloture-p5) à `cd90738`, 16 jobs réussis.
  [Limites acceptées](docs/DECISIONS.md#decision-cloture-p5) pour le démarrage
  propre Intel, la coexistence Homebrew au préfixe Intel ou Rosetta,
  l’exécution traduite et Ventura. Réserve de stockage S2-PORT-01 ouverte.
- Le [PKG stable exact](docs/RELEASE.md#verification-pkg-stable) reste à
  qualifier en VM pendant la release, avant approbation de publication.

## P6.6a — Médias GitHub Signature

Clôture du 24 décembre 2026 communiquée par le mainteneur.
Commit `9b5fb7cfafdea9b4cefae1eee15b5dd12de51695` intégré dans `dev`.
CI #55 et Snapshot #66 réussis sur la branche temporaire
`docs/p66a-github-media`, supprimée localement et à distance.
Snapshot #67 sur `dev` réussi, six jobs verts.
[Attestation 86534854](https://github.com/benabot/clisati/attestations/86534854)
des quatre archives qualifiées pour ce Snapshot uniquement, sur
`darwin_arm64`, `darwin_amd64`, `linux_arm64` et `linux_amd64`.

[Sept WebP sans perte et trois GIF Signature](docs/assets/demo/signature/)
de 1148 × 802 pixels occupent environ 4,5 Mio sur disque.
Les dix copies ont été vérifiées avec `cmp`. L’équivalence `framemd5`
V2/V3 à 15 i/s est confirmée uniquement pour le GIF principal.
[Médias historiques préservés](docs/DEMONSTRATIONS.md), aucun changement Go.
Rendu GitHub validé en P6.6b. Stable à venir.

## P6.6b — README et Wiki bilingues

Selon le mainteneur, les README EN/FR sont intégrés dans `dev` au SHA
`6febcb9e316874b9c136b30fa0acb84b6916bdb3` : CI #57 et Snapshots #70 et
#71 verts, rendu GitHub validé sur bureau et mobile en clair et sombre.
Le Wiki indépendant est publié à `d6ad9466eadb124d50fd71f67b291c103588b6c6`,
sur `master` synchronisée avec `origin/master` : 18 pages examinées, 10 actualisées,
20 références Signature épinglées au SHA complet des médias, noms et navigation
préservés, parité EN/FR et recette publique validées. Les branches temporaires
README et Wiki ont été supprimées.

Preuves complémentaires communiquées par le mainteneur, contrôlées via
`gh run view` et les logs :

- Consolidation du contexte à `53e30c0ea65f4eae80a3eab38484d126ecec664a` :
  Snapshot #69, run `51752677491`, six jobs réussis, quatre cibles qualifiées ;
  [attestation 86674595](https://github.com/benabot/clisati/attestations/86674595)
  créée pour quatre sujets et publiée dans GitHub et Rekor.
- README à `6febcb9e316874b9c136b30fa0acb84b6916bdb3` : Snapshot #71,
  run `51759713339`, six jobs réussis, quatre cibles qualifiées ;
  [attestation 86690845](https://github.com/benabot/clisati/attestations/86690845)
  créée pour quatre sujets et publiée dans GitHub et Rekor.

Ces constats ne constituent pas une vérification cryptographique indépendante.

## Dépôts et ressources

- Go — `~/Sites/cli-drill`, [benabot/clisati](https://github.com/benabot/clisati).
  README bilingues intégrés. [Plan P6.4](docs/COMMUNICATION.md) à `6675d5d`.
- [Wiki Git indépendant](https://github.com/benabot/clisati/wiki) — publication
  bilingue actualisée en P6.6b ; médias historiques conservés.
- Homebrew — `benabot/homebrew-clisati-rc` public,
  `benabot/homebrew-tap` protégé en attente du Cask stable.
- Studio média — `~/CodeNotes/projets/cli-drill-pro/p6-media`.
- Nuxt — `~/Sites/clisati-website`, `benabot/clisati-website`.
  P6.5.5h qualifiée et intégrée dans `dev` à `6a3b240`, Website CI #14 verte
  selon le mainteneur. Futur site `https://clisati.beabot.fr/`.
  L’audit npm du 24 décembre conserve neuf alertes modérées et une élevée
  sous acceptation conditionnelle. Voir `docs/SECURITY.md` du dépôt web.
  Aucune mesure terrain ni certification WCAG complète. GoatCounter reste
  soumis aux validations de confidentialité, de coût et de fonctionnement réel.

## Preuves antérieures

Remplacer les états périmés ici. Conserver les preuves dans les références
spécialisées ou [l’historique avant clôture P6.6a](docs/history/PROJECT_STATE.md).

- <a id="p652-exploration-penpot"></a>[Explorations Penpot](docs/history/PROJECT_STATE.md#p652-exploration-penpot) · <a id="p652-reference-desktop"></a>[Maquettes validées](docs/history/PROJECT_STATE.md#p652-reference-desktop)
