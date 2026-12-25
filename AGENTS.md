# Clisati — consignes du dépôt Go

## Lecture obligatoire

Avant modification, lire ces consignes, [l’état](PROJECT_STATE.md) et la
[skill du projet](.codex/skills/cli-drill-spec/SKILL.md). Lire ensuite dans le
[backlog](TODO.md) uniquement le lot concerné, ses dépendances et
les suivis applicables.
Vérifier les instructions plus proches et les overrides. Identifier, lire et
appliquer les skills pertinentes, dont Superpowers si la complexité le justifie.
Examiner les sources courantes avant de décrire un comportement implémenté.

Selon la mission, lire uniquement les passages pertinents des références suivantes.

- Usage public, installation ou rédaction → [README](README.md) et [FR](README.fr.md).
- Produit ou pédagogie → [SPEC](docs/SPEC.md) et [curriculum](docs/CURRICULUM.md).
- Code, stockage ou migration → [architecture](docs/ARCHITECTURE.md) et rapports concernés.
- Arbitrage ou historique → [index des décisions](docs/DECISIONS.md), puis le thème utile.
- CI ou distribution → [release](docs/RELEASE.md) et [compatibilité](docs/COMPATIBILITY.md).
- Identité, médias, lancement → [marque](docs/BRAND.md), [démos](docs/DEMONSTRATIONS.md),
  [communication](docs/COMMUNICATION.md) ou [site](docs/SPEC_WEBSITE.md).

Les archives servent à retrouver une preuve précise. Ne pas les charger par défaut.

## Invariants

- Entraînement textuel immédiat sans configuration, corpus intégré vérifié,
  commandes simulées et capture réelle des touches compatibles. Préserver la CLI
  textuelle, l’identité et les composants existants.
- Aucun scan ou configuration de dotfiles, détection d’outils installés, parsing
  utilisateur, génération, catalogue, import automatique ou moteur multi-shell.
  Aucune suppression Go sans mission explicite. Respecter la sous-phase autorisée.
- Garder les préférences pédagogiques séparées de la progression JSON v1.
  Ne créer aucun répertoire spéculatif. Nuxt et sa CI restent dans le dépôt web.

<a id="regles-de-securite"></a>

## Règles de sécurité

- Ne lire aucun secret ni afficher de variable sensible. Ne jamais scanner ou lire
  `~/.config/secrets`, `~/.ssh`, `~/.gnupg`, `~/.config/gh/hosts.yml` ou
  `~/.config/zed/settings.json`. Ne modifier ni dépôt dotfiles ni `.zshrc`.
- Ne lancer ni Docker, ni Colima, ni Ollama, ni n8n. Ne jamais exécuter les alias,
  fonctions shell utilisateur ou commandes d’exercice. Le simulateur compare du texte.
- Préserver toutes les données héritées JSON, YAML et TOML, sans purge, conversion,
  déplacement ou réécriture automatiques. Enrichir la progression sans supprimer
  l’historique. Jamais de `reset --yes` implicite. Tests sur fixtures synthétiques
  isolées, sans lecture ni modification des données réelles.
- Fonctionnement local hors ligne, sans télémétrie, compte, synchronisation, IA,
  MCP ni dépendance spéculative. La mesure web ne change rien à ces garanties.
- Vérifier le terminal avant TUI ou mode brut. Prévoir le mode sans couleur et
  restaurer l’état après capture, interruption ou erreur traitée.

## Politique de changement et Git

Avant changement important, annoncer intention, fichiers, risques et validations.
Préserver modifications, fichiers non suivis et worktrees. Aucun stash automatique,
rebase, reset destructif, force push ou réécriture destructive. Inspection Git permise.
Laisser le travail local non indexé et non commité. Seul le mainteneur indexe,
commite, fusionne, pousse, crée les tags et supprime des branches. Pas de PR sans accord.

<a id="integration-protegee"></a>

### Intégration protégée

1. Travailler sur la branche préparée par le mainteneur depuis `dev` propre et à jour.
   Un objectif par branche (`feat/`, `fix/`, `refactor/`, `docs/`, `test/`, `audit/`).
   Réserver `release/` à une stabilisation identifiée. Valider localement.
2. Le mainteneur commite et pousse la branche temporaire. Sur `dev` et `main`,
   [neuf checks](docs/DECISIONS.md#protections-p522) obligatoires. Vérifier les neuf
   sur le SHA exact de la branche temporaire distante. Recommencer si le SHA change.
3. Le mainteneur intègre ce SHA dans `dev` par fast-forward sans PR obligatoire
   et pousse `dev`. Les quatre jobs CI ne sont pas relancés. Vérifier Snapshot
   et l’attestation de ses quatre archives au même SHA (`Attest qualified dev snapshot`).
4. Après intégration complète et sans worktree associé, le mainteneur supprime
   la branche temporaire distante et locale sauf raison explicite de la garder.
   Préserver `main`, `dev` et toute branche avec des commits non intégrés.

Seule une release validée permet de promouvoir `dev` dans `main`, réservée aux
stables. Respecter les protections des branches et tags, l’historique linéaire et
[l’exception pour correctifs urgents](docs/DECISIONS.md#decision-p50-versionnement).
Toute publication exige l’autorisation explicite du mainteneur. Un push de branche
ne publie aucune release. Tag stable SemVer sur le commit exact autorisé de `main`.
Ne jamais déplacer ou supprimer un tag publié. Respecter la candidate obligatoire,
la [recette du PKG exact](docs/RELEASE.md#verification-pkg-stable) et les accords par canal.

## Politique de validation

- Documentation seule → contenu, cohérence, liens, ancres, diff, périmètre et
  `git diff --check`. Aucun changement Go, chapitres, dépendances ou README hors
  mission, aucun formatage des sources ni `go mod tidy`.
- Go → correctif maintenu, tests ciblés, `go test ./...`, `go vet ./...`, formatage
  et aide CLI concernée. Privilégier intégration automatisée et PTY reproductible.
- Distinguer simulation, PTY et essai physique. Réserver ce dernier aux incertitudes
  significatives après succès automatisé. Rejouer seulement si régression ou changement
  pertinent. Grouper en une campagne de 3 à 5 scénarios, idéalement sous 10 minutes,
  avec justification, actions et attendu. Attribuer et dater les résultats physiques.

## Livraison

Après implémentation ou correction, actualiser état et backlog en remplaçant le
périmé. Mettre à jour les références affectées, consigner preuves, limites et suite.
Ajouter les arbitrages datés au thème et à l’index en préservant les précédents.
En lecture seule, signaler les mises à jour requises sans écrire.
Garder scratch, runs, transcripts et context de `docs/llm/` locaux et hors mémoire
durable. Ne publier aucun historique d’agent sans autorisation explicite.

## Réponse finale

Limiter la réponse finale à 200 mots par défaut. Présenter uniquement le
verdict, les résultats essentiels, les réserves, les fichiers modifiés et
la prochaine action. Consigner les preuves détaillées dans les documents
spécialisés. Ne fournir de rapport exhaustif dans la conversation que sur
demande explicite du mainteneur.
