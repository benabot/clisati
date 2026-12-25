# Clisati demonstrations / Démonstrations Clisati

[English README](../README.md) · [README français](../README.fr.md)

The historical recordings and screenshots below show the English interface of the public
[v1.0.0-rc.2](https://github.com/benabot/clisati/releases/tag/v1.0.0-rc.2)
release candidate with demonstration data. The GIFs open on demand.

Les enregistrements et captures historiques ci-dessous montrent l’interface anglaise de la candidate
publique avec des données de démonstration. Les GIF s’ouvrent à la demande.

## Recordings / Enregistrements

| Demo / Démonstration | GIF | Duration / Durée | Size / Poids |
| --- | --- | ---: | ---: |
| First terminal session / Première séance | [clisati-demo.gif](assets/demo/clisati-demo.gif) | 19.18 s | 961 702 o |
| Live keyboard capture / Capture réelle d’un raccourci | [clisati-keyboard-shortcuts.gif](assets/demo/clisati-keyboard-shortcuts.gif) | 20.37 s | 1 394 500 o |
| Answer, explanation and progress / Réponse, explication et progression | [clisati-learning-progress-short.gif](assets/demo/clisati-learning-progress-short.gif) | 27.93 s | 3 027 085 o |

## Screenshots / Captures

| Screen / Écran | PNG | Size / Poids | Source |
| --- | --- | ---: | --- |
| Home / Accueil | [clisati-home.png](assets/demo/clisati-home.png) | 107 302 o | Première séance, image 11 à 1,47 s |
| Chapter list / Liste des chapitres | [clisati-chapters.png](assets/demo/clisati-chapters.png) | 159 489 o | Raccourcis, image 32 à 3,43 s |
| Corrected exercise / Exercice corrigé | [clisati-corrected-exercise.png](assets/demo/clisati-corrected-exercise.png) | 57 961 o | Première séance, image 53 à 9,52 s |
| Live shortcut / Raccourci capturé | [clisati-shortcut.png](assets/demo/clisati-shortcut.png) | 38 000 o | Raccourcis, image 87 à 15,68 s |
| Progress / Progression | [clisati-progress.png](assets/demo/clisati-progress.png) | 64 676 o | Progression originale, image 278 à 49,77 s |
| Multiple choice / QCM | [clisati-quiz.png](assets/demo/clisati-quiz.png) | 145 836 o | PNG fourni par le mainteneur |
| Preferences / Préférences | [clisati-preferences.png](assets/demo/clisati-preferences.png) | 170 535 o | PNG fourni par le mainteneur |

Les cinq extractions conservent le cadre complet à 1200 × 799 px et les pixels
RVB de l’image source. Les indices d’image commencent à zéro. Les deux PNG
fournis mesurent 2464 × 1716 px et sont repris à l’identique. Le dossier des
médias totalise 6 127 086 octets.

## Provenance et écarts P6.1

Le mainteneur a fourni et validé visuellement les trois GIF originaux tournés
sur la véritable RC2 au SHA `6139de00920f6e5a03ba39ddb8b5d50b281993c3`.
Les originaux restent dans son dossier de ressources, sous `p6-media/gif/`
et `p6-media/images/`. Les captures montrent le terminal et les contenus de
Clisati. Les [notices tierces](../THIRD_PARTY_NOTICES.md) documentent notamment
l’origine du lettrage ASCII, ainsi que celle des tracés des bannières
[claire et sombre](BRAND.md#bannières-du-readme-sur-github). Les exports
comprennent uniquement les images de l’interface. Les polices et les fichiers
de données de démonstration restent hors du lot.

Les écarts ci-dessous s’appuient sur les originaux validés pour préserver
la lisibilité. Le rendu GitHub publié a été contrôlé dans Chrome aux
largeurs émulées de 390 et 1 280 px. Le texte du terminal est petit
dans les médias intégrés à largeur mobile.

| Critère initial | Mesure et choix |
| --- | --- |
| Largeur de 900 à 1 100 px | Les trois GIF font 1200 × 799 px. La largeur dépasse la cible de 100 px et conserve le texte du terminal à sa taille d’origine. |
| Durée de 8 à 20 s | La démo principale est dans la cible à 19,18 s. Le GIF raccourci clavier dépasse de 0,37 s et conserve sa fin. Le parcours de progression passe de 54,53 s à 27,93 s, soit un gain de 26,60 s. Les 7,93 s au-delà de la cible laissent le temps de lire la correction et les deux écrans de progression. |
| 12 à 15 images/s | Les GIF sources ont un délai le plus fréquent de 70 ms (environ 14,3 i/s) et des pauses de durée variable. Images encodées sur durée totale, ils donnent respectivement 5,27, 5,11 et 5,32 i/s. La version courte utilise des délais variables, jusqu’à 20 ms sur les transitions, et donne 10,38 images encodées/s en moyenne. |
| GIF principal sous environ 5 Mo | 961 702 octets (0,92 Mio). À P6.1, les deux README affichaient directement le GIF principal, puis le QCM en PNG centré et limité à 640 px. Ces médias historiques restent disponibles. |

La version courte de progression modifie uniquement les délais GIF.
Les **290 images** décodées ont été comparées pixel par pixel à l’original.
Le montage conserve la sélection du chapitre, l’énoncé, la saisie
`grep timeout api.log`, la correction, la progression du chapitre et
l’historique global. La correction est visible environ 4,5 s et l’écran
final environ 5 s. Le poids est identique à l’original.

## Réutilisation pour le Wiki et GitHub Pages

- Pour P6.3, référencer les médias depuis un **SHA qui contient le lot P6**.
  Le tag RC2 identifie le logiciel filmé. Le SHA du lot P6 identifie les
  fichiers de la galerie. Préférer les PNG pour illustrer les étapes et
  ouvrir les GIF à la demande. Les intitulés bilingues du tableau servent
  de point de départ aux textes alternatifs.
  Le Wiki publié pointe vers les dix fichiers du
  [SHA public ec74ba48](https://github.com/benabot/clisati/tree/ec74ba48b5cb5bd99b607452a622bb556a6cfc38/docs/assets/demo).
- Pour P6.5, reprendre les bannières existantes, charger le média à la
  demande et présenter l’étape essentielle en texte. Utiliser l’exercice
  corrigé, le raccourci et la progression comme affiches fixes pour les
  trois GIF. Vérifier la lisibilité à petite largeur avant de publier.
- Après mise en ligne du lot, ouvrir les deux README sur GitHub en clair
  et sombre sur ordinateur, puis sur mobile. Vérifier la bannière, le
  changement de langue, l’affichage direct du GIF, les liens d’installation
  et la lisibilité des médias, y compris à leur taille native. Reporter le résultat
  dans [l’état du projet](../PROJECT_STATE.md) lors de [P6.6b](../TODO.md#p66b).


## P6.6a — Déclinaison Clisati Signature pour GitHub

Le 24 décembre 2026, dix médias ont été préparés pour les README et
le Wiki à partir des ressources déjà validées du site Nuxt.

Cette déclinaison n'est pas une nouvelle campagne de captures.
Les contenus proviennent de la véritable interface Clisati RC2.
Le cadre graphique reprend le composant `TerminalFrame.vue` du site
officiel, avec sa fenêtre sombre, sa barre « Clisati » et ses accents
cyan, menthe et fuchsia.

### Ressources Signature

Les nouveaux fichiers sont conservés dans
[`assets/demo/signature/`](assets/demo/signature/).

| Capture | Format | Dimensions |
| --- | --- | --- |
| Accueil | `clisati-home.webp` | 1148 × 802 |
| Chapitres | `clisati-chapters.webp` | 1148 × 802 |
| Exercice corrigé | `clisati-corrected-exercise.webp` | 1148 × 802 |
| Préférences | `clisati-preferences.webp` | 1148 × 802 |
| Progression | `clisati-progress.webp` | 1148 × 802 |
| QCM | `clisati-quiz.webp` | 1148 × 802 |
| Raccourci | `clisati-shortcut.webp` | 1148 × 802 |

Les sept captures sont produites en WebP sans perte, à partir des
fichiers définitifs de `clisati-website/public/images/screenshots/`.
Les captures intégrées au cadre ne sont pas redimensionnées.

| Animation | Format | Dimensions | Durée |
| --- | --- | --- | --- |
| Première séance | `clisati-demo.gif` | 1148 × 802 | 25 s |
| Raccourcis clavier | `clisati-keyboard-shortcuts.gif` | 1148 × 802 | 13,27 s |
| Progression | `clisati-learning-progress-short.gif` | 1148 × 802 | 16,67 s |

Les GIF proviennent des animations optimisées du site Nuxt.
Ils sont recomposés avec le cadre Signature par FFmpeg, puis
optimisés avec Gifsicle 1.100 (`-O3`).

Les durées sont conservées. Gifsicle peut regrouper des images
successives identiques sans modifier la durée totale.

### Studio et reproductibilité

Les ressources et scripts de production sont conservés localement dans :

`~/CodeNotes/projets/cli-drill-pro/p6-media/sources/studio/github/`

Scripts :

- `render-signature.cjs` : captures avec Playwright.
- `render-signature-gif.sh` : composition FFmpeg et optimisation Gifsicle.

Sources :

- Site Nuxt : `~/Sites/clisati-website/public/images/`.
- Prototypes graphiques : `sources/studio/prototypes/`.
- Originaux préservés : `sources/studio/originals/` et
  `sources/studio/videos/`.

Aucune dépendance de production n'est ajoutée au logiciel Go.

### Contrôles effectués

- Sept captures produites en 1148 × 802 pixels.
- WebP sans perte avec canal alpha.
- Planche de comparaison examinée sur fonds clair et sombre.
- Trois GIF produits en 1148 × 802 pixels.
- Durées mesurées à 25 s, 13,27 s et 16,67 s.
- Poids total des dix fichiers : environ 4,5 Mio sur disque.
- Intégrité des dix copies vérifiée avec `cmp`.
- GIF principal : identité des `framemd5` V2/V3 à 15 i/s.
- Les fichiers historiques restent inchangés.

### Limites et prochaines vérifications

La validation de la durée ne constitue pas une preuve d'identité
pixel par pixel entre les animations sources et les exports.
L'équivalence V2/V3 à 15 i/s est confirmée pour le GIF principal.
Les deux autres GIF ont été produits avec la même chaîne,
sans comparaison `framemd5` individuelle.

Le rendu des nouveaux médias dans les README et le Wiki GitHub
reste à vérifier en P6.6b après [intégration de P6.6a](../PROJECT_STATE.md#p66a--médias-github-signature).

Le lot P6.6a n'autorise ni modification du logiciel Go, ni
publication stable, ni mise à jour du Wiki.

Les README utilisent désormais localement les trois GIF et le QCM Signature ;
les autres captures Signature restent disponibles dans le dossier dédié. Le Wiki
reste à actualiser. Les anciennes URL épinglées au SHA `ec74ba48` sont préservées.
