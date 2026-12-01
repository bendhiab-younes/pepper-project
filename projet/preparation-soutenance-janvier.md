# Préparation de la présentation de janvier — CERIBot

**Date à confirmer :** autour des 4, 5 ou 6 janvier 2027.  
**But :** présenter un dossier propre, un cahier des charges opérationnel et une démonstration crédible de l'avancement.

## Ce qu'il faut montrer

- **Le besoin et la proposition :** Pepper comme assistant d'accueil accessible au CERI.
- **Le périmètre :** guidage vocal, aide à la communication en LSF et transcription/résumé de cours. Distinguer clairement ce qui fonctionne déjà, ce qui sera démontré et ce qui reste une piste.
- **La démonstration :** montrer en direct un seul scénario de bout en bout, choisi parmi les fonctions réellement opérationnelles. Ne pas essayer de démontrer les trois modules si leur intégration n'est pas prête.
- **La valeur ajoutée :** expliquer une amélioration concrète par rapport à un Pepper limité aux échanges de base (par exemple, une information contextualisée ou une interaction accessible), puis comment elle sera évaluée.
- **La suite :** présenter les étapes, les dépendances, les risques et les critères de réussite du semestre suivant.

## Scénario candidat : navigation de PC 3 à PC 8

La démo envisagée se déroule dans une salle de TP préparée : Pepper part de PC 3 et rejoint une zone dégagée près de PC 8, après chargement d'une carte et localisation du robot. Cette piste doit d'abord être validée sur le Pepper du labo : les APIs de navigation sur carte sont expérimentales. Ne la présenter comme navigation autonome que si plusieurs essais réels réussissent sous supervision.

Le périmètre est volontairement limité à un départ et une destination fixes. Les numéros affichés sur les écrans identifient les postes pour le public ; ils ne localisent pas Pepper. Voir le [plan technique de la démo PC 3 → PC 8](proposition-demo-navigation-pc3-pc8.md). Ne pas faire suivre le robot par une personne dans ce PoC.

## Déroulé conseillé de la démo (3–4 min)

1. **Présenter le cas d'usage (20 s) :** qui utilise CERIBot et quel problème il résout.
2. **Lancer le scénario (1–2 min) :** déclencher le trajet PC 3 → PC 8 et montrer le départ, l'arrivée et le statut rapporté par le système.
3. **Montrer le résultat et sa valeur (30 s) :** ce que l'utilisateur obtient et en quoi c'est plus accessible ou utile qu'un échange standard.
4. **Conclure (30 s) :** préciser ce qui est déjà fait, une limite connue et la prochaine amélioration prévue.

Une personne manipule le robot, l'autre présente. Tester la séquence plusieurs fois et chronométrer. Si un service ou le réseau est simulé, l'annoncer clairement ; ne pas présenter une maquette comme une fonction intégrée.

**Plan B :** si la localisation ou le trajet n'est pas répétable, ne pas improviser un déplacement autonome. Montrer la vidéo d'un essai supervisé réussi ou garder Pepper immobile et expliquer que la navigation sur carte reste à développer.

## Plan de travail

1. **Dès maintenant :** confirmer la date, le format et les attentes avec l'encadrant ; choisir le scénario de démonstration et définir le minimum fonctionnel.
2. **Avant la fermeture de décembre :** demander un créneau au laboratoire à l'encadrant et coordonner l'accès au robot avec Maxime. Tester et filmer les séquences utiles. Le bâtiment étant fermé pendant les vacances, ne pas compter sur un accès au labo à cette période.
3. **Pendant la préparation :** finaliser le cahier des charges comme outil de pilotage : objectifs, périmètre, tâches, responsables, échéances, risques, critères de validation et solutions de repli.
4. **Avant la présentation :** répéter la démonstration dans les conditions prévues, préparer une vidéo de secours et vérifier que le dossier et le support racontent la même histoire.

## Checklist

- [ ] Date et durée de présentation confirmées
- [ ] Cahier des charges relu, complet et réaliste ; périmètre priorisé (MVP / extensions)
- [ ] Avancement réel, éléments non terminés et limites explicitement identifiés
- [ ] Disponibilité d'ALNavigation confirmée ; trajet PC 3 → PC 8 répété avec succès ou plan B choisi
- [ ] Démo de 3–4 minutes répétée et chronométrée ; rôles du binôme répartis
- [ ] Créneau labo et accès au robot organisés avant la fermeture de décembre
- [ ] Vidéo de secours enregistrée et vérifiée ; séquences de test conservées
- [ ] Support prêt : besoin, solution, architecture, démonstration, risques, prochaines étapes
- [ ] Plan B prêt si Pepper, le réseau ou un service externe tombe en panne

> L'absence de retour précédent ne vaut pas validation du projet : s'en servir comme occasion de clarifier les attentes, sans la présenter comme une approbation.
