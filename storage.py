import json
from decimal import Decimal
from pathlib import Path
from models import Transactie

BESTAND = Path(__file__).resolve().parent / "transacties.json"
BESTAND_BUDGETTEN = Path(__file__).resolve().parent / "budgetten.json"


def laad_transacties():
    if not BESTAND.exists():
        return []
    try:
        with BESTAND.open("r", encoding="utf-8") as bestand:
            gegevens = json.load(bestand)
    except json.JSONDecodeError:
        raise SystemExit("Het JSON-bestand is beschadigd.") from None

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

def laad_budgetten():
    if not BESTAND_BUDGETTEN.exists():
        return []
    with BESTAND_BUDGETTEN.open("r", encoding="utf-8") as bestand:
        gegevens = json.load(bestand)     
    
    budgetten = []
    for item in gegevens:
                budget = {
            "categorie": item["categorie"],
            "maand": item["maand"],
            "bedrag": Decimal(item["bedrag"])
        }
                budgetten.append(budget)
    return budgetten

def bewaar_budgetten(budgetten):
     gegevens = []
     for budget in budgetten:
          gegevens.append({
            "categorie": budget["categorie"],
            "maand": budget["maand"],
            "bedrag": str(budget["bedrag"])
        })

     with BESTAND_BUDGETTEN.open("w", encoding="utf-8") as bestand:
        json.dump(gegevens, bestand, indent=2, ensure_ascii=False)


    