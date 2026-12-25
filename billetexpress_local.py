import time

concerts = {
    "c1": {"nom": "Orchestre de Casablanca", "places": 20, "prix": 150},
    "c2": {"nom": "Festival Gnaoua", "places": 5, "prix": 80},
}
reservations = []


def reserver(cid, nb):
    if concerts[cid]["places"] < nb:
        raise ValueError("places insuffisantes")
    concerts[cid]["places"] -= nb
    numero = len(reservations) + 1
    reservations.append({"numero": numero, "concert": cid, "places": nb})
    return numero


def payer(numero, montant):
    print(f"  paiement de {montant} DH pour la réservation {numero}")


def envoyer_email(numero):
    print(f"  e-mail de confirmation pour la réservation {numero}")


def acheter(client, cid, nb):
    debut = time.perf_counter()
    try:
        numero = reserver(cid, nb)
        payer(numero, nb * concerts[cid]["prix"])
        envoyer_email(numero)
        print(f"{client} : réservation {numero} acceptée", end="")
    except Exception as erreur:
        print(f"{client} : achat refusé ({erreur})", end="")
    print(f" en {(time.perf_counter() - debut) * 1e6:.0f} µs")


acheter("Amina", "c2", 2)
acheter("Youssef", "c2", 2)
acheter("Salma", "c2", 2)
print("Places restantes sur c2 :", concerts["c2"]["places"])
