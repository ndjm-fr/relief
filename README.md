# Relief

Relief transforme vos photos en une page animée que vous pouvez ouvrir hors ligne. Choisissez des colonnes qui défilent ou une image qui se disperse en points sous l’effet du vent.

## Commencer sans installation

1. Décompressez le dossier et ouvrez **relief.html** dans votre navigateur.
2. Choisissez un effet, sélectionnez vos photos et ajoutez un titre si vous le souhaitez.
3. Cliquez sur **Créer ma page HTML**. Ouvrez le fichier téléchargé dans votre navigateur.

Vous pouvez déplacer le fichier obtenu. Il contient tout ce qui sert à l’animation. Pour essayer les effets avant de choisir vos photos, ouvrez [les colonnes](exemples/colonnes.html) ou [les particules](exemples/particules.html).

## Installer la commande /relief

Dans Claude Code sur votre ordinateur, placez le dossier complet `relief` dans le dossier `.claude/skills` de votre projet. Vous devez obtenir `.claude/skills/relief/SKILL.md`. Ouvrez le projet et tapez `/relief`. Pour l’utiliser dans tous vos projets locaux, placez-le dans `~/.claude/skills/`.

Si le dossier extrait porte un autre nom, renommez-le `relief`. Dans les autres assistants, le nom de la commande dépend de leur prise en charge des skills. Le fichier **relief.html** fonctionne seul.

## Trois exemples de demandes

- `/relief Fais défiler les photos du dossier Été sous le titre « Vacances ».`
- `/relief Utilise deux colonnes droites en mode édition, sur fond bleu nuit. Je choisirai les photos dans la page.`
- `/relief Transforme mes deux PNG transparents en particules sur fond noir, avec un vent léger.`

## Réglages

**Colonnes** commence en relief, avec trois colonnes inclinées à 6°. La boucle dure 32 secondes. Deux colonnes donnent une boucle de 64 secondes. Vous pouvez choisir des colonnes droites à 0°, des ombres plus discrètes en mode Édition, un titre, un surtitre, un logo, la couleur du fond et celle du texte.

Chaque photo garde ses proportions. Le haut et le bas du cadre laissent entrer et sortir les images au fil du défilement. La largeur des colonnes s’adapte pour égaliser leur longueur. Avec des formats très différents, une marge peut apparaître autour d’une photo. Si vous fournissez moins de photos que de colonnes, certaines se répètent.

| Action | Geste ou touche |
| --- | --- |
| Lire ou mettre en pause | Touchez l’animation, ou appuyez sur Espace ou Entrée |
| Avancer ou reculer | Glissez horizontalement ou utilisez les flèches gauche et droite |
| Se déplacer par pas de 1/60 de seconde | Maj et une flèche |
| Revenir au début | Début |
| Choisir la disposition | 2 ou 3, puis 0 ou 6 pour l’angle. I passe de 0° à 6° et inversement |
| Changer les ombres | R pour Relief, E pour Édition |
| Masquer ou afficher les commandes | H |

**Particules** accepte une ou deux images. Un PNG détouré donne généralement un contour plus net. Deux images transparentes se superposent selon leur cadrage. Si une image est opaque, les deux se placent côte à côte. Touchez **Image 1** ou **Image 2** pour choisir celle que le vent emporte. Ces boutons disparaissent avec une seule image.

Déplacez le rond vide pour fixer le départ du vent et le rond plein pour indiquer sa direction. Réglez **Vent** pour choisir la quantité de points emportés. **Négatif** passe du noir sur blanc au blanc sur noir. **PNG** enregistre l’instant affiché en grande définition, sur fond transparent. Passez le doigt ou le curseur dans les points pour les pousser. Le titre s’affiche dans l’onglet.

Si votre appareil réduit les animations, le défilement et le vent démarrent en pause. Utilisez Espace pour les lancer. Sur écran tactile, touchez les colonnes ou le bouton Lecture des particules.

## Confidentialité

La création dans **relief.html** se fait entièrement dans votre navigateur. Vous pouvez couper Internet avant de commencer. Dans un assistant en ligne, demandez le sélecteur local et choisissez vos photos dans le navigateur. Évitez de les joindre à la conversation. Un fichier déjà joint a déjà été transmis au service.

**La page finale contient une copie des images.** Partagez-la uniquement avec les personnes qui peuvent les recevoir.

## Limites

- Utilisez des images fixes JPEG, PNG, WebP ou AVIF lisibles par votre navigateur. Convertissez les autres formats en PNG ou JPEG. La plus grande dimension est limitée à 2 400 pixels. Les petites images ne sont pas agrandies à l’import.
- Les particules demandent un navigateur avec WebGL. Les photos opaques très détaillées et les grandes séries peuvent ralentir un téléphone. Le mode paysage donne plus de place à l’animation.
- La page est une animation HTML. Les deux effets se créent séparément. Seules les colonnes ont un cycle de durée fixe.
- Le traitement direct de fichiers locaux par la commande utilise Python 3 et Pillow. Sans ces outils, ouvrez simplement **relief.html**.

## Contenu et licences

Les modèles se trouvent dans `assets`. Le script `scripts/relief.py` intègre les photos. Le script `scripts/exemples.py` recrée les compositions géométriques des exemples avec Pillow.

La licence MIT du projet est dans `LICENSE`. Les formes des exemples sont fournies sous la même licence. La licence MIT de Three.js r160 est incluse dans la page Particules. Celle de la police Barlow Condensed, SIL Open Font License 1.1, est incluse dans la page Colonnes.
