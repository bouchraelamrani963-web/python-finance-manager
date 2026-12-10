from storage import laad_transacties, bewaar_transacties, laad_budgetten, bewaar_budgetten
from datetime import datetime, time
from decimal import Decimal, InvalidOperation
from models import Transactie
from budget import voeg_budget_toe

print("PERSONAL FINANCE MANAGER")
print("Welkom bij mijn financieel beheersysteem!")

transacties = laad_transacties()
budgetten = laad_budgetten()
categorieen = ["Salaris", "Boodschappen", "Wonen", "Vervoer", "Verzekeringen", "overige" ]


def toon_menu():

    print("1. Transactie toevoegen")
    print("2. Transactie bekijken / zoeken")
    print("3. Transactie wijzigen of verwijderen")
    print("4. Budget beheren")
    print("5. Maandoverzicht")
    print("0. Afsluiten")

def voeg_transactie_toe(transacties):
    while True:
        soort = input("Inkomsten of uitgave? ").strip().lower()

        if soort in ("inkomsten", "uitgave"):
            break

        print("Ongeldige soort. Kies 'inkomsten' of 'uitgave'.")

    while True:
        datum = input("Datum (yyyy-mm-dd): ")
        try:
            datetime.strptime(datum, "%Y-%m-%d")
            break
        except ValueError:
            print("Ongeldige datum. Gebruik het formaat yyyy-mm-dd.")

    for i, categorie in enumerate(categorieen, start=1):
        print(f"{i}. {categorie}")

    while True:
        try:
            keuze = int(input("Kies een categorie (nummer): "))
            if 1 <= keuze <= len(categorieen):
                categorie = categorieen[keuze - 1]
                break
            else:
                print("Ongeldige keuze. Probeer opnieuw.")
        except ValueError:
            print("Ongeldige invoer. Voer een nummer in.")

    while True:
        omschrijving = input("omschrijving:")
        if omschrijving.strip():
            break
        print("Omschrijving is verplicht.")

    while True:
            bedrag = input("bedrag:")
            try:
                bedrag = Decimal(bedrag)
            except InvalidOperation:
                print("Ongeldig bedrag. Voer een getal in.")
                continue
            if not bedrag.is_finite():
                print("Voer een geldig eindig bedrag in.")
                continue
            if bedrag <= 0:
                print("Bedrag moet groter zijn dan 0.")
                continue
            break

    nieuw_id = 1

    for bestaande_transactie in transacties:
        if bestaande_transactie.id >= nieuw_id:
            nieuw_id = bestaande_transactie.id + 1

    transactie = Transactie(
        id=nieuw_id,
        soort=soort,
        datum=datum,
        categorie=categorie,
        omschrijving=omschrijving,
        bedrag=bedrag
    )

    transacties.append(transactie)
    bewaar_transacties(transacties)
    print("Transactie toegevoegd.")

def toon_transacties(transacties):
    if not transacties:
        print("Geen transacties gevonden.")
        return
    for transactie in transacties:
            object_dict = transactie.naar_dict()
            print(f"transactie: {object_dict['omschrijving']} {object_dict['categorie']}: {object_dict['bedrag']}: {object_dict['datum']}: {object_dict['soort']}: {object_dict['id']}")

def filter_op_soort(transacties, soort):
    gefilterde_transacties = []
    for transactie in transacties:
        if transactie.soort == soort:
            gefilterde_transacties.append(transactie)
    return gefilterde_transacties
def filter_op_maand_en_categorie(transacties, maand, categorie):
    gefilterde_transacties = []

    for transactie in transacties:
        if transactie.datum.startswith(maand) and transactie.categorie == categorie:
            gefilterde_transacties.append(transactie)

    return gefilterde_transacties
def sorteer_transacties(transacties, sorteer_op):
    if sorteer_op == "datum":
        return sorted(transacties, key=lambda transactie: transactie.datum)

    elif sorteer_op == "bedrag":
        return sorted(transacties, key=lambda transactie: transactie.bedrag)

    else:
        print("Ongeldige sorteermethode.")
        return transacties

