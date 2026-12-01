# Proposition de démo — navigation de PC 3 à PC 8

**Statut :** proposition à valider avec l'encadrant et à tester sur le Pepper du labo. Ce document décrit un essai technique, pas une capacité déjà démontrée.

## Scénario

Dans une salle de TP vide et préparée, Pepper démarre près du poste **PC 3** et navigue vers une zone dégagée près de **PC 8**. Les écrans affichent les numéros des postes pour que le public et l'opérateur voient clairement le départ et la destination. Le robot reste supervisé ; aucun utilisateur ne dépend de lui pour se déplacer.

Les numéros affichés sur les écrans sont des repères pour les personnes. Ils ne localisent pas automatiquement Pepper : pour cette version, l'équipe associe manuellement PC 3 et PC 8 à des positions sur la carte.

## Faisabilité — évaluation

- **Démonstration visuelle : bonne idée.** Une seule salle et un seul trajet donnent un objectif compréhensible.
- **Navigation sur carte : possible en principe sur Pepper/NAOqi 2.5.** La documentation décrit `ALNavigation` pour explorer, sauvegarder et charger une carte, localiser le robot et rejoindre une coordonnée.
- **Risque d'intégration : moyen à élevé.** Les APIs d'exploration/localisation sont explicitement qualifiées d'expérimentales dans la documentation NAOqi 2.5. Il faut vérifier la version du robot, la disponibilité du service et le comportement dans cette salle précise.
- **Recommandation :** tenter le trajet cartographié, mais ne le promettre pour janvier qu'après un premier test réussi avec le robot réel. Limiter le PoC à un départ connu (PC 3), une destination connue (PC 8) et une salle préparée.

