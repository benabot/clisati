# Clisati — backlog actif

<a id="lancement-public-p3-p6"></a>
<a id="p6--readme-wiki-et-lancement-github"></a>

[Ordre du 24 décembre](docs/DECISIONS.md#ordre-publication) · [État et preuves](PROJECT_STATE.md).
Chaque lot dépend du précédent. Conserver les numéros historiques.

- [ ] Terminer la consolidation après P6.6a. Contrôler conservation, liens,
  ancres, budget de lecture et diff, puis suivre [l’intégration protégée](AGENTS.md#integration-protegee).

<a id="p66b"></a>

## P6.6b — README et Wiki bilingues

- [ ] Intégrer les [médias Signature](docs/DEMONSTRATIONS.md) dans les README
  et le Wiki Git indépendant. Épingler les ressources au SHA public qui les
  contient. Préserver les anciennes URL. Vérifier le rendu GitHub EN/FR,
  clair et sombre, bureau et mobile, et confirmer visuellement la bannière sombre P4.3.3.
- [ ] Dans chaque langue, vérifier qu’un nouveau lecteur comprend, installe
  et essaie Clisati. Garder les README concis, contrôler navigation, liens,
  commandes, prérequis, dépannage et parité Wiki. Distinguer RC2 disponible et
  stable prévue. Refaire cette revue à chaque release sur la candidate.

<a id="p51-premiere-candidate"></a>
<a id="p511-shell-independence"></a>

## P6.6c — Qualification finale Go et distribution

- [ ] Avant diffusion, approfondir les antériorités du nom par territoire et classe
  et traiter les [droits de la bannière](#p51-banniere-webp).
- [ ] Reprendre les [preuves RC2](docs/RELEASE.md#qualification-publique-rc2).
  Vérifier Go, CI, dépendances, autonomie, terminaux, replis et installation
  native des artefacts sur les quatre cibles. Appliquer les cinq
  [critères P5.1.1](docs/COMPATIBILITY.md#criteres-artefacts), documenter
  les écarts et lever les blocages avant diffusion, sans publier.
- [ ] Contrôler GitHub Releases, archives, checksums, attestations, paquets
  Debian directs, PKG et taps RC et stable. Revoir la [remédiation](docs/FINAL_AUDIT_REMEDIATION.md)
  avant tag. La préparation du PKG ne dispense pas de la recette en P6.6d.

<a id="p66-publication-officielle"></a>

## P6.6d — Release stable v1.0.0

- [ ] Suivre la [campagne de release](docs/RELEASE.md#campagne-ordinaire-et-préparation-par-le-mainteneur).
  Après validation de la candidate et autorisation explicite de la version
  et du commit, le mainteneur promeut et pousse `main`. Comparer le SHA publié
  au candidat autorisé. Si différent, requalifier et obtenir un nouvel accord.
  Le mainteneur crée et pousse le tag SemVer exact.
- [ ] Attendre les contrôles Actions et GoReleaser. Pendant l’attente de
  `publish`, vérifier les huit fichiers de la même invocation attestée et
  tester les octets du [véritable PKG stable](docs/RELEASE.md#verification-pkg-stable)
  en VM avant toute approbation `github-release` (FD-06).
- [ ] Publier les huit fichiers et les notes, comparer les digests publics.
  Après contrôle des quatre archives et accord `homebrew-stable`, actualiser
  le [tap stable](docs/RELEASE.md#p53b5-tap). Pour chaque Cask, confronter
  archives et manifeste à la même invocation attestée avant génération (FD-07).
- [ ] Vérifier intégrité, installation, mise à niveau et retrait par canal et
  cible. Tracer tag, SHA, date, résultats natifs et limites. Tester la montée
  du Cask dès la première mise à jour avec version antérieure sur son canal.
  En cas d’échec, [reprendre sans déplacer le tag](docs/RELEASE.md#release-pipeline-recovery).
  Si le contenu publié doit changer, documenter l’incident et signaler dans les notes
  la version remplacée par une nouvelle candidate ou un correctif validé.

## P6.6e — Synchronisation et requalification Nuxt

- [ ] Dans le dépôt web, aligner `app/data/distribution.ts`, contenus EN/FR,
  commandes et liens sur les canaux stables vérifiés. Requalifier le build
  statique, les parcours, budgets, accessibilité et sécurité après correction.

<a id="p65-site-officiel"></a>

## P6.5.6 — Publication Netlify

Suivre le [cahier des charges](docs/SPEC_WEBSITE.md) et le backlog web P6.5.6a–e.

- [ ] Après P6.6e, valider quotas, configuration, migration mail, confidentialité
  EN/FR, éditeur, coordonnées, contact, traitements hébergeur et exercice des droits.
  Obtenir l’autorisation explicite du mainteneur pour le SHA qualifié.
- [ ] Déployer sur le projet distinct. Ajouter uniquement `clisati.beabot.fr`.
  Préserver NS, portfolio, zone existante, MX, SPF, DKIM et DMARC.
- [ ] Vérifier DNS, HTTPS, en-têtes, 404, langues, médias, liens, aperçus,
  compression, cache, premier GIF mobile FR et performances terrain dès que mesurables.
  Vérifier SEO et indexabilité, puis outils Google et Bing si retenus.
- [ ] Garder GoatCounter désactivé sans validation réglementaire et réseau.
  Toute exception au zéro requête tierce avant action exige un accord explicite.
  Vérifier les événements réels si autorisés. Après recette, renseigner Website
  et reporter les preuves dans le dépôt Go par lot documentaire distinct.

<a id="p7-fiche-projet-clisati"></a>

## P7 — Communication et communauté

- [ ] Faire valider About, Topics, Social Preview, Discussions, canaux et diffusion.
  Appliquer le [plan P6.4](docs/COMMUNICATION.md) après recette publique EN/FR.
  Relever les compteurs avant annonce puis à J+1, J+7, J+14 et J+30.
- [ ] Publier sur beabot.fr le [retour technique personnel](docs/DECISIONS.md#decision-p7-article-technique)
  sur compétences, architecture, problèmes et solutions, distribution, écoconception,
  accessibilité, assistance IA et bilan critique. Éviter les doublons et croiser les liens.

## P8 — SEO et contenu

- [ ] Dans la vitrine, étudier requêtes et concurrence, structurer pages par chapitre,
  guides, tutoriels et maillage sans génération massive. Développer les liens entrants,
  mesurer audience et conversion selon la confidentialité validée, puis itérer.

<a id="suites"></a>

## Suivis hors séquence

- [ ] P2.5 — Valider la révision pédagogique de la vague 3 et le chapitre 14.
  Chronométrer ses 22 exercices Intermediate et mesurer d’autres parcours.
- [ ] P2.6 — Revoir les Beginner difficiles et l’ergonomie des QCM selon la
  [recette](docs/P26_FINAL_ACCEPTANCE.md). Ces améliorations sont non bloquantes.
- [ ] P1 — Compléter diagnostics, repli CLI, erreurs de capture et restauration
  sans modifier les données ni créditer une touche non capturée.
- [ ] Suivre [S2-PORT-01](docs/COMPATIBILITY.md#portabilité-du-stockage-sécurisé).
  Corriger FD-05 avant toute reprise de signature des snapshots, actuellement inactive.
- [ ] <a id="p51-banniere-webp"></a> FD-02 — Suivre provenance, droits et accès
  aux révisions publiques de [l’ancienne bannière](docs/FINAL_DIFFERENTIAL_AUDIT.md#fd-02).
- [ ] Selon besoin observé uniquement, réexaminer import personnalisé, reprise
  au curseur, préférences étendues, RPM, `homebrew/core`, autres canaux et captures
  automatisées. Moteur adaptatif et répétition espacée hors périmètre actuel.

## Historique

[Lots et critères antérieurs](docs/history/TODO.md)

- <a id="p2--feuille-de-route-pedagogique"></a>[P2](docs/history/TODO.md#p2--feuille-de-route-pedagogique) · <a id="p25--enrichissement-par-chapitre-et-par-niveau--en-cours"></a><a id="p25--enrichissement-par-chapitre-et-par-niveau--corpus-publié"></a>[P2.5](docs/history/TODO.md#p25--enrichissement-par-chapitre-et-par-niveau--corpus-publié) · <a id="p3--internationalisation-fren"></a>[P3](docs/history/TODO.md#p3--internationalisation-fren)
- <a id="p33--corpus-pédagogique"></a>[P3.3](docs/history/TODO.md#p33--corpus-pédagogique) · <a id="p4--nettoyage-des-références-v1"></a>[P4](docs/history/TODO.md#p4--nettoyage-des-références-v1) · <a id="s1--sécurisation-de-reset"></a><a id="correctif-prioritaire-de-reset"></a>[S1](docs/history/TODO.md#correctif-prioritaire-de-reset)
- <a id="remédiation-de-sécurité"></a>[S2–S4](docs/history/TODO.md#remédiation-de-sécurité) · <a id="p43--renommage-et-identité-clisati"></a>[P4.3](docs/history/TODO.md#p43--renommage-et-identité-clisati) · <a id="p5--distribution-multiplateforme"></a>[P5](docs/history/TODO.md#p5--distribution-multiplateforme)
- <a id="p50-politique-git-versionnement"></a>[P5.0](docs/history/TODO.md#p50-politique-git-versionnement) · <a id="p51-licence-et-cibles"></a>[P5.1](docs/history/TODO.md#p51-licence-et-cibles) · <a id="p521-snapshots"></a>[P5.2.1](docs/history/TODO.md#p521-snapshots)
- <a id="p522-ci"></a>[P5.2.2](docs/history/TODO.md#p522-ci) · <a id="audit-differentiel-final"></a>[Audit](docs/history/TODO.md#audit-differentiel-final) · <a id="p61-demonstrations"></a>[P6.1](docs/history/TODO.md#p61-demonstrations)
- <a id="p62-readme"></a>[P6.2](docs/history/TODO.md#p62-readme) · <a id="p63-wiki"></a>[P6.3](docs/history/TODO.md#p63-wiki) · <a id="p64-communication"></a>[P6.4](docs/history/TODO.md#p64-communication)
- <a id="branches-atomiques-proposees"></a>[Branches](docs/history/TODO.md#branches-atomiques-proposees)
