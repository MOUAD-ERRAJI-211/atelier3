"""Client de test de l'exercice final A (fourni par le sujet)."""
import requests

URL = "http://127.0.0.1:5000"


def verifier(description, condition):
    print(f"[{'OK' if condition else 'ÉCHEC'}] {description}")


def places(cid):
    return requests.get(f"{URL}/concerts/{cid}", timeout=3).json()["places"]


r = requests.post(f"{URL}/concerts/c2/reservations", json={"places": 3}, timeout=3)
numero = r.json()["numero"]
verifier("réservation de 3 places sur c2", r.status_code == 201 and places("c2") == 2)

r = requests.get(f"{URL}/reservations", timeout=3)
verifier("GET /reservations liste la réservation",
         r.status_code == 200 and any(x["numero"] == numero for x in r.json()))

r = requests.delete(f"{URL}/reservations/{numero}", timeout=3)
verifier("annulation : 200 et places rendues", r.status_code == 200 and places("c2") == 5)

r = requests.delete(f"{URL}/reservations/{numero}", timeout=3)
verifier("seconde annulation : 409 et places inchangées",
         r.status_code == 409 and places("c2") == 5)

r = requests.delete(f"{URL}/reservations/999", timeout=3)
verifier("réservation inconnue : 404", r.status_code == 404)
