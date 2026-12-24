# Sécurité, stockage et transition Clisati

[Index des décisions](../DECISIONS.md) · [Ordre validé le 24 décembre](../DECISIONS.md#ordre-publication)

## 2026-12-10 — Reconnaître la progression avant sa suppression

Réserver `reset --yes` aux fichiers réguliers à lien unique dont le contenu
identifie une progression CLI-Drill v1. Appliquer le même contrôle au chemin XDG
et au chemin choisi par `--progress`. Garder la lecture v1 compatible avec les
formats partiels, même lorsqu’un objet lisible manque d’indices pour autoriser
sa suppression. Préserver les préférences et les cibles refusées. Traiter
l’absence sans création.

Sous Unix, conserver le descripteur du parent, ouvrir la cible sans suivre
son lien terminal et comparer à nouveau l’identité et les métadonnées avant
la suppression. Le modèle local à un seul écrivain reste applicable. La
conformité au format sert à reconnaître le contenu du fichier. Elle ne
prouve pas sa propriété. [Rapport du correctif](../PROGRESS_RESET_SAFETY.md).

## 2026-12-10 — Acceptation du correctif reset après audit

Le mainteneur accepte les conclusions de l’audit indépendant et le correctif
reset pour intégration, avec les réserves RST-01 sur la reconnaissance du
format et RST-02 sur les substitutions concurrentes. L’acceptation suppose
un répertoire local de confiance et un seul écrivain. Dans un répertoire
hostile ou partagé, une substitution reste possible entre la dernière
vérification et la suppression. L’intégration Git reste à effectuer.

Le logiciel reste en préparation avant diffusion publique. La sécurisation
des écritures et du stockage (S2) suit l’intégration de S1 et précède le
renommage Clisati. [Bilan de l’audit](../SECURITY_AUDIT.md).


## 2026-12-10 — Autoriser explicitement les mutations de stockage

S1 a été intégré par fast-forward et publié à `317d1db`. S2 garde le
schéma et la lecture compatible de la progression v1. Une écriture ou
une suppression exige la forme que produisaient les sérialiseurs v1.
Les champs étrangers ou ambigus entraînent un refus qui préserve les
octets existants. Les préférences contextualisent les champs facultatifs
du schéma v1 et exigent un indice propre à ce schéma avant écriture.

Les deux stockages réutilisent des primitives concrètes de contrôle
d’identité et de publication, avec des plafonds propres aux données.
Le modèle local à un écrivain reste suffisant pour les parcours prévus.
La publication atomique s’accompagne d’un refus en cas de conflit détecté.
La fenêtre résiduelle sur un nom existant reste décrite, ainsi que les
limites des ACL, des systèmes de fichiers et de durabilité.

S2 conserve Go 1.23.0 comme minimum de compilation. Pour la future
distribution, une décision distincte devra adopter un minimum Go maintenu
et épingler une chaîne de compilation corrigée. Les primitives résiduelles
qui dépassent les garanties d’`os.Root` sont précisées dans le
[rapport S2](../STORAGE_WRITE_SAFETY.md).

## 2026-12-10 — Clisati, licence MIT et chaîne de distribution

Le mainteneur choisit définitivement la licence MIT (`SPDX: MIT`).
P5.1 mettra en place le fichier `LICENSE` à la racine, vérifiera les
licences et obligations des dépendances et identifiera les notices à
inclure dans les artefacts. Les deux README publics afficheront le badge MIT.

La première diffusion vise macOS ARM64 et AMD64, ainsi que Linux ARM64 et
AMD64. Les BSD restent expérimentaux jusqu’à qualification native.
Windows est hors périmètre initial. P5 vérifiera les cibles annoncées,
les ACL triviales FreeBSD et l’alternative à l’appel Darwin déprécié.

S2 conserve Go 1.23.0. Pour la future diffusion, Go 1.26 est la version
minimale retenue sous réserve de son maintien en sécurité à cette date.
La CI/CD épinglera la version corrective stable et maintenue utilisée pour
produire les artefacts, et testera le minimum et la version stable retenue.
La modernisation de la chaîne sera l’occasion de réévaluer `os.Root`.

Le mainteneur dispose de certificats Apple Developer. P5 vérifiera les
identités Developer ID Application et Developer ID Installer, signera les
binaires macOS ARM64 et AMD64 avec Hardened Runtime lorsque applicable et
produira un installateur universel `.pkg` signé. La recette inclura la
notarisation avec `notarytool`, l’intégration du ticket avec `stapler` et
la vérification des signatures et de Gatekeeper. Les tests d’installation,
de mise à jour et de désinstallation vérifieront la préservation des
données utilisateur. L’intégration GitHub Actions et GoReleaser devra
protéger les certificats privés, clés privées et identifiants de notarisation.
Ces éléments secrets restent hors de Git. La signature et la distribution
relèvent de P5.
[Feuille de route GitHub](../CLI-DRILL_ROADMAP_LANCEMENT_GITHUB.md#distribution-retenue-pour-clisati)
· [Notarisation Apple](https://developer.apple.com/documentation/security/notarizing-macos-software-before-distribution).

## 2026-12-10 — Acceptation définitive de S2

Le mainteneur accepte le lot `fix/storage-write-safety` depuis `317d1db`
et l’architecture `internal/storage`, après l’audit indépendant, les
corrections complémentaires et la relecture finale ciblée. La dernière
relecture n’a identifié aucun nouveau défaut bloquant. Le mainteneur a
intégré et publié S2 sur `dev` à `c4f0135`, puis supprimé sa branche de travail.

- APP-01, APP-03 pour le stockage et RST-01 sont corrigés.
- APP-04 et RST-02 sont réduits. Le mainteneur accepte les risques
  résiduels dans un répertoire local de confiance à un seul écrivain.
- S2-ACL-01 est corrigé. La validation native NetBSD est différée à P5.
- S2-TUI-01 et S2-TUI-02 sont corrigés. S2-PORT-01 est reporté à P5.

Le mainteneur accepte explicitement l’absence du RED expérimental de bout
en bout pour APP-01. Le dossier repose sur la cause racine établie par le
code, le RED de reconnaissance, les GREEN indépendants en CLI et TUI
EN/FR, la préservation des octets, des inodes et des fichiers voisins,
et la compatibilité historique vérifiée. Le RED de bout en bout reste
non exécuté.

Les orientations de distribution du 10 décembre sont confirmées. La
licence MIT et la cible Go 1.26 sous réserve de maintenance restent à
mettre en œuvre. La première diffusion vise macOS et Linux ARM64/AMD64,
avec des BSD expérimentaux. P5 prévoit le tap Homebrew, les paquets
Debian en complément, des binaires macOS signés et un installateur
universel signé et notarisé. GitHub Actions et GoReleaser serviront à la
distribution. Les certificats privés, clés privées et secrets de
notarisation restent hors de Git.
[Rapport S2](../STORAGE_WRITE_SAFETY.md#suivi-et-livraison) ·
[Feuille de route](../CLI-DRILL_ROADMAP_LANCEMENT_GITHUB.md#distribution-retenue-pour-clisati).

## 2026-12-10 — Collage natif du terminal dans S3

Le terminal fournit le texte d’un collage par trame. La TUI réserve cette
entrée à la réponse textuelle et au filtre de chapitres actif, vérifie
l’insertion avant Bubbles et réserve la validation à une touche distincte.
Les liaisons Bubbles qui demandent le texte au presse-papiers sont
désactivées. `atotto/clipboard` demeure indirecte au travers de Bubbles.

La capture dédiée consomme une trame signalée jusqu’à son marqueur de fin,
même après une pause, ou arrête la séance en cas de perte du flux. Elle
accepte la touche réelle Ctrl+V. Le contrôle des allocations et de la
durée de réception en amont de Bubble Tea, ainsi que l’ouverture TUI
fragmentée, restent dans le périmètre S4.

Le mainteneur accepte S3 pour intégration dans `dev` et clôt APP-02.
Il valide les preuves RED → GREEN et le collage natif sous PTY, et accepte
la dépendance transitive `atotto/clipboard`. La recette physique Ghostty
est facultative et n’a pas été réalisée. S4 est la prochaine mission
après intégration de S3.

Message de commit retenu
`fix(clipboard): use native terminal paste and disable external clipboard access`.

[Rapport S3](../CLIPBOARD_SAFETY.md).

## 2026-12-10 — Réception bornée et diagnostics S4

S3 est intégré dans `dev` à `e03e9e2`. Pour S4, la TUI Unix assemble le
collage en amont de Bubble Tea v1.3.4. Le lecteur garde les entrées
ordinaires réactives et laisse le modèle appliquer les contraintes de
champ. Un refus ne réinjecte aucun octet du collage dans la navigation.
Le délai total de réception est de trois secondes. Si une fermeture
tarde, la TUI maintient le brouillon et ignore la suite jusqu’à la fin
du cadre. La capture termine son parcours lorsque le cadre expire.

La CLI conserve la lecture par ligne avec des limites de taille.
Les diagnostics échappent les contrôles des valeurs dynamiques avant
application des styles, avec conservation du texte Unicode imprimable
et des catégories de refus S1/S2. Voir les [preuves et limites S4](../INPUT_DIAGNOSTICS_SAFETY.md).
<a id="acceptation-s4"></a>

### Acceptation de S4

Le mainteneur accepte S4 pour intégration dans `dev`. APP-03 est corrigé
dans le périmètre retenu et APP-05 sur les parcours examinés. Le
mainteneur accepte les validations automatisées, dont l’exécution native
est limitée à macOS ARM64. Il accepte explicitement les limites
résiduelles du collage terminal consignées dans le [rapport S4](../INPUT_DIAGNOSTICS_SAFETY.md#limites-et-alternatives).

S4 a été intégré et publié sur `dev` à `dc8a9c7`. Les lots S1 à S4 sont
clos. Les réserves de portabilité, les
validations natives complémentaires et la sécurité de distribution restent
planifiées en P5. Un seul audit différentiel final reste prévu avant
publication.

Message de commit retenu
`fix(security): bound terminal inputs and sanitize diagnostics`.

## 2026-12-10 — P4.3.1, stockage XDG et compatibilité Clisati

Le mainteneur a accepté P4.3.1 et a intégré et publié la correction
d’APP-06 sur `dev` à `d2e9ca74d5bfe2f951a0038a77bd9e9140d48918`.

Progression et préférences restent sous la même base de données. CLI-Drill
utilise un `XDG_DATA_HOME` absolu ou `$HOME/.local/share` si `HOME`
est absolu. Sans base valide, les opérations nécessitant un chemin par
défaut le signalent. Les chemins explicites continuent de fonctionner.
Les répertoires manquants sont demandés en `0700` et les nouveaux fichiers
en `0600`. Les règles S1 et S2 continuent de gouverner les opérations
et les métadonnées existantes.

P4.3.2 propose de sélectionner un seul répertoire pour les deux fichiers
par défaut. Le répertoire Clisati est prioritaire en cas de coexistence.
Si seul `cli-drill/` existe, son utilisation se poursuit sur place.
Les deux formats restent en JSON v1 et le choix explicite de la
progression garde la priorité. La recherche du nom à cette date
laisse ouvertes la vérification juridique et la recherche de similarités
avant diffusion.
[Contrat P4.3.1 et matrice P4.3.2](../CLISATI_TRANSITION.md).

<a id="presence-publique-clisati"></a>

## 2026-12-10 — Présence publique de Clisati

La première release publique s’appuie sur les canaux GitHub du projet
en P6. Le dépôt principal accueille le code source, le README bilingue
et les contributions. GitHub Pages est le site officiel principal,
complet, bilingue, accessible et écoconçu. Il présente l’identité
visuelle, le logiciel et ses fonctionnalités en détail, les démonstrations,
les chapitres et la philosophie pédagogiques, l’installation multiplateforme
et la feuille de route. Il renvoie vers le Wiki, les Releases et les
contributions. Le Wiki reste la référence documentaire approfondie EN/FR.
GitHub Releases distribue les installateurs et
binaires préparés en P5. Les Issues servent au suivi des anomalies,
et les Discussions aux échanges communautaires. Le lancement
utilise les adresses fournies par GitHub, sans achat ni réservation
de nom de domaine.

P7 est une option à examiner après la première release. Si le mainteneur
retient cette phase, la vitrine minimaliste complémentaire sera développée dans
`benabot/clisati-website` avec Nuxt 4 et TypeScript, en génération statique
(SSG), avec internationalisation EN/FR et CSS natif. Netlify hébergera le
site et automatisera son déploiement. La vitrine soignera l’identité
visuelle Clisati et valorisera le projet dans le portfolio professionnel
du mainteneur. Elle proposera une présentation synthétique, une
démonstration principale, quelques fonctionnalités essentielles et des
liens vers GitHub Pages, le dépôt et les téléchargements. Sa conception
privilégiera l’écoconception,
l’accessibilité et la performance, avec un site statique sans backend,
base de données ni traceur tiers.

Si P7 est réalisé, GitHub Pages conserve son rôle de site officiel principal
et son périmètre complet. La première release publique relève de P6.
L’absence d’achat de nom de domaine s’applique aux deux phases.
[Feuille de route](../CLI-DRILL_ROADMAP_LANCEMENT_GITHUB.md#presence-publique-p6-p7).
Le [séquencement du 14 décembre](distribution.md#roadmap-clisati-v1) actualise le périmètre
de P7. La [décision du 16 décembre](site.md#decision-site-officiel-portfolio-clisati)
remplace le projet de vitrine indépendante.

## 2026-12-10 — P4.3.2, renommage technique en Clisati

Le nom public est Clisati, avec la commande `clisati`, le point d’entrée
`cmd/clisati/` et le module `github.com/benabot/clisati`. La TUI utilise
un titre textuel provisoire et conserve sa palette. L’identité visuelle
définitive relève de P4.3.3.

La matrice issue de P4.3.1 est appliquée. Le choix du répertoire de données
précède le chargement de la langue et reste fixe pour l’invocation. Clisati
utilise `cli-drill/` sur place s’il est seul. En coexistence de deux dossiers
distincts, `clisati/` est prioritaire même vide. Lorsque les deux chemins
désignent le même dossier physique, la résolution par défaut est refusée
pour éviter qu’un reset modifie aussi les données vues sous le chemin historique.
Les formats JSON v1, les clés pédagogiques et les chemins explicites sont conservés.
[Matrice et validation](../CLISATI_TRANSITION.md#compatibilite-p432).

<a id="acceptation-p432"></a>

## 2026-12-11 — Acceptation de P4.3.2

Le mainteneur accepte le renommage technique de CLI-Drill vers Clisati
pour intégration dans `dev`. La régularisation de P4.3.1 est terminée.
Il accepte la compatibilité XDG, dont le refus par défaut des chemins qui
désignent le même dossier physique, la conservation des identifiants,
du corpus et des formats JSON v1, les références historiques résiduelles
et l’identité visuelle provisoire.

Les validations automatisées sont acceptées. Go 1.23.0 a été vérifié
avant et après le renommage. La validation native est limitée à macOS ARM64.
Les complétions Fish et PowerShell ont été vérifiées par génération des scripts.
La disponibilité juridique de Clisati reste à confirmer avant le lancement public.
[Résultats et limites](../CLISATI_TRANSITION.md#validation-p432).

La prochaine mission est P4.3.3. Le mainteneur et ChatGPT concevront et
compareront ensemble plusieurs propositions de logo ASCII, de logo graphique
et de bannière. Toute intégration graphique définitive requiert leur validation
préalable.

Le message de commit retenu est `refactor: rename CLI-Drill to Clisati`.

<a id="decision-p511-shell-independence"></a>

## 2026-12-11 — P5.1.1 — Shell Independence & Runtime Dependencies Audit

La validation de P5.1.1 est une condition bloquante avant la première release
publique. Après acquisition du binaire, Clisati doit fonctionner hors ligne
et lancer ses exercices sans installation d’outil tiers, indépendamment du
shell utilisé, des dotfiles et des personnalisations du mainteneur. Les
capacités du terminal déterminent la disponibilité de la TUI et de la
capture. Le parcours textuel reste accessible lorsque la TUI est indisponible.

L’inventaire distinguera les dépendances d’exécution, de compilation, de
développement et de tests, les fonctionnalités facultatives et les outils
uniquement enseignés. La validation réutilisera les preuves natives de P5.1
et la CI de P5.2, en consignant les environnements effectivement vérifiés
et leurs limites.

**Shell-agnostic. Zero third-party runtime dependencies. Fully offline.**
Ce positionnement reste une cible dont l’usage public dépend de la validation
des artefacts distribués. Les prérequis établis alimenteront les deux README
publics et le futur Wiki. [Critères et livrables](../../TODO.md#p511-shell-independence).

### 2026-12-11 — Acceptation locale de P5.1.1

L’autonomie a été démontrée sur le binaire macOS ARM64 local avec
Go 1.27.5, CGO désactivé et réseau bloqué au niveau du processus. Les
preuves incluent le lancement direct et depuis Bash, Zsh, POSIX `sh`
et Dash, la TUI et la capture sous PTY, et un parcours dans tmux. Les deux
bibliothèques système des Mach-O restent requises. L’initialisation
transitive du presse-papiers Linux peut chercher des utilitaires sans
les lancer, et les chemins applicatifs retirés en S3 restent désactivés.
Le mainteneur accepte ces preuves, dont la non-exécution des outils
enseignés, et confirme l’absence d’écart bloquant sur le binaire local.
Le mainteneur a intégré et publié le lot sur `dev` à `cae098d` le
11 décembre 2026. Les contrôles natifs des quatre artefacts,
la recherche d’utilitaires à l’initialisation sous Linux, Fish, SSH,
les terminaux supplémentaires disponibles, le hors-ligne et les
parcours d’installation sont mutualisés en P5.2/P5.3. S2-PORT-01 reste
ouverte. L’autonomie des artefacts distribués doit être qualifiée
définitivement avant la diffusion de `v1.0.0-rc.1`.
[Résultats et qualifications restantes](../COMPATIBILITY.md#p511-execution).

<a id="decision-p433-identite-visuelle"></a>

## 2026-12-11 — Intégration de P4.3.2 et identité visuelle P4.3.3

Le renommage technique P4.3.2 est intégré à `a445967`, présent dans
l’historique de `dev` et de la référence locale `origin/dev`.

Le mainteneur et ChatGPT ont arrêté la direction visuelle. Le mainteneur a
validé physiquement le prototype Slant Spectrum dans Ghostty. Clisati rend ce
dessin sur son écran d’accueil, avec un changement de couleur toutes les six
colonnes. Le slogan principal reste **Make your terminal second nature.** en anglais dans les deux
interfaces. **Learn the terminal by doing.** reste le slogan secondaire.
L’accueil passe à une signature compacte, puis au menu seul selon l’espace
disponible.

Le symbole à trois couches, son lettrage et les compositions fournis
fondent la charte. Le README adopte les bannières claire et sombre. Les
ressources destinées aux futurs supports sont prêtes dans `docs/assets/brand/`.
[Charte, choix des ressources et recette physique](../BRAND.md).

L’[acceptation locale de P4.3.3](#acceptation-p433) est consignée ci-dessous.
P4.3.4 suivra l’intégration Git. [P5.1.1](../../TODO.md#p511-shell-independence) reste planifiée
et conditionne la première release publique.

### 2026-12-11 — Contraste de l’accueil sur fond blanc

La recette du mainteneur confirme la fidélité du dessin, de la signature,
du fond et de `NO_COLOR` sur thèmes clair et sombre. L’essai sur fond blanc
dans Terminal macOS relève un contraste insuffisant pour la bannière True
Color et certains intitulés de l’accueil.

La TUI conserve les sept RGB sombres approuvés et choisit, quand Lip Gloss
détecte un fond clair, les sept teintes plus foncées proposées par le
mainteneur. Le menu clair renforce aussi le contraste du titre, des textes
et du marqueur de sélection. Le terminal conserve la maîtrise de son fond.
La recette utilise deux répertoires isolés `bin/` et `data/` pour le binaire
et `XDG_DATA_HOME`. [Mesures et recette actualisée](../BRAND.md).

<a id="acceptation-p433"></a>

### 2026-12-11 — Acceptation locale définitive de P4.3.3

Le mainteneur accepte P4.3.3 après sa recette physique dans Terminal macOS
sur fond blanc, Ghostty sur fonds colorés et iTerm sur fond noir. Ses
captures avant et après correction confirment la fidélité du Slant Spectrum
et de sa signature, la palette sombre d’origine, le meilleur contraste sur
blanc, la lisibilité du menu et de la sélection, le respect du fond et de la
transparence, le redimensionnement dynamique, la pagination et `NO_COLOR`
sur fonds clair et sombre.

Le pied de page reste légèrement pâle sur blanc. Le mainteneur juge cette
réserve non bloquante. Les limites de détection du fond au lancement,
notamment sur un terminal transparent ou qui signale mal son fond, restent
documentées dans la [charte](../BRAND.md).

Lors de cette acceptation, l’intégration et la vérification des deux
bannières sur GitHub étaient encore à faire.

<a id="publication-p433"></a>

### 2026-12-11 — Publication de P4.3.3 et suivi des bannières

Le mainteneur a intégré et publié P4.3.3 sur `dev` à `2cfec30`, puis
supprimé `feat/p433-clisati-branding`. Il a validé le rendu de la
bannière claire du README sur GitHub. P4.3.4 a vérifié le balisage
et la présence des deux SVG. La validation visuelle humaine de la
bannière sombre reste ouverte.
[Charte](../BRAND.md#bannières-du-readme-sur-github) · [Suivi](../../TODO.md#p43--renommage-et-identité-clisati).
