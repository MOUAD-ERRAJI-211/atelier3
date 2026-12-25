"""Exercice final C : réparer à la lecture."""
from quorums import Stockage


class StockageRepare(Stockage):
    def lire(self, cle, r):
        """Lit comme Stockage.lire, puis répare les répliques lues qui sont en retard."""
        valeur = super().lire(cle, r)                    # lève Indisponible si R n'est pas atteint
        actives = self.en_service()
        lues = actives[len(actives) - r:]                # les mêmes R répliques que Stockage.lire
        version = max(rep.lire(cle)[0] for rep in lues)  # version de la valeur renvoyée
        for rep in lues:
            if rep.lire(cle)[0] < version:
                rep.appliquer(cle, version, valeur)      # réparation
        return valeur

    def a_jour(self, cle):
        """Nombre de répliques (en service ou non) qui ont la dernière version écrite."""
        return sum(1 for rep in self.repliques if rep.lire(cle)[0] == self.version)


if __name__ == "__main__":
    print("N,W,R   à jour avant   valeur lue   à jour après")
    for n, w, r in ((3, 2, 2), (5, 3, 3), (3, 1, 1)):
        s = StockageRepare(n)
        s.ecrire("places", 5, w)
        s.propager()
        s.ecrire("places", 4, w)
        a_jour_avant = s.a_jour("places")
        valeur = s.lire("places", r)
        a_jour_apres = s.a_jour("places")
        print(f"{n},{w},{r}   {a_jour_avant:>12}   {valeur:>10}   {a_jour_apres:>12}")
