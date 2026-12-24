---
name: cli-drill-spec
description: Apply Clisati product constraints and distinguish the current implementation from its V2 terminal-training target when working in this repository.
---
# Clisati — Gardien du périmètre

## Cadrer la demande

Appliquer les [consignes du dépôt](../../../AGENTS.md) et leur lecture conditionnelle.
Conserver le nom et le chemin historiques de cette skill, sans duplication ni réinstallation.

1. Identifier la sous-phase, le livrable et la frontière concernée dans le backlog.
2. Confronter la cible V2 au code de la branche et aux preuves de l’état courant.
   Distinguer ce qui est conçu, intégré, qualifié et effectivement publié.
   Ne pas replanifier les retraits achevés ni déclarer toute la V2 terminée.
3. Si deux sources divergent, retrouver la décision datée et signaler l’écart.
   Le logiciel, la vitrine Nuxt et le Wiki ont des dépôts distincts.

## Suivre le parcours concerné

Partir de `cmd/clisati/` et de la commande `clisati`. Suivre Cobra dans
`internal/app` ou Bubble Tea dans `internal/tui`, puis le moteur concerné.
Garder les moteurs texte et capture dédiés. Éviter les frameworks et moteurs
universels sans besoin démontré.

- Corpus → vérifier le YAML embarqué dans `data/`, les identifiants, les variantes
  acceptées et la parité EN/FR. Cibler Unix, shells, raccourcis du terminal et
  outils CLI. La présence d’une application graphique sur macOS ne justifie
  aucune leçon. QCM et connaissances générales restent complémentaires.
- Séance → distinguer sélection manuelle des modules tiers, niveau par exercice,
  ordre pédagogique du chapitre et mode choisi. Comparer CLI et TUI sur les
  mêmes données et vérifier la correction puis la comptabilisation par réponse.
- Contexte → distinguer portable, BSD/macOS, GNU/Linux, outil tiers, shell,
  mode d’édition et émulateur. Vérifier que la consigne indique où elle vaut.
- Terminal → distinguer les sondes de capacités de l’introspection interdite.
  Contrôler dimensions, ANSI, TTY et touches réellement transmises. Si une
  capacité manque, l’expliquer et vérifier le chemin textuel sans capture.
- Stockage → suivre la résolution XDG et les chemins hérités avec des fixtures
  de `testdata/`. Comparer les fichiers avant et après succès, refus ou interruption.

## Qualifier une distribution

Pour CI et distribution, appliquer [RELEASE](../../../docs/RELEASE.md) et
la [matrice native](../../../docs/COMPATIBILITY.md#p522-native).

- Séparer minimum Go déclaré, correctifs testés et version de production.
- Préserver les sorties de `dist/`. Extraire et tester le binaire réellement
  produit. Relier SHA, invocation, plateforme, empreinte et résultat.
- Distinguer inspection croisée, exécution native, PTY et terminal physique.
  Vérifier l’autonomie avec témoins de confinement réseau et environnement vierge.
- Séparer Snapshot, candidate signée et stable. Une attestation de provenance
  ne prouve ni installation ni comportement du binaire distribué.
- Pour chaque affirmation publique, identifier le canal et la preuve qui
  la justifie. Reporter explicitement les combinaisons non essayées.
