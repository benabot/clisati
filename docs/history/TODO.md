> **Archive au commit 9b5fb7c, avant clôture de P6.6a.** Les statuts, consignes et cases reflètent leur époque. Voir [le document actif](../../TODO.md) et [la séquence validée](../DECISIONS.md#ordre-publication).

# Backlog — Clisati V2

**Mis à jour le 16 décembre 2026.** P5 est définitivement clôturée sur
`dev` à `cd90738`. Les livrables [P6.1](#p61-demonstrations) et
[P6.2](#p62-readme) sont intégrés dans `dev`. Le [Wiki P6.3](#p63-wiki)
est publié. Le lot de clôture attend son intégration protégée.
[Preuves de clôture](../RELEASE.md#cloture-p5).

P3 est clôturée à `93e5760`. P4.1 a été
acceptée, intégrée et publiée sur `dev` à `d366138`. P4.2 a été
acceptée, intégrée et publiée sur `dev` à `af762ba`. Le correctif de
reset (S1) a été accepté, intégré et publié sur `dev` à `317d1db`.
S2 est accepté, intégré et publié sur `dev` à `c4f0135`.
S3 et S4 sont intégrés et publiés sur `dev` à `e03e9e2` et `dc8a9c7`.
P4.3.1 est intégrée et publiée à `d2e9ca7`. P4.3.2 est intégrée dans `dev`
à `a445967`. P4.3.3 est acceptée, intégrée et publiée sur `dev` à `2cfec30`.
P4.3.4 et son complément sur la politique de release sont intégrés et
publiés sur `dev` à `d32f68b`. Le mainteneur a accepté P4.3.5, l’a intégrée
et publiée sur `dev` à `7a95d2a`, puis a supprimé la branche de travail.
P4 et la transition Clisati sont clôturées. P5.0 est intégrée et publiée
sur `dev` à `4ba82ab`. P5.1 est acceptée, intégrée et publiée sur `dev`
à `e6334c4` et `13a1019`. P5.1.1 est acceptée localement, intégrée et
publiée sur `dev` à `cae098d`. P5.2.1 est acceptée, intégrée et
publiée sur `dev` à `c018b74`. P5.2.2 est définitivement clôturée.
Le lot technique est publié à `6764150` et sa clôture à `8fb7371` sur `dev`.
[Preuves finales](../RELEASE.md#cloture-p522).
P5.2.3a est clôturée sur `dev` à `6b64060`. Les corrections SEC-01 à SEC-07
de P5.2.3b sont intégrées à `3f5e0ad`. La prévalidation sans secrets est
acceptée sur `2e191be` et SEC-03 est clôturé avec les
[réserves documentées](../RELEASE.md#p523b-prevalidation-acceptee).
La qualification avec les identités Apple est définitivement acceptée
sur `1552d65`. Sa clôture documentaire est publiée sur `dev` à `37f5df9`.
[Preuves de clôture](../RELEASE.md#cloture-p523b).
P5.3a est intégrée à `1ef437e`. P5.3b.1 est acceptée, intégrée et publiée
sur `dev` à `1fa05f1`. P5.3b.2 est acceptée après qualification native
Linux AMD64 sur `5b065f5`, intégrée et publiée sur `dev` à `850aa08`.
P5.3b.3 est acceptée sur `6fa8a5c`, intégrée et publiée sur `dev` à `c832a94`.
[P5.3b.4](../RELEASE.md#p53b4-cloture-apfs) est qualifiée sur APFS isolé
en ARM64 et Intel à `c91b309`, puis [intégrée dans `dev`](../RELEASE.md#p53b4-integration)
à `8e379fc`. Le périmètre de préparation P5.3 est définitivement intégré
à `1f31318`. Le tap stable public est initialisé et protégé.
[Clôture et preuves](../RELEASE.md#p53-cloture-preparation).
[Intégration P5.3b.1](../RELEASE.md#p53b1-integration) ·
[Qualification AMD64](../RELEASE.md#p53b2-linux-amd64).
[Validation bilingue](../P34_BILINGUAL_VALIDATION.md) ·
[Rapport P4.1](../P41_LEGACY_REFERENCES.md) ·
[Rapport P4.2](../P42_RELEASE_CONSISTENCY.md).

### Rappel historique P0 à P2

P0.1 à P0.3 et P1.1 à P2.4 sont terminées.
Le corpus P2.5 est publié. P2.6 est terminée et publiée sur `dev` à `91efab0`
après recette macOS avec Ghostty. La [feuille de route de lancement](#lancement-public-p3-p6)
prépare les travaux P3.1 à P6. Le stockage initial (`25c344b`) est complété par les
corrections acceptées de `fix/progress-storage-hardening` (P1.1b).
Migration fonctionnelle V2 partielle. P1.2 est terminée et validée : implémentation
`e7b4170` et complément de tests `a60c819`, depuis `dev` à `1f61cb9`.
Son intégration et sa publication sur `dev` sont réalisées à `be2bf2b`.
P1.3 est terminée, validée et intégrée dans `dev` à `db40d00`.
P1.4 est terminée et validée après recette réelle dans Terminal.app sous macOS.
P1 est clôturée et intégrée dans `dev` à `ef9b0a5`. P2.0 est terminée et
approuvée le 8 novembre 2026, intégrée et publiée à `91f13c6`.
P2.1 est terminée et validée le 8 novembre 2026 sur `feat/pedagogical-metadata`,
base `91f13c6`. La finalisation autorise commit, intégration par fast-forward
dans `dev` et publication de `origin/dev`, en conservant la branche de travail.
P2.1 est intégrée et publiée à `ab2096c`. P2.2 est intégrée et publiée à
`3ecdf9c` après huit essais manuels dans Terminal.app le 9 novembre 2026.
P2.3 est intégrée et publiée à `1e0c396` après six essais manuels le même jour.
P2.4 est intégrée et publiée sur `origin/dev` à `f096eec` après huit tests
manuels réussis dans Terminal.app.

## P0 — Simplification du périmètre

- [x] Formaliser la vision V2 et la distinguer de l'implémentation dans les documents.
- [x] Charger exclusivement les chapitres intégrés pour CLI/TUI et leur liste,
  sans charger les anciens YAML utilisateur ; conserver intégralement leurs fichiers.
- [x] Retirer la lecture et les diagnostics du TOML dotfiles de la surface CLI/TUI
  (P0.2), sans toucher aux anciens fichiers utilisateur.
- [x] Retirer `init`, `scan`, `generate`, `directory`, `search`, `show`,
  `--config` et les écrans Configuration, Scan et Annuaire.
- [x] Découpler les métadonnées de `chapter` du catalogue ; retirer génération,
  conversion vers l'annuaire, packages abandonnés et dépendance TOML (P0.3 intégrée).
  Conserver le corpus, les moteurs, les contrôles terminal et le chemin JSON existant.
- [x] Conserver les vérifications techniques TTY, dimensions, couleurs et capture
  clavier ; ne pas les confondre avec la détection d'outils ou de dotfiles.
- [x] Tester sur des données synthétiques que le changement de chargement ne
  supprime, ne déplace, ne réécrit ni ne purge les anciennes données JSON/YAML/TOML.
  Le premier lancement et les consultations ne doivent provoquer aucune migration écrite.

## P1 — Fiabilité des entraînements — terminée et validée

Clôture validée le 8 novembre 2026 après réussite des huit tests manuels P1.4
dans Terminal.app sous macOS, sans défaut bloquant ou important. Les compléments
non réalisés sont conservés explicitement dans la section différée ci-dessous.

- [x] Sauvegarder atomiquement la progression ; conserver les champs et résultats
  historiques, refuser l'écrasement silencieux d'un JSON invalide ou non pris en charge
  (P1.1 terminée, corrections P1.1b acceptées). Temporaire voisin, Sync, fermeture et renommage ;
  nouveaux fichiers privés et modes POSIX existants conservés. Un seul écrivain,
  sans garantie contre une coupure électrique ni copie des ACL/attributs étendus.
  P1.1b traite exclusivement les `null` invalides, l'ouverture des cibles en écriture
  sans troncature et les tests d'erreurs et d'ordre des opérations `Sync`/`Close`.
- [x] Partager la règle d'enregistrement CLI/TUI ; persister chaque réponse
  réellement soumise, sans doublon lors du feedback, d'un retour ou d'une sortie
  (P1.2 terminée et validée). Sauvegarde avant feedback ; erreur visible et réponse
  TUI conservée pour une nouvelle tentative de sauvegarde.
- [x] Ne pas créer de tentative pour l'aide, une solution affichée, la navigation
  ou un EOF vide ; tester retries, EOF après réponse et interruption
  (P1.2 terminée et validée). Validations sans texte ignorées ; compteurs v1 inchangés.
- [x] P1.4 : afficher et sélectionner les choix des cinq QCM dans la TUI avec
  flèches/j/k, Entrée, feedback et explication ; réutiliser correction P1.3 et
  enregistrement P1.2. Tests du corpus, interruptions, sauvegarde unique et erreurs
  réussis ; recette réelle dans Terminal.app validée.
- [x] P1.4 : lancer directement Keyboard shortcuts lorsqu'un seul chapitre de
  capture existe ; réutiliser le moteur dédié et conserver le navigateur sinon.
  Start training et Browse chapters conservent leurs comportements existants.
  Essais sous pseudo-terminal et recette réelle dans Terminal.app réussis.
- [x] Recette Terminal.app préalable rapportée par l'utilisateur : bannière,
  palette, navigation, aide complète, footer compact aux dimensions testées,
  redimensionnement, thèmes, progression et capture validés. Pas de refonte de layout.
- [x] Corriger les commandes sans effacer casse, options ou espaces significatifs ;
  garder les variantes explicites et la normalisation des raccourcis
  (P1.3 terminée et validée). Routage commun par `chapter.Item.MatchAnswer` ;
  espaces normalisés uniquement pour mots/pipes simples, autres commandes
  littérales, noms pédagogiques nus tolérants à la casse et raccourcis dédiés.
  Corpus et progression inchangés ; variantes, QCM, faux positifs, parcours
  CLI/TUI et sept mutations testés. Les équivalences complexes non déclarées
  et changements de casse des libellés de workflow ne sont pas déduits.
  Après revue : collage multiligne refusé avant Bubbles (terminal et `Ctrl+V`),
  sans tentative ni écriture ; reprise après édition et tabulations de bord
  testées dans les deux interfaces, raccourcis inchangés.
- [x] Donner priorité à la saisie des réponses et des filtres avant les raccourcis globaux (navigation P0.2).
- [x] Valider la capture réelle, les interruptions, la restauration du terminal et
  le retour TUI dans Terminal.app sous macOS. Les compléments relatifs aux terminaux
  indisponibles et aux cas d'erreur restent différés.
- [x] Démarrer directement un chapitre textuel depuis Start training, sans configuration
  ni activation implicite de capture brute (P0.2).

<a id="p2--feuille-de-route-pedagogique"></a>

## P2 — Feuille de route pédagogique

La [décision P2.0](../DECISIONS.md#2026-11-08--p20--evolution-pedagogique)
complète la V2. L'audit pédagogique des 68 exercices est déclaré validé par la
demande du 8 novembre 2026 : appliquer ses orientations, sans refaire cet audit
ni rouvrir P1. Les contrats YAML, filtres, ordre et préférences sont définis dans
la [spécification](../SPEC.md), qui fait référence pour les détails.

Ordre de réalisation **P2.0 → P2.1 → P2.2 → P2.3 → P2.4 → P2.5 → P2.6**.
Chaque sous-phase fonctionnelle fait l'objet d'une mission et d'une validation
distinctes.

### P2.0 — Cadrage documentaire — terminée et validée

Dépendance : P1 validée, base `ef9b0a5`.

- [x] Définir le périmètre terminal/CLI, les modules manuels, les trois niveaux,
  le mélange et l'exception guidée ; conserver les décisions historiques.
- [x] Décrire les métadonnées additives, les préférences séparées et les garanties P1.
- [x] Ordonner les sous-phases et préciser leur acceptation.

Acceptation : documents cohérents, liens locaux valides, diff limité aux références
Markdown autorisées et `git diff --check` réussi. Aucun Go, YAML, dépendance,
README ou fichier de configuration créé/modifié. Après validation documentaire,
la finalisation du 8 novembre 2026 autorise commit, fast-forward et publication
de ce seul cadrage ; aucun développement P2.1 n'est engagé.

### P2.1 — Métadonnées pédagogiques rétrocompatibles — terminée et validée

Dépendance : P2.0. Ne pas encore activer les filtres sur le corpus non annoté.

**Statut du 8 novembre 2026 : terminée et validée par l'utilisateur sur
`feat/pedagogical-metadata`, base `91f13c6`.**
Les champs, défauts et contrôles ci-dessous sont implémentés, testés et approuvés.
La validation de P2.2 est décrite ci-dessous. Tests ciblés et complets sans cache, vet, formatage Go
et diff contrôlés ; détails et limites dans [PROJECT_STATE.md](PROJECT_STATE.md).
Le corpus P2.1 de 10 YAML/68 exercices reste conservé comme fixtures de référence
dans P2.2. Les clés et mécanismes P1 sont préservés et aucun
filtre n'est activé.

- [x] Ajouter `difficulty` et `tools` à l'exercice, `family` et `learning_order`
  au chapitre selon SPEC ; conserver les champs historiques et les deux moteurs.
- [x] Valider les valeurs, listes de modules et identifiants sans nouveau catalogue.

Acceptation : les fixtures YAML historiques sans difficulté se chargent comme
Beginner, sans réécriture ni changement d'identifiants ; l'ordre absent reste
prudemment guidé. Valeurs explicites invalides, types inconnus, doublons de clés
et incohérences de QCM sont diagnostiqués. Les tests couvrent les trois niveaux,
les outils multiples, l'ancien format et le corpus intégré inchangé. Aucun import
automatique des YAML utilisateur, aucune modification du JSON de progression v1.

### P2.2 — Premier corpus V2 jouable et annoté — terminée et validée

Dépendance : P2.1. Appliquer l'audit validé, sans nouvelle revue exhaustive.

**Recette humaine validée le 9 novembre 2026 dans Terminal.app.** Les huit
essais ont réussi, dont le parcours Unix, les QCM CLI, la capture et la relecture
de la progression après interruption. Le corpus P2.2 comptait 39 exercices
dans neuf chapitres. Les tests sur fixtures confirment la conservation des résultats
historiques JSON v1. La durée des mini-leçons reste à confirmer par l'usage.
[Corpus et identifiants](../CORPUS_P2.md) · [Détail des validations](PROJECT_STATE.md)

- [x] Fournir un premier lot court dans les trois familles, avec un chapitre
  textuel Beginner du socle Unix utilisable sans outil tiers ni configuration.
- [x] Retirer du corpus actif les dépendances aux alias/fonctions personnels,
  workflows dotfiles et questions sur les logiciels graphiques hors périmètre.
  Le cas `Marked 2` est résolu par ce retrait, sans changer le correcteur P1.3.
- [x] Déclarer famille et ordre du chapitre, difficulté de chaque exercice et
  tous les modules tiers requis ; rendre chaque consigne autonome.
- [x] Documenter pour chaque clé conservée, nouvelle ou retirée le maintien ou
  changement d'apprentissage. Réorganiser les familles sans renommer les clés
  historiques pertinentes ni transférer de faux acquis.
- [x] Lever le complément différé d'affichage des choix QCM en CLI texte avant
  de déclarer ces leçons jouables dans les deux interfaces.

Acceptation : chaque famille est jouable ; les chapitres visent cinq à dix minutes.
Consignes, solutions, variantes, explications et portabilité sont vérifiées dans
les références officielles utiles. Les scénarios fournissent leur contexte sans
état réel ni réponse préalable ; aucune commande saisie n'est exécutée.
Tous les exercices tiers sont annotés avant d'activer leur sélection. Premier
lancement et consultations laissent les fixtures historiques JSON/YAML/TOML
intactes ; les entraînements enrichissent le JSON sans perdre les résultats retirés.
Essais pédagogiques CLI texte, TUI et capture compatibles réalisés,
y compris choix QCM visibles et diagnostics des captures indisponibles.

### P2.3 — Sélection manuelle et préférences minimales — terminée et validée

Dépendance : P2.2, pour ne pas exposer des exercices tiers non annotés.
Implémentation sur `feat/cli-preferences` depuis `3ecdf9c`, validée le
9 novembre 2026 dans Terminal.app et publiée sur `dev` à `1e0c396`.
Voir les [commandes et le parcours TUI](PROJECT_STATE.md#p23--sélection-manuelle-et-préférences-minimales-terminée-et-validée).

- [x] Permettre d'activer séparément les modules tiers issus du corpus et de
  choisir le niveau par défaut ; conserver le socle Unix toujours accessible.
- [x] Ajouter le stockage facultatif de préférences décrit dans SPEC, distinct
  de la progression, avec des fonctions concrètes dans les packages existants.
- [x] Raccorder les choix CLI/TUI aux composants existants, sans refonte de
  navigation ; conserver `--config` et les commandes de scan hors de l'interface.

Acceptation : sans préférences, le socle Beginner démarre sans création de
préférences et sans installation tierce. Chaque module peut être activé/désactivé
sans scan ; un exercice multi-outils exige tous ses modules. Une modification
enregistrée est relue après relance ; un choix ponctuel n'est pas persisté. Absence, JSON invalide,
version inconnue, outil retiré et échec d'écriture suivent les diagnostics et
protections de SPEC. Aucun changement d'outils/niveau ne modifie la progression
v1 ou les anciens YAML/TOML ; `--progress` et `reset --yes` gardent leur périmètre.
Le prédicat d'éligibilité par module est disponible pour la préparation commune
de séance P2.4 ; aucun filtre n'est appliqué aux séances dans P2.3.

- [x] Recette humaine du 9 novembre 2026 : six tests Terminal.app réussis
  (défauts sans fichier, activation CLI, persistance, annulation et sauvegarde
  TUI, désactivation/navigation), sans anomalie signalée.

### P2.4 — Séances filtrées, guidées et mélangées — terminée

Implémentée sur `refactor/session-order` depuis `1e0c396`, puis intégrée et
publiée sur `origin/dev` à `f096eec`. Voir le [fonctionnement livré et les
limites](PROJECT_STATE.md#p24--séances-filtrées-guidées-et-mélangées).

- [x] Permettre de choisir Beginner, Intermediate ou Advanced au lancement de la
  séance, y compris depuis une fiche chapitre ; filtrer par niveau exact.
- [x] Former une liste éligible puis mélanger une seule fois par nouvelle séance
  ordinaire/révision ; garder l'ordre en mémoire jusqu'à la sortie.
- [x] Pour un chapitre guidé, proposer Apprendre en ordre éditorial et Réviser
  en ordre aléatoire, sans marqueur persistant de première séance.
- [x] Adapter les décomptes et accès Start training / Keyboard shortcuts aux
  exercices éligibles, sans refonte visuelle ; calculer les acquis actifs par
  intersection d'identifiants, sans purger l'historique.

- [x] Valider les huit tests manuels dans Terminal.app.

Acceptation : pour zéro, un ou plusieurs exercices, chaque liste est une
permutation exacte de l'ensemble éligible, sans omission ni doublon. Deux tirages
identiques sont permis ; les tests vérifient l'invariant, pas une différence
systématique. Aide, feedback, retour de capture, redimensionnement, erreur de
sauvegarde puis nouvelle tentative ne changent pas l'ordre ou la clé enregistrée.
Les filtres et préférences restent figés pendant la séance. Une sélection vide
explique la cause sans tentative ni écriture ; le socle reste consultable.
Apprendre conserve l'ordre filtré et Réviser remélange ; retry/révision des erreurs
ajoutent uniquement les réponses réellement soumises selon P1.2. Les tests et
essais couvrent CLI, TUI et capture, avec conservation des résultats v1 retirés,
compteurs cumulés et absence de faux acquis. Le corpus source ne change pas d'ordre.

<a id="p25--enrichissement-par-chapitre-et-par-niveau--en-cours"></a>

### P2.5 — Enrichissement par chapitre et par niveau — corpus publié

Les parcours P2.2 à P2.4 sont validés. Le [lot 1 Unix/Shell](../CORPUS_P25_LOT1.md)
ajoute 18 exercices dans trois chapitres et relit les 39 exercices existants.
Le premier lot est terminé et validé après la recette finale dans Ghostty
sur macOS le 10 novembre 2026 : T01 à T08 sont réussis, dont T07. Les 57
exercices sont acceptés. Le lot 1 est intégré et publié sur `dev` à `b809151`.
Le lot 2 ajoute 18 exercices, soit 75 au total. Il est terminé et validé
après la recette finale sous Ghostty sur macOS le 10 novembre 2026.
Il est intégré et publié sur `dev` à `4320650`.
[Rapport du lot](../CORPUS_P25_LOT2.md)

- [x] Vague 1 « Repères, fichiers et droits » publiée sur `dev` à
  `f97718a` : 46 ajouts dans `00` et `12`, 121 au total.
  [Rapport de vague](../CORPUS_P25_WAVE1.md).
- [x] Vague 2 « Flux, processus et environnement » publiée sur `dev` à
  `fd37fe4`. Les 48 ajouts dans `11` et `13` portent le corpus à 169 exercices.
  [Rapport de vague](../CORPUS_P25_WAVE2.md).
- [x] Vague 3 intégrée à `dev` à `a6af7b4`. Les 23 ajouts portent `01` à
  12 Beginner, 11 Intermediate et 8 Advanced. La base compte 192 exercices.
  [Rapport de vague](../CORPUS_P25_WAVE3.md)
- [ ] Valider la révision pédagogique de la vague 3.
- [x] Intégrer `14-recherche-texte-unix` à `dev` à `0178ab9`. Ses 48
  exercices portent le corpus publié à 240 exercices dans 13 chapitres.
  [Rapport](../CORPUS_P25_UNIX_TEXT.md)
- [ ] Faire la recette du chapitre 14 et mesurer la durée d'une séance
  Intermediate de 22 exercices.
- [x] Intégrer les 13 indispensables du lot sécurité des fichiers et
  processus à `dev` à `c9ad59c`. Le corpus publié compte 253 exercices.
  [Rapport du lot](../CORPUS_P25_UNIX_SAFETY_PROCESSES.md)
- [x] Intégrer les neuf indispensables de navigation et flux à `dev` à
  `d8b383a`. Le corpus publié compte 262 exercices.
  [Rapport du lot](../CORPUS_P25_UNIX_BASICS_FLOWS.md)
- [x] Implémenter et tester les 14 propositions utiles de l'audit,
  les parcours Git et outils modernes et le recentrage de `07` à `09`.
  Le corpus de 446 exercices dans 13 chapitres est publié sur `dev` à `ef5d6ba`.
  [Rapports par jalon](../CURRICULUM.md#enrichissement-par-lots)
- [x] Vérifier des parcours représentatifs lors de la recette P2.6.
  Les preuves par scénario figurent dans le [rapport](../P26_FINAL_ACCEPTANCE.md).
  Les ACL et `lsof` restent facultatifs.

Le minimum indicatif est de 30 exercices pour un chapitre général. Le volume
et la répartition des niveaux suivent les compétences à couvrir. Le référentiel
conserve la planification initiale des lots et le repère historique de 360
exercices. [Priorités P2.5](../CURRICULUM.md#enrichissement-par-lots)

Acceptation par lot : nouveaux identifiants pour nouveaux apprentissages,
métadonnées complètes, variantes explicites, explications et contexte vérifiés,
autonomie en ordre aléatoire et parcours guidé essayés. Décompte du corpus par
chapitre et par niveau, équilibre des formats et progression examinés.
Une lacune est documentée et reste ouverte si la seule solution est un doublon
ou une difficulté artificielle.
Aucune installation tierce nécessaire, aucune exécution pédagogique et aucune
extension de schéma de progression, moteur adaptatif ou répétition espacée.

### P2.6 — Recette d'ensemble validée sur macOS

Clôture intégrée et publiée sur `dev` à `91efab0` après la recette macOS.

- Lot 1 (sécurité et capture) publié dans `dev` à `fb29a22`.
- Lot 2 (lisibilité et navigation) publié dans `dev` à `0b8bddb`.
  Les commandes restent visibles pendant la lecture paginée, et la CLI
  propose un parcours textuel si la TUI est indisponible.
- Lot 3 (séances courtes et progression) publié dans `dev` à `1f53b29`.
  [Contrat des lots et des reprises](../SPEC.md#répondre-comprendre-et-poursuivre).
- [x] Lot 4 : contrôles automatisés et essais sous pseudo-terminal sur macOS,
  compilation croisée Linux/BSD et documentation. Une sortie involontaire
  en CLI textuelle a été reproduite. [Rapport et preuves](../P26_FINAL_ACCEPTANCE.md).
- [x] Exécuter H01 à H11 sous macOS avec Ghostty. Apprendre a duré 1 min 20 s
  (6/6) et Réviser 1 min 58 s (4/6).
  [Observations physiques](../P26_FINAL_ACCEPTANCE.md#checklist-physique-sur-mac).
- [x] Valider P2.6 sur macOS. Le mainteneur a confirmé les flèches H08,
  Ctrl+B/F et le séparateur CLI après correction sur
  `fix/p26-physical-acceptance`. Les réserves H05 et H09 sont consignées
  dans le [rapport de clôture](../P26_FINAL_ACCEPTANCE.md#critères-de-clôture).
- La validation native sur Linux et BSD reste à faire. La compilation
  croisée a réussi pendant le lot 4.

Améliorations non bloquantes issues de la recette P2.6 :

- [ ] Revoir la difficulté des exercices Beginner jugés difficiles pendant la
  recette.
- [ ] Examiner l'ergonomie des QCM à partir des observations de recette.

<a id="lancement-public-p3-p6"></a>

## Dépendances du lancement public

Les objectifs sont fixés par la [décision P3.0](../DECISIONS.md#p30-politique-linguistique-et-lancement),
à partir du [cadrage historique du 10 novembre](../CLI-DRILL_ROADMAP_LANCEMENT_GITHUB.md).
Le tableau reprend les dépendances du lancement, y compris les étapes
de préparation déjà réalisées.

| Moment | Travaux et conditions |
| --- | --- |
| Préparation commune | Mettre en œuvre la licence MIT choisie et qualifier les cibles de distribution, auditer les références V1, inventorier les textes et concevoir la localisation. |
| Avant la candidate | P5.4, l’optimisation CI et la chaîne de release sont intégrées dans `dev`. La remédiation du [rapport différentiel](#audit-differentiel-final) est intégrée au SHA de la candidate. |
| Version candidate | La [qualification de `v1.0.0-rc.2`](#p51-premiere-candidate) et l’acceptation des réserves macOS ont clôturé P5 le 16 décembre 2026. |
| Lancement | Suivre P6.1 à P6.6 dans l’ordre. La release publique bilingue exige traductions et recettes validées, binaires et installateurs vérifiés, validation de [P5.1.1](#p511-shell-independence), README fidèle, Pages et Wiki EN/FR, licence et contribution. Les annonces suivent un essai complet de découverte, d’installation et de première séance. La [publication de `v1.0.0`](#p66-publication-officielle) et la communication requièrent une autorisation explicite. |
| Après `v1.0.0` | Publier le [retour d’expérience technique P7 sur beabot.fr](#p7-fiche-projet-clisati). |

Le choix entre bêta technique et sortie publique unique reste ouvert.
Une bêta apporte des retours plus tôt sur les plateformes et l'installation,
avec une diffusion et un suivi supplémentaires. Une sortie unique concentre
la préparation sur une version et reporte ces retours après sa publication.
Les critères de lancement restent les mêmes dans les deux cas.

<a id="p3--internationalisation-fren"></a>

## P3 — Internationalisation EN/FR

La [spécification](../SPEC.md#politique-linguistique-p3) fixe le contrat.
Anglais universel par défaut. Français et anglais sélectionnables dans la CLI
et la TUI, avec persistance du choix et conservation des réglages existants.
Même progression JSON v1 dans les deux langues.

### P3.1 — Architecture de localisation

- [x] Inventorier les chaînes CLI/TUI, y compris aides, erreurs précoces et
  capture, ainsi que les champs du corpus. Distinguer textes affichés,
  identifiants et fragments techniques. Voir l'
  [inventaire P3.1](../P31_I18N_ARCHITECTURE_AUDIT.md#3-inventaire-des-points-dentrée-et-des-chaînes).
- [x] Choisir le format des ressources et les interfaces d'accès aux
  traductions. Définir la couverture vérifiable et le traitement des réponses
  conceptuelles et des QCM. Préparer un petit lot représentatif.
- [x] Auditer le chargement, la validation et l'enregistrement des préférences.
  Comparer l'extension de `preferences.json` v1 et un passage justifié en v2.
  Décrire comment la nouvelle version lira les préférences valides et
  conservera les modules et la difficulté à la mise à niveau, selon la
  [décision du 13 novembre](../DECISIONS.md#p30-compatibilite-des-preferences-en-pre-release).
  Définir l'accès au choix de langue en CLI/TUI.

Les choix implémentés sur `dev` à `579f0e4` sont le catalogue Go typé, les
blocs YAML `text.en`/`text.fr`, les IDs QCM et les préférences JSON v1 avec
`language` facultatif. La CLI propose `prefs --language en|fr` ; la TUI
applique la langue après sauvegarde réussie avec `s`.

La conception est prête pour P3.2 et P3.3 lorsque ses choix et compromis
sont documentés et que la matrice sur fixtures synthétiques couvre l'absence
de fichier ou de champ, `en`, `fr`, les valeurs invalides, la sauvegarde
explicite et la mise à niveau. Elle vérifie la préservation des réglages
valides et l'absence d'écriture au lancement et à la consultation.

### P3.2 — CLI et TUI

- [x] Localiser les menus, aides, navigation, réglages, feedback et diagnostics
  des deux interfaces et des deux moteurs. Rendre visible le choix de langue
  et permettre son enregistrement sans modifier les modules ni le niveau.
- [x] Vérifier le démarrage en anglais quelles que soient les variables
  régionales, la sélection explicite, l'annulation, les erreurs de lecture
  ou d'écriture et la relance dans la langue enregistrée.

L'implémentation et les contrôles automatisés sont intégrés à `579f0e4`.
La recette physique partielle et les limites sont consignées dans le
[rapport Ghostty](../P3_LOT4_RENDERING_FIX.md). Ces cases ne clôturent pas
la validation bilingue globale P3.4.

La recette vérifie que les deux interfaces répondent dans la langue choisie.
Les consultations et la lecture d'une préférence ancienne restent en lecture
seule. Une langue invalide produit un diagnostic sans réparation.

### P3.3 — Corpus pédagogique

- [x] Corpus implémenté le 5 décembre, intégré et poussé sur `dev` le
  7 décembre 2026 à `579f0e4`. Les 13 chapitres et 446 exercices
  actifs ont leurs titres, descriptions, consignes et explications en anglais
  et en français. Le pilote `00-premiers-pas` précède les lots navigation
  et outils CLI (01–06), lecture et édition (07–10), et Unix (11–14).
  Les 99 QCM ont 303 libellés par langue, dont 57 libellés techniques communs.
  Les trois réponses libres naturelles sont localisées. Les 344 autres
  réponses libres, commandes et raccourcis gardent leurs formes communes.
  Le [contrat YAML](../ARCHITECTURE.md#corpus-bilingue-p33) décrit le chargement.
- [x] Audit éditorial statique EN/FR communiqué pour les 446 exercices,
  dont 99 QCM et trois réponses naturelles. Les écarts P2/P3 ont donné lieu
  au lot correctif décrit ci-dessous ; l'audit ne vaut pas validation globale.
- [x] Corrections implémentées localement dans 26 exercices, dix YAML et
  deux fichiers de tests sur `content/p33-editorial-fixes`. Les validations
  annoncées et les invariants vérifiés sont consignés dans le
  [rapport du lot](../P33_EDITORIAL_FIXES.md).
- [x] Revoir le diff correctif ciblé. Revue du 7 décembre terminée, avec
  deux constats majeurs, un mineur et aucun bloquant.
- [x] Corriger les quatre consignes EN/FR concernées dans Atuin, Micro et
  ripgrep en conservant les réponses admises.
- [x] Exécuter les validations automatisées finales du lot local. Suites Go
  et race, vet, build, formatage, invariants et capture/rendu PTY réussis.
- [x] Correctif accepté, commité à `07edd91`, intégré par fast-forward et
  publié par le mainteneur. Base de validation `dev` à `dc97f1b`.
- [x] Le mainteneur a accepté le corpus bilingue P3.3 le 7 décembre,
  avec les limites documentées.

La revue humaine valide les formulations de chaque lot. Chaque clé identifie
le même apprentissage, avec la même bonne réponse conceptuelle et le même
niveau. Les commandes gardent leur syntaxe et les séquences capturées leur
signification.

Les essais Ghostty communiqués le 5 décembre 2026 confirment un échantillon
EN/FR de `00-premiers-pas`, ses feedbacks, la conservation de l'acquis entre
langues et le défilement après redimensionnement. La campagne manuelle a été
arrêtée à la demande du mainteneur avant les QCM et les trois réponses
naturelles. La couverture physique partielle reste consignée comme preuve
historique de cette campagne.
Voir le [bilan partiel](../P3_LOT4_RENDERING_FIX.md#recette-physique-partielle-du-corpus-p33).

### P3.4 — Validation bilingue

- [x] Couverture automatisée obtenue pour le chargement du corpus EN/FR,
  la complétude structurelle, les identités QCM et les variantes ciblées.
- [x] Couverture automatisée obtenue pour la conservation du JSON v1
  synthétique pendant les changements de langue et la reconnaissance en
  français d’un exercice acquis en anglais, sans nouvelle tentative.
  Les tests couvrent aussi des parcours CLI/TUI, la capture et le rendu
  dans quatre variantes PTY.
- [x] Vérifier les ressources d’interface et les fragments techniques et
  définir les contrôles bloquants de la version candidate.
- [x] Compléter la matrice automatisée EN/FR sur Réviser de bout en bout,
  les QCM, les trois réponses naturelles et les diagnostics ciblés.
  Consolider les preuves d’équivalence et exécuter les suites Go et PTY.
- [x] Le mainteneur a accepté le lot P3.4 et ses limites le 7 décembre.
- [x] Le mainteneur a commité, intégré par fast-forward et publié P3.4 à
  `93e5760`. Cette intégration clôture P3 selon la
  [décision du 7 décembre](../DECISIONS.md#cloture-p3).

La [validation automatisée P3.4](../P34_BILINGUAL_VALIDATION.md) est
terminée. La campagne Ghostty historique fournit les preuves physiques
partielles consignées en P3.3. La couverture par les tests d’intégration
et PTY suffit pour ce lot selon la [politique de validation](../../AGENTS.md#politique-de-validation).
Le passage à l'anglais par défaut et la commande effectivement livrée pour
choisir le français figurent dans les notes de version P5.

## P4 — Nettoyage des références V1

- **P4.1 — Préparation historique à la traduction.** L’inventaire des
  textes visibles et leur harmonisation figuraient dans le cadrage avant
  P3.3. Le titre « Git essentiel » et la clé
  interne `10-workflows-dotfiles` illustrent le rôle distinct de ces champs.
- [x] **P4.1 — Inventaire, nettoyage et validations.** Descriptif bilingue
  de Git essentiel, diagnostic d’activation des modules, suivi P3/P4 et
  contrôles des aides, du corpus et de la compatibilité.
  [Rapport P4.1](../P41_LEGACY_REFERENCES.md).
- [x] **P4.1 — Acceptation, intégration et publication.** Lot accepté
  par le mainteneur, intégré par fast-forward et publié sur `dev` à `d366138`.
- [x] **P4.2 — Revue documentaire de la version candidate.** Aides EN/FR,
  commandes, exemples, parcours, chiffres et limites vérifiés. README et
  documentation active harmonisés. La sélection par famille dans la TUI
  reste un écart mineur documenté, sans incidence sur l’ordre des lots.
  Le mainteneur a accepté la revue et ses résultats.
  [Rapport P4.2](../P42_RELEASE_CONSISTENCY.md).
- [x] **P4.2 — Intégration et publication.** Avance rapide et publication
  de `dev` à `af762ba` par le mainteneur.

<a id="correctif-prioritaire-de-reset"></a>

### S1 — Sécurisation de reset

- [x] **Correctif et validation locale.** Sur `fix/progress-reset-safety`,
  la reconnaissance du JSON v1 précède toute suppression. Les tests sur
  données synthétiques couvrent les cibles étrangères, les répertoires,
  les liens terminaux, les fichiers à plusieurs liens et les préférences.
  Confirmation et refus EN/FR vérifiés. La dernière vérification d’identité
  réduit la fenêtre avant suppression. Le modèle reste celui d’un seul
  écrivain. [Preuves et limites](../PROGRESS_RESET_SAFETY.md).
- [x] **Audit indépendant et acceptation.** Accepté avec RST-01 et RST-02 dans
  le modèle local à un seul écrivain. [Bilan](../SECURITY_AUDIT.md).
- [x] **Intégration et publication.** Le mainteneur a intégré S1 par
  fast-forward et publié `dev` à `317d1db`.

### Remédiation de sécurité

- [x] **S2 — Implémentation et validation locales du stockage**
  (`fix/storage-write-safety`). Reconnaissance v1 avant mutation, lectures
  bornées, contrôles d’identité et publication atomique. APP-01, le volet
  stockage d’APP-03 et RST-01 sont traités. APP-04 et RST-02 sont réduits
  dans le modèle à un écrivain. Les résultats, alertes et limites par
  plateforme figurent dans le [rapport S2](../STORAGE_WRITE_SAFETY.md).
- [x] **S2 — Acceptation.** Le mainteneur accepte le lot et l’architecture
  `internal/storage`, les risques résiduels APP-04 et RST-02 et l’absence
  du RED expérimental de bout en bout pour APP-01. S2-ACL-01, S2-TUI-01 et
  S2-TUI-02 sont corrigés. La validation native NetBSD et S2-PORT-01
  relèvent de P5. [Décision](../DECISIONS.md#2026-12-10--acceptation-définitive-de-s2).
- [x] **S2 — Intégration et publication.** Le mainteneur a publié `dev` à
  `c4f0135` et supprimé la branche de travail S2.
- [x] **S3 — Correctif et validation locale** (`fix/clipboard-safety`).
  APP-02 corrigé par le collage natif encadré et la suppression des accès
  applicatifs au presse-papiers. La TUI borne l’insertion et la capture
  rejette les collages encadrés. [Preuves et limites](../CLIPBOARD_SAFETY.md).
- [x] **S3 — Acceptation.** Preuves RED → GREEN, collage natif sous PTY et
  dépendance transitive `atotto/clipboard` acceptés. Recette physique
  Ghostty facultative, non réalisée.
- [x] **S3 — Intégration dans `dev` à `e03e9e2`.** La référence locale
  `origin/dev` pointe sur le même commit.
- [x] **S4 — Correctif et validation locale** (`fix/input-diagnostics-safety`).
  APP-03 pour les entrées restantes et APP-05 pour les diagnostics.
  [Preuves et limites](../INPUT_DIAGNOSTICS_SAFETY.md).
- [x] **S4 — Acceptation.** APP-03 est corrigé dans le périmètre retenu et
  APP-05 sur les parcours examinés. Les validations automatisées et les
  limites résiduelles du collage terminal sont acceptées. La validation
  native est limitée à macOS ARM64. [Décision](../DECISIONS.md#acceptation-s4).
- [x] **S4 — Intégration et publication dans `dev` à `dc8a9c7`.**
  Les lots S1 à S4 sont clos.

### P4.3 — Renommage et identité Clisati

Après intégration de S4, préparer le changement d’identité du logiciel
avant P5. Conserver les dossiers locaux et les worktrees, la configuration
de développement, l’historique Git, les identifiants pédagogiques et les
références historiques. Le chantier ShellReflex reste hors périmètre.

- [x] **P4.3.1 — Cadrage et correction d’APP-06.** Recherche
  préliminaire sur Clisati, inventaire, stratégie de transition et
  correctif XDG validé sur macOS ARM64.
  [Résultats et réserves](../CLISATI_TRANSITION.md).
- [x] **P4.3.1 — Acceptation, intégration et publication.** Le mainteneur
  a intégré et publié `dev` à `d2e9ca74d5bfe2f951a0038a77bd9e9140d48918`.
  La régularisation documentaire est terminée et Go 1.23.0 a été vérifié sur cette base.
- [ ] Avant diffusion, approfondir les antériorités du nom dans les territoires
  et classes pertinents.
- [x] **P4.3.2 — Renommage technique et validation locale.** Le module
  `github.com/benabot/clisati`, le point d’entrée `cmd/clisati/`, la CLI/TUI
  EN/FR, les complétions et les scripts PTY utilisent l’identité Clisati.
  La [sélection du répertoire compatible](../CLISATI_TRANSITION.md#compatibilite-p432)
  passe les tests sur JSON v1 historique. Go 1.23.0 vérifié avant et après.
  [Validations P4.3.2 et limites](../CLISATI_TRANSITION.md#validation-p432).
- [x] **P4.3.2 — Acceptation par le mainteneur le 11 décembre 2026.**
  [Décision](../DECISIONS.md#acceptation-p432).
- [x] **P4.3.2 — Intégration dans `dev` par le mainteneur.** `a445967`
  figure dans `dev` et la référence locale `origin/dev`.
- [x] **P4.3.3 — Mise en œuvre de l’identité visuelle validée.** Bannière
  Slant Spectrum, format compact, bannières README et ressources graphiques.
  [Charte et recette physique](../BRAND.md).
- [x] **P4.3.3 — Recette physique initiale.** Le mainteneur confirme le dessin,
  la signature, le respect du fond et `NO_COLOR` sur fond clair et sombre.
- [x] **P4.3.3 — Correction du contraste sur fond blanc.** Variante True Color
  claire, styles du menu d’accueil et recette avec dossiers `bin/` et `data/`.
- [x] **P4.3.3 — Recette physique finale et acceptation technique et visuelle le 11 décembre 2026.**
  Terminal macOS sur fond blanc, Ghostty sur fonds colorés et iTerm sur fond noir.
  [Résultats et réserve acceptée](../DECISIONS.md#acceptation-p433).
- [x] **P4.3.3 — Intégration et publication dans `dev` à `2cfec30`.**
  Le mainteneur a supprimé la branche de travail après intégration.
- [x] **P4.3.3 — Bannière claire du README sur GitHub.** Rendu validé par le
  mainteneur.
- [ ] **P4.3.3 — Bannière sombre du README sur GitHub.** Balisage et SVG
  contrôlés en P4.3.4. Validation visuelle humaine à confirmer.
- [x] **P4.3.4 — Harmonisation documentaire réalisée localement.** Les
  références actives reflètent Clisati. Les décisions, rapports et usages
  historiques de CLI-Drill sont préservés.
  [État et contrôles](PROJECT_STATE.md#p434--harmonisation-documentaire-intégrée-et-publiée).
- [x] **P4.3.4 — Acceptation locale par le mainteneur le 11 décembre 2026.**
  Le complément sur la politique de release est accepté. P5.0 et P6.6
  sont inscrites dans la feuille de route. Le lien historique cassé
  dans le rapport P3.1, l’absence de sélection par famille dans la TUI
  et la validation visuelle de la bannière sombre sur GitHub restent
  non bloquants. [Décision](../DECISIONS.md#acceptation-p434).
- [x] **P4.3.4 — Intégration et publication dans `dev` à `d32f68b`.**
- [x] **P4.3.5 — Validation locale de l’ensemble de la transition.** Suites Go
  aux deux versions, CLI et TUI EN/FR, capture et rendu PTY, invariants
  du corpus et compatibilité des données JSON v1 vérifiés sur macOS ARM64.
  [Validations et limites](../CLISATI_TRANSITION.md#validation-p435).
- [x] **P4.3.5 — Acceptation locale par le mainteneur le 11 décembre 2026.**
  L’ensemble des résultats, réserves et limites de validation est accepté.
  [Décision](../DECISIONS.md#acceptation-p435).
- [x] **P4.3.5 — Intégration et publication sur `dev` à `7a95d2a`.**
  La suppression de la branche de travail par le mainteneur et la
  [clôture de P4](../DECISIONS.md#cloture-p4) sont consignées.
- [x] **P4.3.6 — GitHub.** Le mainteneur a renommé le dépôt en
  [`benabot/clisati`](https://github.com/benabot/clisati), configuré le
  remote SSH `git@github.com:benabot/clisati.git` et vérifié le fetch.
  La vérification des bannières sur GitHub reste suivie en P4.3.3.

## P5 — Distribution multiplateforme

P5 est définitivement clôturée le 16 décembre 2026. Le lot final est
intégré dans `dev` à `cd90738e4b583caff3bf1a001c55953f9a5ac36a`, avec
16 jobs réussis, Snapshot #49 à la tentative 3 et attestation 82098405.
[Preuves](../RELEASE.md#cloture-p5) ·
[Décision](../DECISIONS.md#decision-cloture-p5).

- [x] **[P5.0 — Politique Git et versionnement des releases](#p50-politique-git-versionnement).**
  Acceptée, intégrée et publiée sur `dev` à `4ba82ab` le 11 décembre 2026.
  Le mainteneur a activé et vérifié via l’API GitHub les trois rulesets.
- [x] <a id="p51-licence-et-cibles"></a> **P5.1 — Licence MIT et qualification des plateformes.**
  Acceptée le 11 décembre 2026. Licence MIT et notices
  ajoutées, Go 1.26.0 déclaré, stockage évalué et conservé. Go 1.26.12 et
  1.27.5 passent la campagne native et PTY sur macOS ARM64 et compilent les
  quatre cibles envisagées. Intégrée et publiée sur `dev` à `e6334c4`,
  avec le complément de provenance graphique à `13a1019`.
  S2-PORT-01 reste ouvert. Les qualifications natives
  macOS AMD64 et Linux ARM64/AMD64 seront mutualisées en P5.2/P5.3
  avant leur annonce comme cibles officiellement prises en charge.
  [Matrice et réserves](../COMPATIBILITY.md) ·
  [Notices tierces](../../THIRD_PARTY_NOTICES.md).
- [x] **[P5.1.1 — Shell Independence & Runtime Dependencies Audit](#p511-shell-independence).**
  Inventaire et qualification locale macOS ARM64 acceptés, intégrés et
  publiés sur `dev` à `cae098d`. La qualification définitive
  de l’autonomie des artefacts relève de la première candidate publiée.
- [x] **P5.2 — Chaîne de release.** La convergence de P5.2 et P5.3
  a permis la [prérelease obligatoire](#p51-premiere-candidate).
  La publication stable suit le déroulement de P6.6.
  - [x] <a id="p521-snapshots"></a> **P5.2.1 — GoReleaser et snapshots.**
    Configuration OSS 2.20.6 et Go 1.27.5 éprouvées localement depuis
    `cae098d`. Quatre archives et checksums vérifiés. Parcours du binaire
    macOS ARM64 extrait réussi sous confinement. Acceptée, intégrée et
    publiée sur `dev` à `c018b74`. [Preuves](../RELEASE.md).
  - [x] <a id="p522-ci"></a> **P5.2.2 — GitHub Actions, CI multiplateforme et contrôles de publication.**
    Lot technique publié à `6764150`, clôture définitive sur `dev` à
    `8fb7371` avec dix jobs réussis et attestation des quatre archives.
    [Preuves finales](../RELEASE.md#cloture-p522).
  - [x] **P5.2.3 — Signature Apple, notarisation et PKG universel.**
    - [x] **P5.2.3a — Chaîne locale.** Acceptée et publiée sur `dev`
      le 12 décembre 2026 à `6b64060` après neuf puis dix jobs réussis.
      [CI, Snapshot et attestation des quatre archives ordinaires](../RELEASE.md#cloture-p523a) ·
      [Acceptation et réserves](../DECISIONS.md#acceptation-p523a) ·
      [Procédure et preuves](../RELEASE.md#p523a-apple).
    - [x] **P5.2.3b — Automatisation sécurisée de la signature et de la
      notarisation Apple dans GitHub Actions.**
      - [x] Implémentation locale et [tests sans secrets](../COMPATIBILITY.md#apple-ci-tests).
      - [x] Revue indépendante **ACCEPTABLE SOUS CONDITIONS** et corrections locales SEC-01 à SEC-07.
      - [x] Lot accepté et intégré à `3f5e0ad` après neuf checks sur la branche
        temporaire et dix jobs ordinaires réussis sur `dev`.
      - [x] Première approbation sans secrets et résolution tardive du SHA confirmée.
        [Prévalidation interrompue faute de Go](../RELEASE.md#p523b-premiere-prevalidation).
      - [x] Correction Go intégrée à `2e191be`, avec neuf checks sur la branche
        temporaire et dix jobs ordinaires réussis sur `dev`.
      - [x] SEC-03 clôturé le 12 décembre après la
        [prévalidation distante sans secrets](../RELEASE.md#p523b-prevalidation-acceptee).
        Les refus testés uniquement en local restent consignés comme réserves.
      - [x] Portée de la clé d’équipe Developer sur toutes les applications
        Apple explicitement acceptée.
      - [x] [Qualification distante définitivement acceptée le 12 décembre](../RELEASE.md#cloture-p523b)
        sur `1552d65`. Deux acceptations Apple, deux qualifications natives,
        trois sujets attestés et nettoyage distant confirmé par le mainteneur.
        Clôture documentaire publiée sur `dev` à `37f5df9`. Dix jobs
        ordinaires réussis, workflow Apple ignoré au repos et branche supprimée.
- [x] **P5.3 — Préparation de l’installation.** [Clôture et preuves](../RELEASE.md#p53-cloture-preparation).
  - [x] **P5.3a — Implémentation et recette locale.** Cask à partir des
    artefacts attestés, canal de test distinct, installation Go depuis le
    SHA publié et correctif d’affichage, garde et versions du PKG
    exercés sans installation privilégiée. Les observations et limites
    par cible figurent dans la [matrice](../COMPATIBILITY.md#p53-installation).
    - [x] Neuf checks obligatoires réussis sur `14f54b4`.
      [CI](https://github.com/benabot/clisati/actions/runs/49113227311) ·
      [Snapshot](https://github.com/benabot/clisati/actions/runs/49113227224).
    - [x] Durcir les chemins privilégiés du PKG et vérifier
      leurs refus sur fixtures macOS sans privilèges.
      [Périmètre du garde](../RELEASE.md#p53-pkg-trust).
    - [x] Intégrer le correctif à `1ef437e` dans `dev`. CI et Snapshot
      réussis sur le SHA exact, avec attestation des quatre archives.
      [CI](https://github.com/benabot/clisati/actions/runs/49120075956) ·
      [Snapshot](https://github.com/benabot/clisati/actions/runs/49120075933) ·
      [Attestation](https://github.com/benabot/clisati/attestations/80576169).
  - [x] **P5.3b — Préparation sur les cibles natives.** Les campagnes
    convenues couvrent les préfixes standard et le cycle Installer sur APFS
    isolé. Les validations des fichiers finaux relèvent de la candidate.
    - [x] **P5.3b.1 — Linux ARM64.** Homebrew au préfixe standard et
      `go install` par SHA qualifiés localement avec tests hors ligne sur
      Debian 13.8 ARM64. Retrait des installations de recette et du tap
      confirmé. Générateur et relevé intégrés et publiés sur `dev`
      à `1fa05f1`.
      [Résultats et limites](../RELEASE.md#p53b1-linux-arm64) ·
      [Preuves de publication](../RELEASE.md#p53b1-integration).
    - [x] **P5.3b.2 — Linux AMD64.** Recette Homebrew locale et
      `go install` par SHA acceptés sur `5b065f5`, avec 20/20 scénarios
      natifs réussis. CI 4/4 et Snapshot 5/5 obligatoires réussis.
      [Preuves et limites](../RELEASE.md#p53b2-linux-amd64).
      - [x] Lot intégré et publié sur `dev` à `850aa08`.
    - [x] **P5.3b.3 — macOS ARM64 et AMD64.** Homebrew local et
      `go install` par SHA définitivement qualifiés sur `6fa8a5c`, avec
      20/20 scénarios sur chacun des deux runners natifs macOS 15.8.3.
      [Résultats et limites](../RELEASE.md#p53b3-macos).
      - [x] Clôture intégrée et publiée sur `dev` à `c832a94`.
    - [x] **P5.3b.4 — PKG natif sur APFS isolé.**
      - [x] Vérifier les références attestées, construire les cinq PKG
        de recette et tester les gardes extraits sans privilèges.
      - [x] Confirmer le refus réel sur `/usr/local/bin` en mode 0775
        sur les deux runners et la préservation du Cask Intel installé en premier.
      - [x] Valider `-type UDIF`, le montage, l’identité du disque,
        les droits et le nettoyage sur les deux runners macOS 15.8.3.
      - [x] Qualifier les six PKG sur APFS isolé à `c91b309`, avec
        [27/27 scénarios sur chaque architecture](../RELEASE.md#p53b4-cloture-apfs).
      - [x] Lot et clôture publiés dans `dev` à `8e379fc`.
        [CI, Snapshot et état Apple](../RELEASE.md#p53b4-integration).
    - [x] **P5.3b.5 — Tap Homebrew stable.** Dépôt public initialisé et protégé,
      garde d’autorisation et [procédure manuelle](../RELEASE.md#p53b5-tap).
- [x] **P5.4 — Préparation des paquets Debian directs, qualifiée en natif.**
  [Clôture et preuves](../RELEASE.md#p54-cloture-native).
  - [x] Construire et inspecter les paquets de recette ARM64 et AMD64
    à partir des archives Linux attestées, sans recompilation.
  - [x] Qualifier les paquets sur Debian 13.8 ARM64, vérifier la
    coexistence avec Homebrew et Go et retirer les trois installations
    de recette. [Résultats](../COMPATIBILITY.md#p54-debian-native).
  - [x] Qualifier les paquets sur Ubuntu 24.04.5 LTS AMD64. Première
    tentative réussie sur `8888829`.
    [Job natif](https://github.com/benabot/clisati/actions/runs/49333216324/job/151807820869).
- [x] **P5.4 — Intégration définitive.** Publiée dans `dev` à `6f40eb5`.
- [x] **Optimisation ciblée de la CI — Intégrée et qualifiée.** Neuf
  contrôles réussis sur `347843209c6314548ec59cd1e277addecf1e53dc`
  avant promotion. Sur `dev`, six jobs Snapshot réussis et les quatre
  archives attestées, sans second lancement des jobs CI.
  [Preuves](../RELEASE.md#ci-qualification-optimization).
- [x] **Finalisation de la chaîne de release — Intégrée dans dev.**
  Workflow de tag protégé, construction et qualification native,
  constructeur Debian intégré, lot attesté et publication via brouillon
  sous autorisation exacte. Le PKG est réservé à la qualification
  distincte pour les candidates et inclus dans le lot public des stables.
  [Procédure](../RELEASE.md#release-pipeline).
- [x] **Qualification GitHub ordinaire de la finalisation.** Neuf checks
  avant promotion de `7eda496`, puis Snapshot 44 et attestation des quatre
  archives sur `dev`. La chaîne privilégiée a ensuite réussi au tag RC2.
  [Preuves](../FINAL_DIFFERENTIAL_AUDIT.md#preuves).

Le premier lancement exige une licence disponible, des artefacts et
checksums vérifiés, des notes cohérentes et une installation native
reproductible pour chaque cible annoncée. Les instructions décrivent
les canaux éprouvés.
La release publique bilingue dépend de P3.4 et de la convergence P4 à P6.

<a id="p51-banniere-webp"></a>

### Ancienne bannière WebP

P5.2.1 exclut `docs/assets/cli-drill-hero.webp` des archives binaires
et des exports Git via `export-ignore`. P5.2.2 a contrôlé les deux
exports GitHub à `c018b74`. À `7eda496`, le ZIP produit par Go contenait
encore la bannière. Le lot de remédiation a retiré le fichier de l’arbre
de la candidate. La provenance, les droits et l’accès aux anciennes
révisions publiques relèvent d’un suivi distinct.
[Constat FD-02](../FINAL_DIFFERENTIAL_AUDIT.md#fd-02).
[Inventaire des ressources](../../THIRD_PARTY_NOTICES.md#corpus-et-ressources-graphiques).

<a id="p51-premiere-candidate"></a>

### Release candidate v1.0.0-rc.2 et qualification finale

La première **Pre-release** publiée est
[`v1.0.0-rc.2`](https://github.com/benabot/clisati/releases/tag/v1.0.0-rc.2).
Les quatre archives, les deux paquets Debian et le manifeste publics
concordent avec le lot Release qualifié. Les résultats d’installation
et limites par canal sont consignés dans la
[qualification publique](../RELEASE.md#qualification-publique-rc2).

Qualifier les binaires, archives, checksums, installateurs et canaux
effectivement publiés sur chaque cible annoncée. Consigner le SHA, les
preuves natives et les résultats d’installation, de mise à jour et de
désinstallation.

- [x] Vérifier les paquets `.deb` publics AMD64 et ARM64 contre les
  octets qualifiés sur Ubuntu et compléter la recette APT sur Debian ARM64.
  La distribution se fait par fichiers directs.
- [x] Préparer localement le Cask RC2 avec les quatre archives et le
  manifeste de la même invocation. Vérifier les quatre téléchargements
  Homebrew et le cycle local sur macOS ARM64 et Debian ARM64.
- [x] Retrait de la règle de déploiement temporaire du tag `v1.0.0-rc.2`
  dans `apple-signing` confirmé par le mainteneur et vérifié via l’API
  GitHub le 16 décembre. Seule la règle permanente `dev` subsiste.
- [x] Consigner le lancement de l’archive Darwin ARM64 téléchargée,
  extraite avec Keka et encore en quarantaine, rapporté par le mainteneur.
  La propreté de l’environnement est à relever si un essai d’archive
  sur système vierge est exigé.
- [x] Publier et protéger le tap candidat après autorisation
  `homebrew-rc`. Vérifier les quatre téléchargements depuis le tap public et
  le cycle natif sur macOS ARM64 et Debian ARM64.
  [Publication et preuves Homebrew](../RELEASE.md#publication-homebrew-rc2).
- [x] Terminer les cycles natifs du tap public RC2 sur macOS Intel et
  Ubuntu AMD64. [Run 49543462147, tentative 1](https://github.com/benabot/homebrew-clisati-rc/actions/runs/49543462147/attempts/1).
- [x] Qualifier le véritable PKG RC2 sur le volume de démarrage macOS
  27.3 ARM64 propre dans UTM. Téléchargement Safari avec quarantaine,
  ouverture dans Installer graphique, installation via Installer CLI,
  reçu, lancement hors réseau, réinstallation, coexistence Homebrew,
  refus ciblés et retraits préservant les données.
  [Résultats du 15 décembre](../RECETTE-PKG.md#resultats-utm-rc2).
- [x] Consigner l’installation graphique RC2 confirmée par le mainteneur
  dans UTM et sa capture du lancement dans Terminal.app.
- [x] Ajouter le titre XML `Clisati` au PKG stable et adapter l’inventaire
  stable à huit fichiers. Valider localement le XML, le garde, le
  manifeste, les contrôles d’attestation et l’inventaire.
- [x] Consigner la provenance, l’installation, le reçu, le lancement
  Intel et le retrait du vrai RC2 sur APFS isolé.
  [Run 49609962281](../RELEASE.md#p5-rc2-intel-49609962281).
- [x] Détachement APFS réussi sur le SHA correctif. Installation
  qualification, CI et Snapshot sont au vert sur ce SHA. L’intégration
  protégée dans `dev` et son Snapshot attesté sont validés.
  [Preuves de clôture](../RELEASE.md#cloture-p5).
- [x] Acceptation explicite par le mainteneur des limites du démarrage
  propre Intel, de la coexistence sur préfixe Intel ou Rosetta, de
  l’exécution traduite et de Ventura.
  [Décision du 16 décembre](../DECISIONS.md#decision-cloture-p5).

La montée de version du Cask sera vérifiée à la première mise à
jour du canal qui dispose d’une version précédente.

Le passage de `dev` vers `main` et la publication de
`v1.0.0` interviennent en [P6.6](#p66-publication-officielle), après
validation de la candidate et autorisation explicite.
[Décision](../DECISIONS.md#cycle-v1).

<a id="p50-politique-git-versionnement"></a>

### P5.0 — Préparation des releases et protections actives

- **Snapshot.** Produire des artefacts de test depuis `dev` ou un commit
  candidat, en les identifiant par leur SHA. Les conserver dans le canal
  de test, sans publication stable.
- **Release candidate.** Identifier et tester le commit candidat.
  Suivre le [cycle de la première candidate](#p51-premiere-candidate)
  et les critères de qualification de la version effectivement publiée.
- **Release stable.** Suivre [P6.6](#p66-publication-officielle) après
  validation du candidat et autorisation explicite. Seul un tag stable
  SemVer validé sur le commit autorisé de `main` peut déclencher cette
  publication. Un push de branche peut lancer des contrôles ou un
  snapshot et ne déclenche aucune release publique.

Les trois rulesets actifs sont consultables dans **Settings → Rules →
Rulesets**. L’exception du rôle `Repository admin` concerne uniquement
la création des tags `v*`. En P5.2, confirmer les droits distincts de
publication sur GitHub et d’écriture dans le tap, puis vérifier le
SemVer et l’autorisation de publication indépendamment du motif `v*`.
[Configuration vérifiée par le mainteneur](../DECISIONS.md#protections-p522).

<a id="p511-shell-independence"></a>

### P5.1.1 — Shell Independence & Runtime Dependencies Audit

Qualification locale acceptée le 11 décembre 2026 sur
`audit/shell-compatibility` depuis `13a1019`. Aucun écart bloquant sur le
binaire macOS ARM64. Le mainteneur a intégré et publié le lot sur `dev`
à `cae098d`.
Le binaire macOS ARM64 a réussi avec des environnements vierges et le
réseau effectivement bloqué. Les contrôles restants portent sur les
artefacts destinés à la distribution en P5.2/P5.3.
[Résultats et suites](../COMPATIBILITY.md#p511-execution) ·
[Décision](../DECISIONS.md#decision-p511-shell-independence).

**Critères d’acceptation**

- [ ] **Dépendances et autonomie.** Pour chaque artefact candidat, inventorier
  les dépendances obligatoires et facultatives. Distinguer les dépendances
  d’exécution, de compilation, de développement et de tests, les
  fonctionnalités facultatives et les outils uniquement enseignés. Examiner
  les usages directs et transitifs de `os/exec`, notamment `exec.Command` et
  `exec.LookPath`, les modules Go directs et transitifs, les liens dynamiques,
  CGO, les exécutables externes, les variables d’environnement et la
  détection ou lecture de configurations shell. Valider le lancement et un
  premier entraînement avec le binaire candidat, réseau indisponible,
  sans Homebrew ni outils CLI tiers installés.
- [ ] **Contextes de lancement.** Exécuter le candidat depuis Bash 3.2 natif
  de macOS, Bash 5.x, Zsh, Fish, POSIX `sh` et Dash, ainsi qu’en lancement
  direct, avec `SHELL` absente ou incohérente. Utiliser des environnements
  vierges sans dotfiles, profils, plugins ni réglages Readline personnels.
  Vérifier que le fonctionnement de base reste disponible sans Oh My Zsh,
  Oh My Bash, Prezto, Zinit, Zim, Antidote, Fisher, Starship, Pure,
  Powerlevel10k, Spaceship et Nerd Fonts.
- [ ] **Terminaux et solutions de repli.** Prioriser Terminal.app et Ghostty.
  Couvrir iTerm2, Kitty, Alacritty, GNOME Terminal, Konsole et Warp selon
  disponibilité, ainsi que tmux et les sessions SSH. Vérifier la présence
  et l’absence de TTY en entrée et en sortie, `TERM`, `COLORTERM`,
  `NO_COLOR`, UTF-8 et ANSI, les thèmes clairs et sombres, les polices
  standards, Alt, Meta et Option, le redimensionnement, le collage,
  les interruptions et la restauration du terminal. Valider l’accès
  au mode textuel lorsque la TUI est indisponible.
- [x] **Compatibilité pédagogique locale.** Les tests et la revue ciblée
  ont vérifié le socle POSIX, les contextes Bash/Readline et Zsh/ZLE,
  les modes Emacs et vi, les raccourcis des émulateurs et les
  particularités macOS/BSD et GNU/Linux. Le corpus courant ne comporte
  aucun contexte Fish explicite. Les tests ont
  confirmé l’absence d’exécution des réponses et distingué la capture
  des comportements enseignés. [Règles éditoriales](../SPEC.md#règles-éditoriales-communes).
- [ ] **Plateformes et preuves.** Qualifier nativement macOS et Linux sur
  ARM64 et AMD64 avec les artefacts candidats. Consigner les essais BSD
  comme expérimentaux et Windows comme hors du périmètre initial.
  Identifier, pour chaque scénario, la plateforme, l’architecture, les
  versions utiles, l’artefact, le résultat et les limites. Distinguer
  tests unitaires, PTY, exécutions natives, recettes physiques et
  compilations croisées. Rendre visibles les combinaisons non essayées.
  Réutiliser les preuves locales de P5.1 et P5.1.1. Mutualiser les recettes
  natives en P5.2 et les parcours d’installation en P5.3.
- [ ] **Livrables et clôture.** Produire un inventaire des dépendances
  obligatoires et facultatives, une matrice de compatibilité réelle et un
  rapport des validations et limites. Publier la synthèse dans
  `docs/COMPATIBILITY.md`, reporter les prérequis établis dans les sections
  **Requirements** et **Prérequis** des README EN/FR, et détailler les
  environnements et le dépannage dans le futur Wiki. Lever les écarts
  bloquants avant diffusion et limiter les engagements publics aux
  résultats établis sur la version distribuée.

Privilégier les vérifications automatisées et les corrections proportionnées.
Toute installation de logiciel ou modification des dotfiles, du shell par
défaut ou des préférences personnelles du mainteneur requiert son
autorisation.

<a id="audit-differentiel-final"></a>

### Audit différentiel final indépendant

Le rapport du 14 décembre 2026 conclut **NO GO** sur `7eda496`. Le
lot de remédiation FD-01 à FD-04 a été intégré dans la RC2 à
`6139de0`. Ses conditions de vérification avant tag sont consignées
dans la remédiation. Les droits relatifs à l’ancienne bannière font
l’objet d’un suivi distinct.
[Rapport](../FINAL_DIFFERENTIAL_AUDIT.md) ·
[Remédiation](../FINAL_AUDIT_REMEDIATION.md) ·
[Suivi WebP](#p51-banniere-webp).

- **FD-05.** La signature des snapshots reste inactive. Une correction
  préalable reste requise si une nouvelle campagne de signature de
  snapshot est décidée.
- **FD-06.** La recette du véritable PKG candidat et l’adaptation
  de l’inventaire stable sont acquises. La vérification des octets
  stables relève de [P6.6](#p66-publication-officielle).
- **FD-07.** La concordance des quatre archives, du manifeste et de
  l’invocation attestée a été vérifiée avant publication du Cask RC2.
  Ce contrôle est requis à chaque nouvelle publication du canal.
  [Preuves Homebrew](../RELEASE.md#publication-homebrew-rc2).

## P6 — README, Wiki et lancement GitHub

Le dépôt GitHub principal accueille le code, le README bilingue et les
contributions. Intégrer l’identité Clisati dans les README, le Wiki,
le site officiel Netlify et les démonstrations CleanShot X. GitHub Releases distribue
les installateurs et binaires validés en P5. Utiliser le sous-domaine
`clisati.beabot.fr`, sans achat de domaine supplémentaire.
[Décision sur le site officiel et le portfolio](../DECISIONS.md#decision-site-officiel-portfolio-clisati).

- [x] <a id="p61-demonstrations"></a> **P6.1 — Démonstrations CleanShot X et GIF.**
  Trois parcours réels sur la RC2, cinq PNG extraits et deux PNG fournis.
  Les originaux sont conservés. Le parcours de progression dispose d’une
  version de 27,93 s. La [fiche médias](../DEMONSTRATIONS.md) consigne les
  sources, les poids et les écarts aux cibles de 900 à 1 100 px, 12 à 15 i/s,
  8 à 20 s et environ 5 Mo pour le GIF principal.
- [x] <a id="p62-readme"></a> **P6.2 — README bilingue.**
  [Anglais](../../README.md) et [français](../../README.fr.md) avec navigation en tête,
  bannières existantes, titre accessible, slogan et positionnement de la
  marque, badge MIT et notices. Les prérequis, installations RC2, canaux
  stables prévus, trois familles, première séance et fonctionnement hors
  ligne sont documentés. La révision finale centre l’en-tête et ses
  accès directs, affiche le GIF principal en ouverture et limite le QCM
  à 640 px, avec un accès à sa taille d’origine. La fiche médias prépare
  P6.3 et P6.5.
- [x] **Intégration de P6.1/P6.2.** Neuf checks réussis sur la branche
  temporaire et [Snapshot #55](https://github.com/benabot/clisati/actions/runs/49875740219)
  réussi sur `dev` sur le même SHA `ec74ba48b5cb5bd99b607452a622bb556a6cfc38`.
  Les six jobs du Snapshot comprennent l’attestation.
- [x] **Contrôle du rendu GitHub de P6.1/P6.2.** Les deux README
  publiés ont été vérifiés dans Chrome en clair et sombre et aux largeurs
  émulées de 390 et 1 280 px. Les contrôles et les limites figurent dans
  [l’état du projet](PROJECT_STATE.md#p61-et-p62--médias-rc2-et-révision-éditoriale-des-readme).
- [x] <a id="p63-wiki"></a> **P6.3 — Préparation locale du Wiki EN/FR.**
  Neuf pages par langue dans un dossier distinct, avec liens entre les
  versions correspondantes. Les canaux publics de la RC2, les canaux
  prévus pour la stable et les limites de qualification sont documentés.
  Les médias sont épinglés au commit public qui les contient.
- [x] **P6.3 — Revue et publication du Wiki.** Les 18 pages EN/FR
  sont publiées sur `master` du dépôt Wiki au SHA
  `c27b761b09d8519cfebc13215b889698b20626d3`. Le mainteneur a examiné
  le rendu et la navigation. Les deux README renvoient vers
  [Home](https://github.com/benabot/clisati/wiki/Home) et
  [Accueil](https://github.com/benabot/clisati/wiki/Accueil).
  À chaque release, relire les deux langues et les README sur la candidate,
  épingler les médias au commit qui les contient et vérifier les liens.
- [x] **Intégration du lot de clôture P6.1 à P6.3.** Neuf checks réussis
  sur `docs/p63-wiki` au SHA `fc8c9ed51141feecab94e6004429abb258babaad`,
  intégré dans `dev`. Le
  [Snapshot #57](https://github.com/benabot/clisati/actions/runs/49919161995)
  a réussi ses six jobs au même SHA et produit
  l’[attestation des quatre archives](https://github.com/benabot/clisati/attestations/82514359).
- [x] <a id="p64-communication"></a> **P6.4 — Intégration du plan de présence GitHub et de communication.**
  [Plan, audit et textes](../COMMUNICATION.md) intégrés dans `dev` au
  SHA `6675d5d6c368d1affaeacac9453797093ccd27de`. Le
  [Snapshot #59](https://github.com/benabot/clisati/actions/runs/49923584460)
  a réussi ses six jobs à ce SHA, dont le
  [job d’attestation](https://github.com/benabot/clisati/actions/runs/49923584460/job/153872723131).
- [ ] **Réglages GitHub après le plan P6.4.** Valider avec le mainteneur
  About, Topics, Social Preview et l’ouverture de Discussions. Website
  relève de la recette publique P6.5.6. Diffusion et suivi du lancement
  relèvent de P6.6.
- [ ] <a id="p65-site-officiel"></a> **P6.5 — Site officiel bilingue Clisati.**
  Suivre le [cahier des charges](../SPEC_WEBSITE.md) et conserver le
  [benchmark](../P65_LANDING_PAGE_BENCHMARK.md) pour les références.
  - [x] **P6.5.1 — Rédaction.** Cahier des charges, budgets proposés et
    critères de recette documentés.
  - [x] **P6.5.1 — Validation.** Cahier approuvé. Le mainteneur a validé
    les routes EN `/` et FR `/fr/` selon la [révision du 18 décembre](../DECISIONS.md#decision-p65-site-depot-independant), le thème système
    avec choix mémorisé, les budgets, la matrice Chromium, Firefox, Safari
    macOS et Safari mobile, et la réutilisation des dix médias existants.
  - [x] **P6.5.2 — Exploration et arbitrage de la direction artistique.**
    [Explorations Penpot livrées](PROJECT_STATE.md#p652-exploration-penpot)
    avec les fondations, les deux wireframes et les huit maquettes EN
    clair/sombre aux largeurs de 1 440 et 390 px. Le MCP distant a été
    vérifié sur le fichier cible en lecture, écriture et relecture.
    Les huit maquettes ont été examinées visuellement ; le mainteneur a
    [approuvé le 17 décembre](../DECISIONS.md#decision-p652-direction-artistique)
    Terminal Premium enrichie de Creative Terminal, avec priorité desktop.
  - [x] **P6.5.2 — Maquettes définitives et validation.** Suivre le
    [cahier de finalisation Penpot](../SPEC_WEBSITE.md#p652-maquettes-definitives).
    [Référence révisée, huit combinaisons et modèle de confidentialité](PROJECT_STATE.md#p652-reference-desktop)
    dans Penpot. Maquettes approuvées et intégrées dans `dev` à `f310206`. Les critères de recette de P6.5.1 restent applicables à la
    vitrine construite.
  - [ ] **P6.5.3 — Architecture Nuxt et design system.** Créer le dépôt
    indépendant `benabot/clisati-website`, sa CI web et le socle Nuxt.
    Vérifier les routes prérendues, les tokens et les replis à la racine.
    Confirmer `noScripts` par les tests techniques.
  - [ ] **P6.5.4 — Vitrine bilingue.** Vérifier la parité éditoriale,
    les médias à la demande et les liens d’installation de la version publique.
    Préparer GoatCounter et la confidentialité bilingue ; garder la mesure
    désactivée sans validation réglementaire et du budget réseau.
  - [ ] **P6.5.5 — Audits et remédiations.** Mesurer les budgets, effectuer
    la recette d’accessibilité et rejouer les parcours après correction.
  - [ ] **P6.5.6 — Netlify et recette finale.** Déployer le build statique
    après autorisation. Après validation de la migration mail, associer
    `clisati.beabot.fr` au projet Netlify indépendant sans modifier les NS,
    le portfolio ou les enregistrements mail. Vérifier DNS, HTTPS, parcours
    publics et référencement puis renseigner Website.
    Avant publication, valider la [politique de confidentialité bilingue](../SPEC_WEBSITE.md#confidentialite-du-site),
    l’identité et les coordonnées de l’éditeur, le canal de contact,
    les traitements observés de l’hébergeur et les modalités d’exercice
    des droits applicables.

### Préparation de la publication stable — séquence P6.6

La publication stable est préparée par lots distincts.
Le déroulement technique de release ci-dessous s'applique
à P6.6d, après clôture des préalables.

- [ ] **P6.6a — Médias GitHub Signature.**
  Sept WebP et trois GIF produits et validés localement dans
  `docs/assets/demo/signature/`.
  Intégrité des dix copies et équivalence V2/V3 du GIF principal
  vérifiées. Restent la CI et l'intégration protégée dans `dev`.
  Les médias historiques restent disponibles.

- [ ] **P6.6b — README et Wiki bilingues.**
  Intégrer les médias Signature, revoir les contenus EN/FR,
  vérifier les liens de documentation et les installations.
  Préserver la distinction entre la candidate RC2 et la stable
  non encore publiée. Actualiser le dépôt Git indépendant
  du Wiki après publication du SHA contenant les médias.

- [ ] **P6.6c — Qualification finale Go et distribution.**
  Effectuer la qualification finale du logiciel, de la CI,
  des archives et du PKG. Contrôler les canaux GitHub Releases,
  Homebrew RC (`benabot/homebrew-clisati-rc`) et Homebrew stable
  (`benabot/homebrew-tap`), sans publier la stable.

- [ ] **P6.6d — Release stable v1.0.0.**
  Appliquer le déroulement de publication ci-dessous,
  avec autorisation explicite du mainteneur et validation
  du SHA, des artefacts, de l'installateur et du tap stable.

- [ ] **P6.6e — Synchronisation de la vitrine Nuxt.**
  Mettre à jour la version présentée, les liens de release,
  les commandes d'installation et les contenus dépendants
  de la stable. Requalifier le build avant P6.5.6.

- [ ] **P6.5.6 — Publication Netlify.**
  Après P6.6e, vérifier DNS, HTTPS, confidentialité,
  référencement, médias et parcours publics.
  Le déploiement requiert l'autorisation du mainteneur.

<a id="p66-publication-officielle"></a>

### P6.6 — Publication de v1.0.0

1. Vérifier les résultats de la [candidate obligatoire](#p51-premiere-candidate)
   et la qualification de ses artefacts, installateurs et canaux.
   Obtenir l’autorisation explicite du mainteneur pour `v1.0.0`
   et le commit destiné à la distribution.
2. Le mainteneur intègre `dev` dans `main` et publie `main`.
3. Vérifier que le SHA exact de publication correspond à l’autorisation,
   au candidat validé et au commit publié sur `main`. Si le SHA a changé,
   revalider ce commit et obtenir l’autorisation correspondante.
4. Le mainteneur crée et publie le tag stable SemVer sur ce commit.
5. Le tag déclenche GitHub Actions et GoReleaser. Attendre la réussite des
   contrôles de release. Pendant que `publish` attend, vérifier les octets
   du véritable PKG stable et le lot de huit fichiers de la même
   invocation attestée. Exercer cette copie exacte dans la VM de recette
   avant d’approuver `github-release`.
   [Vérification du PKG stable](../RELEASE.md#verification-pkg-stable).
6. Publier sur GitHub Releases les huit fichiers validés et les notes de
   version. Comparer les digests publics à ceux du lot approuvé.
7. Actualiser le [tap Homebrew stable](../RELEASE.md#p53b5-tap) après
   vérification des quatre archives finales et autorisation `homebrew-stable`.
8. Vérifier l’intégrité et l’installation depuis les canaux publiés.
9. Consigner le tag, le SHA, la date, les canaux et les résultats.

**Reprise.** Conserver le tag publié. En cas d’échec transitoire, reprendre
la chaîne sur le même tag et SHA après vérification de l’état de GitHub
Releases et du tap. Terminer l’étape manquante si les artefacts attendus
sont identiques. Si le code ou le contenu déjà publié doit changer,
consigner l’incident et publier, après validation, une nouvelle version
corrective ou une candidate suivante (par exemple `-rc.2`). Signaler
dans les notes une version déjà distribuée qui doit être remplacée.

La recette P6 suit le parcours d'un nouveau lecteur dans chaque langue.
Il doit pouvoir comprendre rapidement le produit, l'installer puis
l'essayer. Les README restent concis, les captures montrent le programme
réel, les commandes et liens sont vérifiés, et Pages et le Wiki correspondent
à la release.

### Compléments de distribution et de documentation différés

RPM, soumission à `homebrew/core`, autres canaux
et automatisation des captures.
Les réexaminer selon les besoins observés. Les paquets `.deb` finaux
relèvent de la [qualification de la candidate](#p51-premiere-candidate).

<a id="p7-fiche-projet-clisati"></a>

## P7 — Article technique et retour d’expérience sur beabot.fr

- [ ] Après publication de `v1.0.0`, publier un article de blog technique
  approfondi et personnel. Y traiter les compétences mobilisées, les choix
  d’architecture, les difficultés et leurs solutions, la distribution
  multiplateforme, l’écoconception, l’accessibilité, le développement
  assisté par l’IA et le bilan critique. Le site officiel reste la référence
  produit et installation. Éviter la duplication avec le site, les README
  et le Wiki, puis établir les liens croisés lorsque l’article est publié.
  [Décision de périmètre](../DECISIONS.md#decision-p7-article-technique).

## Compléments différés après clôture de P1

Ces éléments du backlog restent ouverts ; ils ne font pas partie de la livraison
P1.4 validée et ne sont pas implémentés par sa finalisation.

P2.2 valide l'affichage des choix QCM en CLI texte. P2.4 implémente la projection
des acquis du corpus actif. `streak` reste hors des indicateurs actifs.

- [ ] Compléter les vérifications des terminaux indisponibles et des cas d'erreur
  de capture/restauration ; ne jamais créditer une touche non réellement capturée.
- [ ] Guider vers la CLI textuelle si la TUI est indisponible ; compléter les diagnostics
  de capacités terminal sans changer les données utilisateur.

## Plus tard — Sous réserve d'un besoin observé

- Import personnalisé et reprise persistante au curseur : toujours différés.
- Préférences au-delà des modules CLI, du niveau par défaut et du choix de langue
  prévu en P3 : différées.

L'enrichissement avancé, le mélange des séances et les préférences pédagogiques
minimales sont désormais dans P2. Moteur adaptatif et répétition espacée restent
hors de cette phase.

Aucune roadmap de moteurs Bash/Fish, d'IA, MCP, compte, synchronisation,
scan runtime ou capture globale macOS n'est entretenue pour le nouveau MVP.

<a id="branches-atomiques-proposees"></a>

## Branches atomiques proposées

P0.1 à P0.3 et P1.1, corrections de `fix/progress-storage-hardening` comprises,
sont terminées et intégrées dans `dev`. P1.2 est terminée et validée sur
`fix/training-recording`, avec `e7b4170` et `a60c819` ; intégration et publication
sur `dev` réalisées à `be2bf2b`. P1.3 est terminée et validée sur
`fix/exercise-correction`, intégrée dans `dev` à `db40d00`. P1.4 est terminée et
validée dans Terminal.app et intégrée à `ef9b0a5` ; P1 est clôturée. P2.0 cadre
la feuille de route pédagogique. P2.1 à P2.4 sont intégrées et publiées.
Chaque nouvelle branche part de `dev` à jour et porte un objectif cohérent.
Le mainteneur intègre les lots dans `dev` selon la
[politique Git](../../AGENTS.md#politique-de-changement-et-git). Chaque lot de code
doit compiler et conserver les commandes d’entraînement disponibles.
Les lignes P0/P1 ci-dessous sont historiques, sans travail à recommencer.

| Priorité / branche | Périmètre et acceptation | Validation, risque et dépendance |
| --- | --- | --- |
| P0 — `refactor/embedded-only` (intégrée) | Corpus intégré seul pour l'entraînement et sa liste ; YAML non chargés et données héritées préservées. | Tests et essais isolés CLI/TUI réussis ; risque de changement du corpus visible caractérisé ; surface TOML retirée par P0.2. |
| P0 — `refactor/remove-dotfiles-surface` (intégrée) | Retirer commandes, option et écrans dotfiles en conservant l'entraînement et les contrôles terminal. | Aide CLI et navigation ; rupture intentionnelle des anciennes commandes ; après corpus intégré seul. |
| P0 — `refactor/remove-dotfiles-internals` (intégrée) | Six packages internes ; `chapter` sans catalogue ni génération, anciens chemins supprimés, TOML retiré ; corpus et données utilisateur préservés. | Tests sans cache, vet, aide, imports et dépendances vérifiés ; essais CLI/TUI isolés et restauration terminal réussis ; intégrée dans `dev` à `8ec5c00`. |
| P1 — `fix/progress-storage` (intégrée localement) | Sauvegarde atomique et historique v1 ; aucun changement du comptage ou des appels CLI/TUI. | `25c344b` ; trois problèmes de revue corrigés par P1.1b, P1.1 terminée. |
| P1.1b — `fix/progress-storage-hardening` (intégrée localement) | Refus des `null` invalides et des cibles interdites en écriture ; injection privée de `Sync`/`Close` par appel. | Revue acceptée ; tests applicatifs, permissions non root, erreurs et ordre de `Sync`/`Close`, nettoyage et cinq mutations vérifiés ; P1.1 terminée, aucun travail P1.2. |
| P1.2 — `fix/training-recording` (terminée et validée) | Enregistrement commun par réponse via les API P1.1 ; CLI texte/clavier et TUI texte persistés ; pas de tentative vide ni de double compte sur feedback. | Revue acceptée ; identifiants exacts, vrais messages de sortie et échec suivi d'interruption vérifiés ; tests complets, vet et race réussis ; aucun travail P1.3/P1.4. |
| P1.3 — `fix/exercise-correction` (terminée et validée) | Correction partagée des cinq types, variantes YAML conservées ; aucun changement d'affichage QCM (P1.4). | Tests de casse, espaces, syntaxe, choix, raccourcis et résultats CLI/TUI ; sept mutations détectées ; refus intentionnel de faux positifs ; base `be2bf2b`, stockage P1.1/P1.2 inchangé. |
| P1.4 — `fix/terminal-training` (terminée et validée) | QCM TUI sélectionnables ; accès direct au seul chapitre clavier via la capture existante. Aucun changement de layout, YAML, correction ou stockage. | Tests complets, vet, formatage et diff réussis ; essais sous pseudo-terminal et huit tests manuels dans Terminal.app réussis. Aucun défaut bloquant ou important ; clôture de P1 validée. |
| P2.0 — `docs/p2-roadmap` (terminée et validée) | Spécification, décisions et backlog P2, documentation seulement. | Liens, cohérence, périmètre et diff ; après P1 à `ef9b0a5`. |
| P2.1 — `feat/pedagogical-metadata` (terminée et validée) | Métadonnées additives, défauts historiques et validation approuvés. | Base `91f13c6` ; tests réussis, corpus inchangé ; finalisation par commit, fast-forward et publication autorisée. |
| P2.2 — `content/v2-first-corpus` (terminée et validée) | Premier corpus révisé et annoté avec 39 exercices et choix QCM visibles en CLI. | Base `ab2096c`. Huit essais manuels réussis dans Terminal.app le 9 novembre 2026. |
| P2.3 — `feat/cli-preferences` (intégrée et publiée) | Modules manuels et préférences séparées. | Six essais Terminal.app réussis le 9 novembre 2026. Publiée sur `dev` à `1e0c396`. |
| P2.4 — `refactor/session-order` (terminée) | Préparation commune, niveau, mélange, guidage et projection des acquis. | Huit essais Terminal.app validés. Intégrée et publiée sur `origin/dev` à `f096eec`. |
| P2.5, lot 1 — `content/v2-expansion-unix-01` (intégré et publié) | Trois chapitres Unix/Shell et révision éditoriale du corpus existant. | T01 à T08 validés dans Ghostty. Publié sur `dev` à `b809151`. [Détails](../CORPUS_P25_LOT1.md). |
| P2.5, lot 2 — `content/v2-expansion-cli-02` (intégré et publié) | Outils CLI modernes, 18 exercices dans six chapitres. | Recette fonctionnelle et UX réussie sous Ghostty le 10 novembre 2026. Publié sur `dev` à `4320650`. [Détails](../CORPUS_P25_LOT2.md). |
| P2.5, vague 1 — `content/p25-wave1-paths-files` (publiée sur `dev`) | 46 exercices sur les repères, les fichiers et les droits ; 30 dans chacun des chapitres `00` et `12`. | Publiée à `f97718a` ; [contrôles et limites](../CORPUS_P25_WAVE1.md). |
| P2.5, vague 2 — `content/p25-wave2-flows-processes` (publiée sur `dev`) | 48 exercices sur les flux, processus et environnement. | Publiée à `fd37fe4`. [Rapport](../CORPUS_P25_WAVE2.md). |
| P2.5, vague 3 — `content/p25-wave3-line-editing` (intégrée sur `dev`) | 31 exercices d’édition de ligne dans Bash et Zsh. Apprentissage guidé et révision mélangée. | Intégrée à `a6af7b4`. [Contrôles et limites](../CORPUS_P25_WAVE3.md). |
| P2.5, chapitre 14 — `content/p25-unix-text` (intégré à `dev`) | 48 exercices sur la recherche et le traitement de texte Unix. | Intégré à `0178ab9`. [Contrôles et limites](../CORPUS_P25_UNIX_TEXT.md). |
| P2.5, sécurité des fichiers et processus — `content/p25-unix-safety-processes` (intégré à `dev`) | 7 exercices en `12` et 6 en `13`. | Intégré à `c9ad59c`. [Contrôles et limites](../CORPUS_P25_UNIX_SAFETY_PROCESSES.md). |
| P2.5, navigation et flux — `content/p25-unix-basics-flows` (intégré à `dev`) | 3 exercices en `00` et 6 en `11`. | Intégré à `d8b383a`. [Contrôles et limites](../CORPUS_P25_UNIX_BASICS_FLOWS.md). |
| P2.5, finalisation — `content/p25-unix-git-modern-expansion` (publiée sur `dev`) | 184 ajouts, dont 14 utiles Unix. | Publiée à `ef5d6ba`. [Contrôles par jalon](../CURRICULUM.md#enrichissement-par-lots). |
| P2.6 — `fix/p26-physical-acceptance` (publiée sur `dev`) | Recette validée sur macOS avec Ghostty. | Clôture à `91efab0`. [Rapport](../P26_FINAL_ACCEPTANCE.md) |
| P3.0 — `docs/launch-roadmap-p3-p6` | Politique linguistique et cadrage du lancement. | Base `91efab0`. [Dépendances et lots](#lancement-public-p3-p6). |
| P5.1.1 — `audit/shell-compatibility` (intégrée et publiée) | Autonomie du binaire macOS ARM64, hors ligne et dans les environnements de lancement vérifiés. | Publiée sur `dev` à `cae098d`. Qualification des artefacts en P5.2/P5.3 avant la diffusion de la candidate. [Critères](#p511-shell-independence). |

Les futurs changements de code seront vérifiés avec les tests pertinents, `go test ./...`,
`go vet ./...`, le contrôle de formatage et l'aide CLI concernée. Les tests
utilisateur emploieront des fixtures synthétiques isolées, jamais les vraies
configurations. La livraison documentaire précédente n'a pas modifié Go.
P0.1 valide le chargement intégré, P0.2 la surface utilisateur et P0.3 le retrait
des internes hérités. P1.1, corrections P1.1b comprises, termine la fiabilisation
du stockage dans son périmètre, sans modifier les entraînements.
P1 est terminée et validée. Le mainteneur a validé P2.6 sur macOS.
Les compléments différés restent explicitement ouverts.

## Archive V1 — Réalisations et abandons

La V1 a livré le module Go, Cobra, les dix chapitres intégrés, la TUI,
les moteurs textuel/clavier, le scan ZSH/Markdown, le catalogue, la génération,
le TOML et le stockage JSON. Leur état actuel est décrit dans
[l'état du projet](PROJECT_STATE.md) ; les décisions historiques restent dans
[DECISIONS.md](../DECISIONS.md).

Sont sortis du backlog actif : amélioration du scan, déduplication du catalogue,
génération depuis les dotfiles, préférences de configuration dotfiles et support
de nouveaux parseurs. Les corrections de sécurité propres au scanner proposées
par l'audit précédent sont remplacées par son retrait ; la sécurité des données
et du terminal reste obligatoire. La préparation historique du README bilingue
est réalisée. La prochaine refonte publique relève de P6. Les doublons de relecture
pédagogique, retour après capture et migration Bubble Tea ont été retirés.
Makefile/Taskfile, refonte visuelle et unification des moteurs ne constituent
pas des objectifs actifs.
