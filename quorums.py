class Indisponible(Exception):
    """Pas assez de répliques en service pour atteindre le quorum."""


class Replique:
    def __init__(self, nom):
        self.nom = nom
        self.en_service = True
        self.donnees = {}       # cle -> (version, valeur)

    def appliquer(self, cle, version, valeur):
        """Enregistre la valeur si elle est plus récente que celle qu'on a."""
        if version > self.donnees.get(cle, (0, None))[0]:
            self.donnees[cle] = (version, valeur)

    def lire(self, cle):
        return self.donnees.get(cle, (0, None))


class Stockage:
    def __init__(self, n):
        self.repliques = [Replique(f"R{i + 1}") for i in range(n)]
        self.version = 0
        self.en_attente = []    # écritures pas encore arrivées

    def en_service(self):
        return [r for r in self.repliques if r.en_service]

    def ecrire(self, cle, valeur, w):
        actives = self.en_service()
        if len(actives) < w:
            raise Indisponible(f"écriture : {len(actives)} répliques < W = {w}")
        self.version += 1
        for r in actives[:w]:                 # écriture confirmée sur W répliques
            r.appliquer(cle, self.version, valeur)
        for r in actives[w:]:                 # les autres la recevront plus tard
            self.en_attente.append((r, cle, self.version, valeur))

    def propager(self):
        """Livre les écritures en attente (réplication asynchrone)."""
        for r, cle, version, valeur in self.en_attente:
            r.appliquer(cle, version, valeur)
        self.en_attente = []

    def lire(self, cle, r):
        actives = self.en_service()
        if len(actives) < r:
            raise Indisponible(f"lecture : {len(actives)} répliques < R = {r}")
        reponses = [rep.lire(cle) for rep in actives[len(actives) - r:]]   # les R dernières
        return max(reponses, key=lambda vv: vv[0])[1]                     # plus grande version


def experience(n, w, r, pannes):
    """Écrit 5 puis 4 dans la clé 'places' et relit. pannes : nombre de répliques en panne."""
    s = Stockage(n)
    for rep in s.repliques[:pannes]:
        rep.en_service = False
    try:
        s.ecrire("places", 5, w)
        s.propager()                 # 5 est connu de toutes les répliques en service
        s.ecrire("places", 4, w)     # 4 n'atteint que W répliques
        valeur = s.lire("places", r)
        etat = "à jour" if valeur == 4 else "PÉRIMÉE"
        return f"lecture = {valeur} ({etat})"
    except Indisponible as e:
        return f"INDISPONIBLE ({e})"


if __name__ == "__main__":
    cas = [(3, 1, 1, 0), (3, 2, 2, 0), (3, 3, 1, 0), (3, 2, 2, 1), (3, 2, 2, 2),
           (3, 1, 1, 2), (5, 3, 2, 0), (5, 3, 3, 0), (5, 3, 3, 2)]
    print(" N  W  R  R+W>N  pannes  résultat")
    for n, w, r, p in cas:
        print(f"{n:>2} {w:>2} {r:>2} {str(r + w > n):>6} {p:>7}  {experience(n, w, r, p)}")
