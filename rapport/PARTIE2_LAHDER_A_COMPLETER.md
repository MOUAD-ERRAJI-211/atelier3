# Atelier 3 — Partie 2 (Abdelaziz Lahder)

Section à intégrer au rapport à la place des encadrés « À compléter par Abdelaziz Lahder »
(sections 6, 7, 9 et 10). Même présentation que la partie 1 : code, capture du terminal, réponses.

## 6. Partie 4 — L'élection Bully

### Étape 4.1 — Le programme complet
<!-- extrait de bully.py : fonction election -->

### Étape 4.2 — Lancer et observer
<!-- capture : python bully.py (scénario 1 : leader 4, 12 messages) -->

**Q12.** <!-- suivre les messages du scénario 2 un par un ; pourquoi 5 devient leader alors que 4 a lancé l'élection -->

**Q13.** <!-- évolution du meilleur et du pire cas avec n ; formule pour chacun -->

**Q14.** <!-- 5 seulement lent, se manifeste après l'élection de 4 : que se passe-t-il, quel problème -->

## 7. Partie 5 — Réplication et quorums

### Étape 5.1 — Le programme complet
<!-- extrait de quorums.py -->

### Étape 5.2 — Lancer et observer
<!-- capture : python quorums.py -->

**Q15.** <!-- lignes R+W>N ; la ligne (3,1,1) avec 2 pannes : garantie ou hasard ? -->

**Q16.** <!-- pourquoi R+W>N garantit qu'une lecture voit la dernière écriture -->

**Q17.** <!-- pannes supportées avec (3,2,2) et (3,1,1) -->

**Q18.** <!-- lien avec le théorème CAP -->

**Q19.** <!-- synchrone ou asynchrone pour les répliques hors des W ; que perd-on si les W tombent avant propager() -->

## 9. Exercice final B — Élection sur un anneau

<!-- extrait de anneau.py + capture (scénario 1 : leader 4, 10 messages ; scénario 2 : leader 5, 12 messages ; n = 10 : 20 messages) -->

**QF3.** <!-- évolution du nombre de messages avec n ; dépend-il de l'initiateur ? -->

**QF4.** <!-- n = 20 : quel algorithme ? et si la panne est toujours détectée par n-1 ? -->

## 10. Exercice final C — Réparer à la lecture

<!-- extrait de final_quorums.py + capture (2/4/3, 3/4/5, 1/5/1) -->

**QF5.** <!-- pourquoi la réparation ne sert à rien avec (3,1,1) -->

**QF6.** <!-- la réparation remplace-t-elle propager() ? quelles données resteraient en retard ? -->