def wijzig_transactie(transacties):

    if not transacties:
        print("Geen transacties om te wijzigen.")
        return

    toon_transacties(transacties)

    try:
        gezocht_id = int(input("Welk transactie-ID wil je zoeken? "))
    except ValueError:
        print("Ongeldig ID. Voer een nummer in.")
        return

    for transactie in transacties:
        if transactie.id == gezocht_id:
            toon_transacties([transactie])

            keuze = input("Wil je wijzigen (1) of verwijderen (2)? ")

            if keuze == "1":
                while True:
                    print("\nWat wil je wijzigen?")
                    print("1. Omschrijving")
                    print("2. Bedrag")
                    print("3. Datum")
                    print("4. Categorie")
                    print("5. Soort")
                    print("0. Terug")

                    wijzig_keuze = input("Maak een keuze: ")

                    if wijzig_keuze == "0":
                        return

                    elif wijzig_keuze == "1":
                        nieuwe_omschrijving = input("Nieuwe omschrijving: ").strip()

                        if nieuwe_omschrijving:
                            transactie.omschrijving = nieuwe_omschrijving
                            break
                        else:
                            print("Omschrijving is verplicht.")

                    elif wijzig_keuze == "2":
                        while True:
                            invoer = input("Nieuw bedrag: ")

                            try:
                                nieuw_bedrag = Decimal(invoer.replace(",", "."))

                                if not nieuw_bedrag.is_finite() or nieuw_bedrag <= 0:
                                    print("Bedrag moet groter zijn dan 0.")
                                    continue

                                if nieuw_bedrag != nieuw_bedrag.quantize(Decimal("0.01")):
                                    print("Gebruik maximaal twee decimalen.")
                                    continue

                                transactie.bedrag = nieuw_bedrag
                                break

                            except InvalidOperation:
                                print("Ongeldig bedrag. Probeer opnieuw.")

                        break

                    elif wijzig_keuze == "3":
                        while True:
                            nieuwe_datum = input("Nieuwe datum (yyyy-mm-dd): ")

                            try:
                                datetime.strptime(nieuwe_datum, "%Y-%m-%d")
                                transactie.datum = nieuwe_datum
                                break
                            except ValueError:
                                print("Ongeldige datum.")

                        break

                    elif wijzig_keuze == "4":
                        print("Beschikbare categorieën:")

                        for i, categorie in enumerate(categorieen, start=1):
                            print(f"{i}. {categorie}")

                        try:
                            keuze_categorie = int(input("Kies een categorie: "))

                            if 1 <= keuze_categorie <= len(categorieen):
                                transactie.categorie = categorieen[keuze_categorie - 1]
                                break
                            else:
                                print("Ongeldige keuze.")

                        except ValueError:
                            print("Voer een nummer in.")

                    elif wijzig_keuze == "5":
                        nieuwe_soort = input("Inkomsten of uitgave? ").strip().lower()


                        if nieuwe_soort in ("inkomsten", "uitgave"):
                            transactie.soort = nieuwe_soort
                            break
                        else:
                            print("Kies inkomsten of uitgave.")

                    else:
                        print("Ongeldige keuze.")

                bewaar_transacties(transacties)
                print("Transactie gewijzigd.")
                return

            elif keuze == "2":
                transacties.remove(transactie)
                bewaar_transacties(transacties)
                print("Transactie verwijderd.")
                return

            else:
                print("Ongeldige keuze.")
                return

    print("Geen transactie gevonden met dit ID.")
def toon_maandoverzicht(transacties):
    maand = input("Voor welke maand? (YYYY-MM): ").strip()

    try:
        datetime.strptime(maand, "%Y-%m")
    except ValueError:
        print("Ongeldige maand. Gebruik YYYY-MM.")
        return

    maand_transacties = [
        transactie for transactie in transacties
        if transactie.datum.startswith(maand)
    ]

    if not maand_transacties:
        print("Geen transacties gevonden voor deze maand.")
        return

    inkomsten = Decimal("0")
    uitgaven = Decimal("0")

    for transactie in maand_transacties:
        if transactie.soort == "inkomsten":
            inkomsten += transactie.bedrag
        elif transactie.soort == "uitgave":
            uitgaven += transactie.bedrag

    saldo = inkomsten - uitgaven

    print(f"\nMaandoverzicht {maand}")
    print(f"Inkomsten: €{inkomsten:.2f}")
    print(f"Uitgaven: €{uitgaven:.2f}")
    print(f"Saldo: €{saldo:.2f}")

if __name__ == "__main__":
 while True:
    toon_menu()

    keuze = input("Maak een keuze:")
    if keuze == "1":
        voeg_transactie_toe(transacties)

    elif keuze == "2":
        print("1. Alle transacties")
        print("2. Alleen inkomsten")
        print("3. Alleen uitgaven")
        print("4. Sorteren op datum")
        print("5. Sorteren op bedrag")
        filter_keuze = input("Maak een keuze: ").strip()
        if  filter_keuze == "1":
            toon_transacties(transacties)
        elif filter_keuze == "2":
            inkomsten_transacties = [transactie for transactie in transacties if transactie.soort == "inkomsten"]
            toon_transacties(inkomsten_transacties)
        elif filter_keuze == "3":
            uitgaven_transacties = [transactie for transactie in transacties if transactie.soort == "uitgave"]
            toon_transacties(uitgaven_transacties)
        elif filter_keuze == "4":
            gesorteerde_transacties = sorteer_transacties(transacties, "datum")
            toon_transacties(gesorteerde_transacties)

        elif filter_keuze == "5":
            gesorteerde_transacties = sorteer_transacties(transacties, "bedrag")
            toon_transacties(gesorteerde_transacties)
        else:
            print("Ongeldige keuze. Kies een nummer van 1 t/m 5.")

    elif keuze == "3":
        wijzig_transactie(transacties)

    elif keuze == "4":
        categorie = input("Welke categorie? ").strip()
        maand = input("Voor welke maand? (YYYY-MM): ").strip()
        while True:
            invoer = input("Wat is het budgetbedrag?").strip()

            try:
                bedrag = Decimal(invoer.replace(",", "."))
            except InvalidOperation:
                print("Ongeldig bedrag. Voer een getal in.")
                continue

            if not bedrag.is_finite() or bedrag <= 0:
                print("Bedrag moet groter zijn dan 0.")
                continue

            break
        budgetten = voeg_budget_toe(budgetten, categorie, maand, bedrag)
        bewaar_budgetten(budgetten)
        print("Budget toegevoegd.")

    elif keuze == "5":
        toon_maandoverzicht(transacties)

    elif keuze == "0":
        print("Programma afgesloten.")
        break

    else:
        print("Ongeldige keuze. Probeer opnieuw.")