Références : [présentation ALNavigation](https://doc.aldebaran.com/2-5/naoqi/motion/alnavigation.html), [API de navigation](https://doc.aldebaran.com/2-5/naoqi/motion/alnavigation-api.html), [API d'exploration et de localisation](https://doc.aldebaran.com/2-5/naoqi/motion/exploration-api.html). Les APIs d'exploration/localisation y sont indiquées comme *work in progress*. Le [support de formation Choregraphe](../docs/pepper/support_formation.pdf) décrit également des boîtes de déplacement, mais celles-ci ne suffisent pas à prouver que la navigation sur carte fonctionne sur le robot du CERI.

## Cycle carte → localisation → destination

### A. Construire la carte une fois, avant la démonstration

1. Obtenir l'accord de l'encadrant et réserver la salle avec l'accès au Pepper.
2. Préparer la salle dans une configuration stable : chaises rangées, sacs et câbles hors du trajet, personne dans la zone de déplacement.
3. Vérifier la version de NAOqi et que le service `ALNavigation` est disponible sur le robot.
4. Depuis PC 3, exécuter un essai d'exploration de la salle (`explore`) sous supervision, en gardant la zone dégagée.
5. Sauvegarder l'exploration (`saveExploration`), charger le fichier sauvegardé, démarrer la localisation, puis récupérer/visualiser la carte métrique (`getMetricalMap`).
6. Vérifier que les deux rangées et l'allée utile sont visibles et distinctes sur la carte. Si elles sont ambiguës ou si le trajet est bloqué, ne pas passer à la navigation devant un public.
7. Repérer sur la carte une **position d'arrêt dégagée près de PC 8** — pas une position coincée sous un bureau — et établir ses coordonnées métriques `x, y`. Conserver une petite table `PC 3 → pose de départ`, `PC 8 → cible x,y`.

### B. À chaque essai, charger la carte puis localiser Pepper

1. Placer Pepper à la pose de départ PC 3, dans la même orientation que celle utilisée pour définir la référence de départ.
2. Charger le fichier d'exploration (`loadExploration`).
3. Fournir une estimation initiale de sa pose et le relocaliser dans la carte (`relocalizeInMap`). L'exemple officiel utilise `[0, 0]` lorsque le robot est proche du point où l'exploration a commencé ; ne pas reprendre cette valeur sans vérifier que c'est bien le cas.
4. Démarrer le suivi de localisation (`startLocalization`) et lire la pose estimée (`getRobotPositionInMap`). Si la localisation échoue ou paraît incohérente, ne pas lancer le déplacement.
5. Demander la destination métrique près de PC 8 (`navigateToInMap([x, y, ...])`) et vérifier le résultat de l'appel.
6. Arrêter la localisation à la fin de l'essai. Consigner le résultat et toute interruption.

**Ordre à retenir :** carte créée et sauvegardée avant ; à l'exécution, **charger → relocaliser depuis le départ connu → démarrer la localisation → vérifier la pose → envoyer la cible**. Charger la carte ne suffit pas à connaître la position courante.

## Architecture minimale

- **Choregraphe :** dialogue ou déclenchement de démo, synthèse vocale et présentation de l'état.
- **Appel navigation :** une boîte Python Choregraphe ou un script NAOqi qui appelle `ALNavigation`. Tester d'abord l'accès au service et une seule opération ; les APIs de carte ne sont pas simplement une séquence de boîtes `Say`.
- **Destination :** fixer PC 8 dans le prototype. L'entrée vocale et la lecture automatique des numéros sur les écrans sont hors périmètre.
- **Affichage :** grands numéros PC 1, PC 2, etc. comme signalétique pour le public, pas comme système de localisation.

Dans la documentation NAOqi 2.5, `navigateToInMap` utilise la carte chargée ; l'orientation finale `theta` n'est pas prise en compte actuellement. Pour cette démo, seul l'arrêt dans une zone libre près de PC 8 est nécessaire.

## Checklist de validation

### Avant d'investir dans la carte

- [ ] Le professeur ou le responsable du parc valide le déplacement du robot dans la salle.
- [ ] Le Pepper disponible expose bien `ALNavigation` et une version compatible des méthodes de localisation.
- [ ] Une plage de test est prévue avant la fermeture du bâtiment en décembre.
- [ ] L'allée entre les postes est assez large et la cible PC 8 est une zone d'arrêt dégagée.

### Avant la présentation

- [ ] Carte enregistrée et réutilisable après redémarrage/reconnexion.
- [ ] Pepper relocalisé correctement à PC 3 lors de plusieurs essais depuis la pose prévue.
- [ ] Trajet PC 3 → PC 8 répété au moins cinq fois dans la salle vide, sans obstacle inattendu.
- [ ] Échec de localisation ou cible inaccessible détecté et annoncé ; aucun succès supposé.
- [ ] Un opérateur reste près du robot, connaît la procédure d'arrêt du labo et peut interrompre l'essai.
- [ ] Essais filmés ; vidéo locale vérifiée comme solution de secours.
- [ ] Aucun participant ne suit Pepper et aucun déplacement n'est présenté comme une aide à la mobilité validée.

## Sécurité et limites

- Faire les premiers essais dans une salle vide, sous supervision de l'encadrant. Éloigner personnes, chaises mobiles, sacs et câbles du trajet.
- La détection d'obstacles et la planification de trajectoire ne remplacent pas la supervision humaine ni une validation de sécurité.
- La disposition de la salle doit rester proche de celle de la carte. Des postes et des rangées répétitifs peuvent rendre la localisation ambiguë.
- Les labels sur les moniteurs ne sont pas lus automatiquement. Ajouter OCR ou reconnaissance de marqueurs serait un autre chantier.
- Ne pas faire suivre le robot par une personne malvoyante dans ce PoC.

## Solution de repli

Si `ALNavigation`, la localisation ou le trajet ne fonctionne pas de façon répétable : ne pas improviser une navigation autonome. Présenter une vidéo d'un essai supervisé si un essai réel a été réalisé ; sinon, garder Pepper immobile et expliquer que la navigation sur carte reste une piste. Une trajectoire `Move Along` préenregistrée peut être évaluée séparément, depuis une pose fixe et uniquement avec accord et supervision ; elle ne doit pas être décrite comme une localisation sur carte.
