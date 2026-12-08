from datetime import datetime, time
from decimal import Decimal, InvalidOperation
from models import Transactie

print("PERSONAL FINANCE MANAGER")
print("Welkom bij mijn financieel beheersysteem!")

transacties = []
categorieen = ["Salaris", "Boodschappen", "Wonen", "Vervoer", "Verzekeringen", "overige" ]


def toon_menu():
    
    print("1. Transactie toevoegen")
    print("2. Transactie bekijken / zoeken")
    print("3. Transactie wijzigen of verwijderen")
    print("4. Budget beheren")
    print("5. Maandoverzicht")
    print("0. Afsluiten")

def voeg_transactie_toe(transacties):    
    soort = input("Inkomst of uitgave?").strip().lower()
    if soort not in ("inkomsten", "uitgave"):
        print("ongeldige soort. kies 'inkomsten' of 'uitgave'")
        return
    
    while True:
        datum = input("Datum (yyyy-mm-dd): ")
        try:
            datetime.strptime(datum, "%Y-%m-%d")
            break
        except ValueError:
            print("Ongeldige datum. Gebruik het formaat yyyy-mm-dd.")
            print("Beschikbare categorieën:")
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
        
    transactie = Transactie(id=len(transacties)+1, soort=soort, datum=datum, categorie=categorie, omschrijving=omschrijving, bedrag=bedrag)
    transacties.append(transactie)
    print("Transactie toegevoegd.")

def toon_transacties(transacties):    
    if not transacties:
        print("Geen transacties gevonden.")
        return 
    for transactie in transacties:
            object_dict = transactie.naar_dict()
    print(f"transactie: {object_dict['omschrijving']} {object_dict['categorie']}: {object_dict['bedrag']}: {object_dict['datum']}: {object_dict['soort']}: {object_dict['id']}")


def wijzig_transactie(transacties):
    if not transacties:
        print("Geen transacties om te wijzigen.")
        return

    toon_transacties(transacties)

    gezocht_id = int(input("Welk transactie-ID wil je zoeken?"))

    for transactie in transacties:
        if transactie.id == gezocht_id:
            toon_transacties([transactie])
            keuze = input("Wil je wijzigen (1) of verwijderen (2)?")

            if keuze == "1":
                nieuwe_omschrijving = input("Nieuwe omschrijving: ").strip()
                if nieuwe_omschrijving:
                    transactie.omschrijving = nieuwe_omschrijving
                    print("Transactie gewijzigd.")
                else:
                    print("Omschrijving is verplicht.")

            elif keuze == "2":
                transacties.remove(transactie)
                print("Transactie verwijderd.")

            else:
                print("Ongeldige keuze.")

            return

    print("Geen transactie gevonden met dit ID.")


while True:
    toon_menu()
    keuze = input("Maak een keuze:")

    if keuze == "1":
        voeg_transactie_toe(transacties)

    elif keuze == "2":
        toon_transacties(transacties)

    elif keuze == "3":
        wijzig_transactie(transacties)

    elif keuze == "4":
        print("Je hebt gekozen voor budget beheren.")

    elif keuze == "5":
        print("Je hebt gekozen voor maandoverzicht.")

    elif keuze == "0":
        print("Programma afgesloten.")
        break

    else:
        print("Ongeldige keuze. Probeer opnieuw.")
