from concurrent.futures import ThreadPoolExecutor

import requests

URL = "http://127.0.0.1:5000"


def verifier(description, condition):
    print(f"[{'OK' if condition else 'ÉCHEC'}] {description}")


def reserver(cid, corps):
    return requests.post(f"{URL}/concerts/{cid}/reservations", json=corps, timeout=3)


r = requests.get(f"{URL}/concerts", timeout=3)
verifier("GET /concerts renvoie 200 et deux concerts",
         r.status_code == 200 and len(r.json()) == 2)

r = requests.get(f"{URL}/concerts/inconnu", timeout=3)
verifier("concert inconnu : 404", r.status_code == 404)

r = reserver("c2", {"places": 0})
verifier("0 place : 400", r.status_code == 400)

r = reserver("c2", {"places": 6})
verifier("6 places sur c2 (5 disponibles) : 409", r.status_code == 409)

r1 = reserver("c2", {"places": 2, "id_requete": "abc-1"})
r2 = reserver("c2", {"places": 2, "id_requete": "abc-1"})
places = requests.get(f"{URL}/concerts/c2", timeout=3).json()["places"]
verifier("requête répétée : même numéro, une seule réservation",
         r1.status_code == 201 and r1.json() == r2.json() and places == 3)

with ThreadPoolExecutor(max_workers=30) as executeur:
    reponses = list(executeur.map(lambda _: reserver("c1", {"places": 1}), range(60)))
acceptees = sum(1 for r in reponses if r.status_code == 201)
refusees = sum(1 for r in reponses if r.status_code == 409)
restantes = requests.get(f"{URL}/concerts/c1", timeout=3).json()["places"]
verifier(f"concurrence : {acceptees} réservations acceptées, {refusees} refusées, "
         f"{restantes} places restantes",
         acceptees == 20 and refusees == 40 and restantes == 0)
