# Plan concret — démo de guidage Pepper vers C028

> **Ancienne proposition, remplacée :** le scénario envisagé est maintenant la navigation PC 3 → PC 8 dans une salle de TP. Voir le [nouveau plan](./proposition-demo-navigation-pc3-pc8.md).

## Décision de périmètre pour janvier

**Pepper reste immobile à un point de départ connu et donne oralement un itinéraire fixe jusqu'à C028.** Il ne se localise pas et ne navigue pas de façon autonome dans ce PoC. Le point de départ est connu parce que l'équipe place le robot au bon endroit et dans la bonne orientation avant la démo.

Ce choix permet de montrer le principe du guidage sans prétendre que le robot peut conduire une personne malvoyante en sécurité. La navigation réelle dans le hall est une étape ultérieure, à concevoir et valider avec l'encadrant.

## Déroulé de la démo

1. Placer Pepper sur une position de départ convenue dans le hall, face à un repère fixe.
2. Déclencher le comportement depuis Choregraphe. Si la reconnaissance vocale fonctionne déjà dans le bruit du hall, le présentateur peut demander « Où se trouve C028 ? » ; sinon, ne pas ajouter cette dépendance.
3. Pepper répond avec une indication courte, vérifiée sur place, par exemple : « Pour rejoindre C028 depuis ce hall, avancez jusqu'à [repère], puis [direction]. »
4. Pepper ne roule pas. Le présentateur précise que le robot fournit actuellement des indications depuis un point de départ fixe et que la navigation autonome reste à développer.

Ne pas réciter un itinéraire supposé : remplacer les éléments entre crochets par des repères réellement vérifiés au CERI. Si C028 n'est pas un trajet simple, choisir une destination proche et facile à vérifier.

## Plan de réalisation

### 1. Relever et figer le trajet — avant la fermeture du bâtiment

- [ ] Demander un créneau au labo à l'encadrant et coordonner l'accès avec Maxime.
- [ ] Avec une personne connaissant le bâtiment, repérer le hall de départ et confirmer l'emplacement exact de C028.
- [ ] Parcourir le trajet à pied ; noter le point de départ, l'orientation, les virages et 2 ou 3 repères visibles.
- [ ] Écrire une instruction courte et non ambiguë, puis la faire vérifier par une autre personne.
- [ ] Noter les limites : portes, escaliers, travaux, changements possibles, chemin accessible à confirmer.
- [ ] Photographier les repères utiles si cela est autorisé ; conserver une copie du trajet et du script pour travailler pendant la fermeture.

### 2. Implémenter le comportement minimal

- [ ] Dans Choregraphe, créer un comportement déclenché manuellement avec une ou deux boîtes `Say`.
- [ ] Faire annoncer explicitement l'origine : « Depuis le hall d'accueil… »
- [ ] Donner uniquement les étapes du trajet vérifié ; ne pas annoncer un suivi de position ni une détection dynamique.
- [ ] Ajouter une répétition simple de l'indication si le temps le permet ; ne pas rendre la tablette ou l'API EDT nécessaires.
- [ ] Enregistrer une vidéo de la séquence réelle sur Pepper comme solution de secours.

### 3. Tester au labo

- [ ] Installer Pepper au même emplacement et dans la même orientation que lors du relevé.
- [ ] Vérifier le volume et l'intelligibilité de la voix dans le hall.
- [ ] Répéter le déclenchement au moins cinq fois ; vérifier que la bonne réponse part à chaque fois.
- [ ] Faire écouter l'instruction à une personne qui ne connaît pas le trajet ; vérifier qu'elle la comprend.
- [ ] Répéter la démo complète avec un chronomètre et filmer un essai propre.
- [ ] Si le robot a été déplacé ou tourné, le remettre au repère de départ avant la démo ; sinon, annuler et utiliser la vidéo.

## Comment Pepper « sait » où il est dans ce PoC

Il ne le sait pas automatiquement. L'équipe définit un état fixe, par exemple `départ = hall_accueil`, en installant Pepper à côté d'un repère fixe et autorisé, sans gêner le passage, toujours orienté de la même façon. Le script est associé à ce seul départ. Un déplacement du robot invalide cette hypothèse : il faut le replacer avant de lancer le script.

Les lasers, sonars et bumpers servent notamment à détecter certains obstacles ; ils ne disent pas, à eux seuls, « je suis devant C028 » et ne garantissent pas un itinéraire sûr. Le support de formation montre des comportements de déplacement (`Move To`, `Move Along`) et la détection de repères NAOMark ; cela ne constitue pas encore une navigation autonome validée dans le hall. Voir le [support de formation Pepper/Choregraphe](../docs/pepper/support_formation.pdf).

## Pour une vraie navigation dans le hall — après le PoC

Ne pas ajouter ces travaux à la démo de janvier. Avant tout déplacement autonome, faire valider par l'encadrant la pile de navigation disponible sur le Pepper du labo et prévoir des essais supervisés, sans usager à guider.

1. Cartographier le trajet autorisé et choisir une méthode de localisation : départ connu avec estimation du déplacement, repères visuels à des endroits clés, ou pile de navigation/localisation existante si elle est disponible.
2. Tester si Pepper peut reconnaître ces repères dans les conditions réelles (éclairage, personnes, portes et mobilier déplacé). Un NAOMark peut être étudié comme repère, pas supposé fiable sans test.
3. Ajouter une consigne à la fois et vérifier chaque arrêt et chaque virage sous supervision. Les capteurs d'obstacles ne remplacent ni la localisation ni un dispositif de sécurité certifié.
4. Définir un arrêt immédiat, un mode manuel et un accompagnement humain ; ne jamais présenter le système comme moyen autonome d'assistance à la mobilité sans validation dédiée.

## Critères « prêt à présenter »

- [ ] Le trajet et chaque repère sont confirmés sur place par une personne du CERI.
- [ ] Le script annonce correctement qu'il part du hall d'accueil.
- [ ] La démo fonctionne cinq fois de suite depuis le même emplacement.
- [ ] Pepper ne se déplace pas ; aucune capacité de localisation ou d'évitement dynamique n'est revendiquée.
- [ ] Une vidéo de secours est disponible et le binôme sait expliquer les limites.
