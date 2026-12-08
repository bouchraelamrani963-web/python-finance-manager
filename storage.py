import json
from pathlib import Path
from models import Transactie
BESTAND = Path(__file__).resolve().parent / "transacties.json"


def laad_transacties():
    if not BESTAND.exists():
        return []
    with BESTAND.open("r", encoding="utf-8") as bestand:
        gegevens = json.load(bestand)

    transacties = []
    for item in gegevens:
        transactie = Transactie(id=item["id"], soort=item["soort"], datum=item["datum"], categorie=item["categorie"], omschrijving=item["omschrijving"], bedrag=item["bedrag"])
        transacties.append(transactie)
        return transacties
        
def bewaar_transacties(transacties):
    gegevens = []
    for transactie in transacties:
        gegevens.append(transactie.naar_dict())

    with BESTAND.open("w", encoding="utf-8") as bestand:
        json.dump(gegevens, bestand, indent=2, ensure_ascii=False)



    