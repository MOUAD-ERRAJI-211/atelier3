# Atelier 3 : Communiquer et se coordonner

Systèmes parallèles et distribués (Prof. Abdelali Saidi), Master Data et IA, INPT, 2026-2027.

- **Binôme :** Mouad Erraji, Abdelaziz Lahder
- **Rapport de la partie 1 :** [`rapport/ATELIER3_PARTIE1_ERRAJI.pdf`](rapport/ATELIER3_PARTIE1_ERRAJI.pdf)
- **Rapport complet (parties 1 et 2, Q1-Q19, QF1-QF6) :** [`rapport/ATELIER3_ERRAJI_LAHDER.pdf`](rapport/ATELIER3_ERRAJI_LAHDER.pdf)

L'atelier est partagé en deux moitiés : Mouad a réalisé la **partie 1** (déjà dans ce dépôt) ;
Abdelaziz réalise la **partie 2** et ajoute sa section au rapport.

| Partie du sujet | Contenu | Responsable | État |
|---|---|---|---|
| Partie 0 | environnement (venv, Flask, requests) | Mouad | ✅ fait |
| Partie 1 | BilletExpress en un seul programme, Q1-Q3 | Mouad | ✅ fait |
| Partie 2 | API REST Flask (verrou, idempotence), client de test, Q4-Q7 | Mouad | ✅ fait |
| Partie 3 | horloges de Lamport, Q8-Q11 | Mouad | ✅ fait |
| Exercice A | annuler une réservation (GET / DELETE), QF1-QF2 | Mouad | ✅ fait |
| Partie 4 | élection Bully, Q12-Q14 | **Abdelaziz** | ⬜ à faire |
| Partie 5 | réplication et quorums, Q15-Q19 | **Abdelaziz** | ⬜ à faire |
| Exercice B | élection sur un anneau, QF3-QF4 | **Abdelaziz** | ⬜ à faire |
| Exercice C | réparer à la lecture, QF5-QF6 | **Abdelaziz** | ⬜ à faire |

## Ce que Mouad a fait (partie 1)

| Fichier | Rôle | Résultat |
|---|---|---|
| `billetexpress_local.py` | partie 1 : réserver, payer, e-mail dans un seul programme ; simulation de la panne d'e-mails (étape 1.3) | 2 achats acceptés, 1 refusé, 1 place restante |
| `serveur.py` | partie 2 : API REST Flask, verrou, `id_requete` ; **exercice A** : `GET /reservations`, `DELETE /reservations/<numero>` | voir ci-dessous |
| `client_test.py` | partie 2 : client de test du sujet (dont 60 réservations concurrentes) | 6 lignes `[OK]` |
| `test_annulation.py` | exercice A : client de test du sujet | 5 lignes `[OK]` |
| `lamport.py` | partie 3 : horloges de Lamport | `a=1 b=2 c=1 d=3 e=4 f=7 g=1 h=5 i=6` |
| `postman/Atelier3_BilletExpress.postman_collection.json` | 18 requêtes Postman avec vérifications (concerts, réservations, erreurs 400/404/409, idempotence, annulation) | 18 requêtes, 30 vérifications, 0 échec |
| `rapport/ATELIER3_PARTIE1_ERRAJI.pdf` | rapport : captures de chaque étape (terminaux, curl, Postman), réponses Q1-Q11, QF1-QF2 | |

Le rapport suit déjà le plan complet de l'atelier : les sections 6, 7, 9 et 10 contiennent un encadré
« À compléter par Abdelaziz Lahder ».

## Ce qu'Abdelaziz doit faire (partie 2)

1. **Récupérer le dépôt et l'environnement**
   ```bash
   git clone https://github.com/MOUAD-ERRAJI-211/atelier3.git
   cd atelier3
   python -m venv .venv
   source .venv/bin/activate          # Windows / Git Bash : source .venv/Scripts/activate
   pip install -r requirements.txt
   ```
2. **Partie 4 — Bully** : créer `bully.py` (code de l'étape 4.1 du sujet), le lancer (`python bully.py`), faire une capture.
   Valeur de contrôle : scénario 1 → leader 4, 12 messages. Répondre à **Q12, Q13, Q14**.
3. **Partie 5 — Quorums** : créer `quorums.py` (étape 5.1), le lancer, faire une capture.
   Point de contrôle : les deux lectures périmées sont sur des lignes où R + W ≤ N. Répondre à **Q15 à Q19**.
4. **Exercice B — Anneau** : écrire `anneau.py` avec `election_anneau(initiateur, en_service, n)` qui renvoie
   `(leader, messages)` au même format que `election` ; reprendre les deux scénarios et le tableau meilleur / pire cas.
   Valeurs de contrôle : scénario 1 → leader 4, 10 messages ; scénario 2 → leader 5, 12 messages ; n = 10 → 20 messages
   dans les deux cas. Répondre à **QF3, QF4**.
5. **Exercice C — Réparer à la lecture** : écrire `final_quorums.py` (`from quorums import Stockage`, classe
   `StockageRepare(Stockage)` avec `lire(cle, r)` et `a_jour(cle)`), afficher pour (3,2,2), (5,3,3), (3,1,1) :
   à jour avant / valeur lue / à jour après. Valeurs de contrôle : 2/4/3, 3/4/5, 1/5/1. Répondre à **QF5, QF6**.
6. **Rapport** : remplir [`rapport/PARTIE2_LAHDER_A_COMPLETER.md`](rapport/PARTIE2_LAHDER_A_COMPLETER.md)
   (code, captures, réponses), mettre les captures dans `rapport/captures/`, puis intégrer ces sections à la place
   des encadrés « À compléter » du rapport et exporter le PDF final `ATELIER3_ERRAJI_LAHDER.pdf`.
7. **Pousser** : `git add . && git commit -m "Partie 2 : Bully, quorums, anneau, réparation à la lecture" && git push`.

## Lancer la partie 1

```bash
python billetexpress_local.py
python lamport.py

# Terminal 1
python serveur.py
# Terminal 2
python client_test.py          # redémarrer le serveur avant (les données sont en mémoire)
python test_annulation.py      # exercice A, sur un serveur redémarré
curl -i -X DELETE http://127.0.0.1:5000/reservations/1
```

Postman : *Import* → `postman/Atelier3_BilletExpress.postman_collection.json`, puis exécuter les requêtes dans l'ordre
sur un serveur fraîchement démarré (ou `npx newman run postman/Atelier3_BilletExpress.postman_collection.json`).
