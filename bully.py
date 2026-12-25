from collections import deque


def election(initiateur, en_service, n):
    """Simule l'algorithme Bully pour les processus 1..n.

    Règles :
    - un processus q qui lance une élection envoie ELECTION à tous les processus
      de numéro supérieur ;
    - chaque processus en service qui reçoit ELECTION répond OK, puis lance
      à son tour une élection (une seule fois) ;
    - un processus qui ne reçoit aucun OK devient leader et envoie
      COORDINATEUR à tous les processus de numéro inférieur.

    Renvoie (leader, liste des messages (type, de, vers)).
    """
    messages = []
    a_traiter = deque([initiateur])   # processus qui doivent lancer une élection
    lancees = {initiateur}            # processus qui l'ont déjà lancée
    leader = None
    while a_traiter:
        q = a_traiter.popleft()
        reponse = False
        for s in range(q + 1, n + 1):
            messages.append(("ELECTION", q, s))
            if s in en_service:
                messages.append(("OK", s, q))
                reponse = True
                if s not in lancees:
                    lancees.add(s)
                    a_traiter.append(s)
        if not reponse:
            leader = q
            for s in range(1, q):
                messages.append(("COORDINATEUR", q, s))
    return leader, messages


def resume(messages):
    types = ("ELECTION", "OK", "COORDINATEUR")
    return ", ".join(f"{sum(1 for m in messages if m[0] == t)} {t}" for t in types)


if __name__ == "__main__":
    # Scénario du cours : 5 processus, 5 en panne, 2 détecte la panne
    leader, msgs = election(2, {1, 2, 3, 4}, 5)
    print(f"Scénario 1 : leader {leader}, {len(msgs)} messages ({resume(msgs)})")

    # 6 processus, 6 en panne, 4 détecte la panne
    leader, msgs = election(4, {1, 2, 3, 4, 5}, 6)
    print(f"Scénario 2 : leader {leader}, {len(msgs)} messages ({resume(msgs)})")
    for m in msgs:
        print("  ", *m)

    print("\n  n   meilleur cas   pire cas")
    for n in (5, 10, 20):
        en_service = set(range(1, n))       # le leader n est en panne
        _, meilleur = election(n - 1, en_service, n)
        _, pire = election(1, en_service, n)
        print(f"{n:>3}   {len(meilleur):>12}   {len(pire):>8}")
