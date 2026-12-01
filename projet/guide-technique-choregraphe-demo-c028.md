# Guide technique — prototype Pepper « Où se trouve C028 ? »

> **Ancien scénario, remplacé :** utiliser le [plan de navigation PC 3 → PC 8](./proposition-demo-navigation-pc3-pc8.md) pour la nouvelle démo.

Ce guide décrit un PoC de janvier **sans déplacement autonome** : Pepper, installé à un point fixe du hall, prononce un itinéraire vérifié vers C028. Pour le périmètre et les limites du scénario, voir le [plan de démo](./plan-demo-guidage-c028.md).

## Résultat attendu

- Une personne déclenche la démo.
- Pepper dit en français une courte indication depuis un départ précis.
- Pepper ne roule pas et ne prétend pas connaître sa position.
- Une vidéo enregistrée sert de secours.

Pas besoin, pour cette version, de Rasa/vLLM, FastAPI, caméra, API d'emploi du temps, cartographie, tablette ou reconnaissance vocale.

## Matériel et préparation

- [ ] Choregraphe Suite **2.5.10**, version recommandée dans le [sujet CERIBot](../sujet/03-sujet-ceribot.md).
- [ ] Accès au Pepper confirmé avec l'encadrant ; créneau labo coordonné avec Maxime.
- [ ] Ordinateur et Pepper sur le réseau du laboratoire ; adresse IP du robot notée.
- [ ] Itinéraire vers C028 parcouru et vérifié sur place avec une personne connaissant le bâtiment.
- [ ] Phrase finale prête, avec le point de départ explicite : « Depuis le hall d'accueil… »
- [ ] Aucun déplacement du robot prévu ; espace autour de Pepper dégagé.

## Créer le comportement dans Choregraphe

1. **Créer un projet Pepper** et un comportement neuf, par exemple `GuidageC028`.
2. Dans l'éditeur de comportement, garder l'événement `onStart`.
3. Dans **Box Libraries**, rechercher la boîte de synthèse vocale **Say**.
4. Glisser une boîte `Say` dans l'espace de travail. Dans ses paramètres, saisir une première phrase courte, par exemple :  
   `Bonjour. Je peux vous indiquer le chemin vers la salle C028.`
5. Ajouter une deuxième boîte `Say` avec l'itinéraire réel et vérifié. Exemple à compléter, pas à réciter tel quel :  
   `Depuis le hall d'accueil, allez jusqu'à [repère]. Ensuite, [direction et repère suivant].`
6. Relier le flux d'exécution de `onStart` à la première boîte `Say`, puis la sortie de fin de la première à la deuxième. Garder les phrases séparées pour que Pepper fasse une pause naturelle.
7. Ajouter au besoin une dernière phrase explicite :  
   `Je reste à ma place ; cette indication part du hall d'accueil.`
8. Enregistrer le projet. Ne placer aucune boîte `Move To`, `Move Along` ou commande de moteur dans ce comportement.

La boîte `Say` prend sa phrase dans ses paramètres. Le support de formation distingue aussi `SayText`, qui prend le texte sur son entrée `onStart`. Pour ce petit script fixe, commencer avec `Say`. Voir le [support de formation Choregraphe](../docs/pepper/support_formation.pdf).

## Tester avant la présentation

1. **Tester le flux dans Choregraphe.** Le robot virtuel permet de vérifier l'ordre des boîtes, mais il n'a ni haut-parleur ni synthèse vocale : il ne valide donc pas la voix.
2. **Se connecter au vrai Pepper.** Dans l'interface de connexion de Choregraphe, choisir le robot ou saisir son adresse IP. Vérifier que la connexion est établie avant d'envoyer le comportement.
3. **Envoyer et lancer le comportement sur le robot** avec les commandes de gestion des applications de Choregraphe. Ne pas activer son lancement automatique au démarrage.
4. Vérifier avec l'encadrant la langue/la voix configurée, le volume, la prononciation des noms de salles et l'intelligibilité dans le hall.
5. Répéter depuis le point de départ convenu au moins cinq fois. Vérifier qu'aucune boîte ni aucun autre comportement ne fait rouler Pepper.
6. Faire écouter l'instruction à une personne qui ne connaît pas le trajet. Corriger toute étape ambiguë.
7. Filmer un essai réussi avec le son clairement audible ; vérifier la vidéo et la garder hors ligne pour la présentation.

## Déclenchement : choisir une seule option

**Option la plus fiable pour le PoC : lancement manuel depuis Choregraphe.** Le présentateur explique qu'il déclenche la réponse à la demande du visiteur ; l'entrée vocale automatique n'est pas encore intégrée. Ne pas laisser un comportement parler spontanément au démarrage.

**Option facultative : commande vocale fixe.** Si l'encadrant confirme que la boîte `Speech Reco` fonctionne correctement en français sur ce robot, configurer uniquement une expression courte (« C028 » ou « Où est C028 ? »), puis relier la sortie reconnue au comportement de réponse. Tester plusieurs fois dans le bruit réel du hall et garder un déclenchement manuel si la phrase n'est pas reconnue. La reconnaissance vocale n'est pas un prérequis de la démo.

## Checklist jour J

- [ ] Pepper est exactement au point de départ vérifié, dans la bonne orientation.
- [ ] Pepper est connecté et le comportement est chargé ; la réponse est testée une fois avant l'arrivée du public.
- [ ] Volume audible, itinéraire réel, aucune porte ou consigne d'accès supposée.
- [ ] Présentateur prêt à déclencher la réponse manuellement si la voix échoue.
- [ ] Vidéo de secours ouverte localement et son vérifié.
- [ ] Le binôme précise que Pepper reste immobile et que sa position est fixée manuellement pour ce prototype.

### Dépannage rapide

| Problème | Action |
|---|---|
| Choregraphe ne trouve pas Pepper | Vérifier le réseau du labo et saisir l'IP manuellement ; ne pas perdre du temps à diagnostiquer pendant la présentation. |
| Le robot ne parle pas | Vérifier connexion, volume et lancement sur le vrai robot ; sinon montrer la vidéo. |
| La voix est mal comprise | Raccourcir les phrases, répéter plus lentement, tester à l'endroit exact. |
| Pepper a été déplacé | Le replacer au point de départ et dans l'orientation convenus ; sinon ne pas donner l'itinéraire. |
| La reconnaissance ne comprend pas | Revenir au lancement manuel ; ne pas improviser ni prétendre que l'ASR fonctionne. |
