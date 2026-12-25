"""Exercice final B : élection sur un anneau.

Les processus 1, 2, ..., n sont disposés en cercle : le successeur de p est p + 1,
celui de n est 1. Même format de résultat que election() dans bully.py.
"""
from bully import election, resume


def successeur(p, n):
    return p % n + 1


def transmettre(type_, de, en_service, n, messages):
    """Envoie un message au successeur de `de` en service.

    Un message envoyé à un processus en panne est perdu : il compte quand même,
    et l'expéditeur réessaie avec le processus suivant. Renvoie le destinataire atteint.
    """
    vers = successeur(de, n)
    while True:
        messages.append((type_, de, vers))
        if vers in en_service:
            return vers
        vers = successeur(vers, n)


def election_anneau(initiateur, en_service, n):
    """Renvoie (leader, liste des messages (type, de, vers))."""
    messages = []
    # 1. ELECTION fait le tour de l'anneau en accumulant les processus en service
    vus = [initiateur]
    courant = initiateur
    while True:
        courant = transmettre("ELECTION", courant, en_service, n, messages)
        if courant == initiateur:
            break
        vus.append(courant)
    # 2. De retour chez l'initiateur : le leader est le plus grand processus en service
    leader = max(vus)
    # 3. COORDINATEUR fait à son tour le tour de l'anneau
    courant = initiateur
    while True:
        courant = transmettre("COORDINATEUR", courant, en_service, n, messages)
        if courant == initiateur:
            break
    return leader, messages


def resume_anneau(messages):
    return ", ".join(f"{sum(1 for m in messages if m[0] == t)} {t}" for t in ("ELECTION", "COORDINATEUR"))


if __name__ == "__main__":
    leader, msgs = election_anneau(2, {1, 2, 3, 4}, 5)
    print(f"Scénario 1 : leader {leader}, {len(msgs)} messages ({resume_anneau(msgs)})")

    leader, msgs = election_anneau(4, {1, 2, 3, 4, 5}, 6)
    print(f"Scénario 2 : leader {leader}, {len(msgs)} messages ({resume_anneau(msgs)})")
    for m in msgs:
        print("  ", *m)

    print("\n         ------ anneau ------    ------ Bully ------")
    print("  n     meilleur     pire       meilleur     pire")
    for n in (5, 10, 20):
        en_service = set(range(1, n))       # le leader n est en panne
        _, a_m = election_anneau(n - 1, en_service, n)
        _, a_p = election_anneau(1, en_service, n)
        _, b_m = election(n - 1, en_service, n)
        _, b_p = election(1, en_service, n)
        print(f"{n:>3}   {len(a_m):>10} {len(a_p):>8}     {len(b_m):>10} {len(b_p):>8}")
