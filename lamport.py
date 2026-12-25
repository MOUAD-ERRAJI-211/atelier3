class ProcessusLamport:
    def __init__(self, nom):
        self.nom = nom
        self.h = 0

    def evenement(self):
        """Événement local : H = H + 1."""
        self.h += 1
        return self.h

    def envoyer(self):
        """Envoi : H = H + 1 ; le message emporte la date H."""
        self.h += 1
        return self.h

    def recevoir(self, t):
        """Réception d'un message daté t : H = max(H, t) + 1."""
        self.h = max(self.h, t) + 1
        return self.h


def scenario(P0, P1, P2):
    """Exemple du cours : trois processus, messages m1 (P0 -> P1), m2 (P1 -> P2), m3 (P2 -> P0)."""
    e = {}
    e["a"] = P0.evenement()
    e["c"] = P1.evenement()
    e["g"] = P2.evenement()
    e["b"] = m1 = P0.envoyer()
    e["d"] = P1.recevoir(m1)
    e["e"] = m2 = P1.envoyer()
    e["h"] = P2.recevoir(m2)
    e["i"] = m3 = P2.envoyer()
    e["f"] = P0.recevoir(m3)
    return e


if __name__ == "__main__":
    L = scenario(ProcessusLamport("P0"), ProcessusLamport("P1"), ProcessusLamport("P2"))
    print("Lamport :", " ".join(f"{x}={L[x]}" for x in "abcdefghi"))
    for x, y in (("a", "f"), ("b", "h"), ("c", "b"), ("g", "d")):
        print(f"{x} et {y} : H({x}) = {L[x]}, H({y}) = {L[y]}")
