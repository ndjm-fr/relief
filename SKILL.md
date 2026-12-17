---
name: relief
description: Créer avec /relief une page HTML autonome de photos animées, en colonnes inclinées ou en particules sensibles au vent et au curseur. Utiliser ce skill pour préparer un défilement en boucle ou un nuage de points hors ligne, sans envoyer les images à un serveur.
---

# Relief

Répondre en français simple. Livrer une seule page HTML par effet. Conserver les modèles fournis et leurs mouvements.

## Comprendre la demande

Reprendre les réponses déjà présentes. Poser en une seule fois les questions utiles parmi les trois suivantes, au maximum trois sur toute la demande.

1. « Quelles photos veux-tu utiliser ? Tu peux indiquer un dossier sur cet ordinateur ou les choisir dans la page. »
2. « Quel titre veux-tu, s’il y en a un ? »
3. « Tu préfères les colonnes ou les particules ? »

Accepter une réponse partielle. Choisir les colonnes par défaut et laisser le titre vide si nécessaire. Si les fichiers sont déjà indiqués et l’effet est clair, produire la page directement. Si le choix se fait dans le navigateur, laisser le formulaire poser les questions manquantes. Ne demander aucun réglage technique.

## Préserver la confidentialité

- Ne jamais demander de joindre les photos à une conversation en ligne. Ne pas ouvrir les images dans le modèle, en imprimer le contenu, les transmettre à un service ni renvoyer un HTML contenant des photos via un hébergement distant.
- Si la commande s’exécute bien sur l’ordinateur de la personne, traiter uniquement les chemins locaux qu’elle indique. Lui donner le chemin cliquable du résultat local. Éviter les dossiers synchronisés et le dossier public du skill.
- Si les photos ne sont pas accessibles localement, si l’exécution se fait à distance, si l’environnement est incertain ou si Pillow manque, fournir le sélecteur local prêt à ouvrir. Ne jamais prétendre que la sélection est déjà faite. Si la personne a joint des images en ligne, lui rappeler que cet envoi a déjà eu lieu et la laisser choisir les originaux sur son appareil.
- Ne jamais importer les photos depuis une URL. Ne rien publier.

## Créer la page

Résoudre `scripts/relief.py` depuis ce dossier. Utiliser Python 3 et, pour intégrer directement les photos, Pillow. Passer les arguments séparément, sans évaluer le texte reçu. Choisir un nouveau nom de sortie finissant par `.html`. Remplacer les chemins d’exemple par des chemins absolus. Pour un dossier, retenir uniquement ses images fixes compatibles, triées par nom, sans parcourir les sous-dossiers.

```sh
python3 scripts/relief.py --sortie "/chemin/ma-page.html" --titre "Été" -- "/photos/01.jpg" "/photos/02.png"
python3 scripts/relief.py --effet particules --sortie "/chemin/vent.html" -- "/photos/forme.png"
python3 scripts/relief.py --atelier --effet colonnes --titre "Été" --sortie "/chemin/selection.html"
```

Pour le sélecteur, passer les réglages déjà choisis à `--atelier`, sans photos ni logo. Si Python manque, utiliser directement `relief.html`. Indiquer d’ouvrir le fichier, de choisir les photos et de cliquer sur « Créer ma page HTML ».

- **Colonnes**. Utiliser `assets/colonnes.html` via le script. Conserver `--mode relief --colonnes 3 --angle 6` par défaut. Accepter aussi `--mode edition`, `--colonnes 2`, `--angle 0`, `--titre`, `--surtitre`, `--logo` et les couleurs `--fond` et `--texte` au format `#rrggbb`. Laisser le modèle répartir les images. Respecter la boucle de 32 secondes à trois colonnes et de 64 secondes à deux.
- **Particules**. Utiliser `assets/particules.html` via `--effet particules`. Prendre une ou deux images. Préférer des PNG transparents de même cadrage. Si la sélection dépasse deux images et que le choix reste à faire, fournir le sélecteur réglé sur particules. Ne jamais en écarter silencieusement. Accepter `--vent` de 0 à 1, par défaut 0.4, et `--negatif`. Le titre reste dans l’onglet.
- Si les deux effets sont demandés, livrer deux fichiers séparés. Ne pas inventer de transition ou d’animation supplémentaire.

## Vérifier et livrer

Vérifier la réussite de la commande et la présence du fichier. Contrôler localement le nombre d’images dans le bloc JSON `donnees` sans en afficher le contenu. Pour le sélecteur, vérifier la présence des deux modèles dans `modeles`. Traiter une erreur de lecture sans supprimer d’image en silence. Renvoyer le fichier ou son chemin local avec une phrase pour l’ouvrir. Rappeler que toute personne recevant la page finale reçoit aussi les images intégrées.
