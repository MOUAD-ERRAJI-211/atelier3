# Atelier 3 : Communiquer et se coordonner

Systèmes parallèles et distribués (Prof. Abdelali Saidi), Master Data et IA, INPT, 2026-2027.

- **Binôme :** Mouad Erraji, Abdelaziz Lahder
- **Rapport complet :** [`rapport/ATELIER3_ERRAJI_LAHDER.pdf`](rapport/ATELIER3_ERRAJI_LAHDER.pdf)
- Rapport intermédiaire de la partie 1 (conservé) : [`rapport/ATELIER3_PARTIE1_ERRAJI.pdf`](rapport/ATELIER3_PARTIE1_ERRAJI.pdf)

Version complète de l'atelier : les deux moitiés sont réalisées.

| Partie du sujet | Contenu | Responsable | État |
|---|---|---|---|
| Partie 0 | environnement (venv, Flask, requests) | Mouad | ✅ fait |
| Partie 1 | BilletExpress en un seul programme, Q1-Q3 | Mouad | ✅ fait |
| Partie 2 | API REST Flask (verrou, idempotence), client de test, Q4-Q7 | Mouad | ✅ fait |
| Partie 3 | horloges de Lamport, Q8-Q11 | Mouad | ✅ fait |
| Exercice A | annuler une réservation (GET / DELETE), QF1-QF2 | Mouad | ✅ fait |
| Partie 4 | élection Bully, Q12-Q14 | Abdelaziz | ✅ fait |
| Partie 5 | réplication et quorums, Q15-Q19 | Abdelaziz | ✅ fait |
| Exercice B | élection sur un anneau, QF3-QF4 | Abdelaziz | ✅ fait |
| Exercice C | réparer à la lecture, QF5-QF6 | Abdelaziz | ✅ fait |

## Ce que Mouad a fait (partie 1)

| Fichier | Rôle | Résultat |
|---|---|---|
| `billetexpress_local.py` | partie 1 : réserver, payer, e-mail dans un seul programme ; simulation de la panne d'e-mails (étape 1.3) | 2 achats acceptés, 1 refusé, 1 place restante |
| `serveur.py` | partie 2 : API REST Flask, verrou, `id_requete` ; **exercice A** : `GET /reservations`, `DELETE /reservations/<numero>` | voir ci-dessous |
| `client_test.py` | partie 2 : client de test du sujet (dont 60 réservations concurrentes) | 6 lignes `[OK]` |
| `test_annulation.py` | exercice A : client de test du sujet | 5 lignes `[OK]` |
| `lamport.py` | partie 3 : horloges de Lamport | `a=1 b=2 c=1 d=3 e=4 f=7 g=1 h=5 i=6` |
| `postman/Atelier3_BilletExpress.postman_collection.json` | 18 requêtes Postman avec vérifications (concerts, réservations, erreurs 400/404/409, idempotence, annulation) | 18 requêtes, 30 vérifications, 0 échec |
| `rapport/ATELIER3_ERRAJI_LAHDER.pdf` | rapport complet : captures de chaque étape (terminaux, curl, Postman), réponses Q1-Q19, QF1-QF6 | |


## Partie 2 (Abdelaziz)

| Fichier | Rôle | Résultat |
|---|---|---|
| `bully.py` | partie 4 : élection Bully | scénario 1 : leader 4, 12 messages ; scénario 2 : leader 5, 8 messages |
| `quorums.py` | partie 5 : stockage répliqué, quorums R et W | lectures périmées seulement si R + W ≤ N |
| `anneau.py` | exercice B : élection sur un anneau | leader 4 / 10 messages, leader 5 / 12 messages, 2n messages |
| `final_quorums.py` | exercice C : `StockageRepare`, réparation à la lecture | 2/4/3, 3/4/5, 1/5/1 |

## Lancer les programmes

```bash
python billetexpress_local.py
python lamport.py
python bully.py
python quorums.py
python anneau.py
python final_quorums.py

# Terminal 1
python serveur.py
# Terminal 2
python client_test.py          # redémarrer le serveur avant (les données sont en mémoire)
python test_annulation.py      # exercice A, sur un serveur redémarré
curl -i -X DELETE http://127.0.0.1:5000/reservations/1
```

Postman : *Import* → `postman/Atelier3_BilletExpress.postman_collection.json`, puis exécuter les requêtes dans l'ordre
sur un serveur fraîchement démarré (ou `npx newman run postman/Atelier3_BilletExpress.postman_collection.json`).
