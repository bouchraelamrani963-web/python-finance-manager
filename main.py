print("PERSONAL FINANCE MANAGER")
print("Welkom bij mijn financieel beheersysteem!")


def toon_menu():
    
    print("1. Transactie toevoegen")
    print("2. Transacties bekijken / zoeken")
    print("3. Transactie wijzigen of verwijderen")
    print("4. Budget beheren")
    print("5. Maandoverzicht")
    print("0. Afsluiten")
while True:
    toon_menu()   

    keuze = input("Maak een keuze:")
    if keuze == "1":
        print("Je hebt gekozen voor transactie toevoegen.")
    elif keuze == "2":
        print("je hebt gekoze voor transacties bekijken / zoeken.")
    elif keuze == "3":
        print("Je hebt gekozen voor transactie wijzigen of verwijderen.")
    elif keuze == "4":
        print("Je hebt gekozen voor budget beheren.")
    elif keuze == "5":
            print("Je hebt gekozen voor maandoverzicht.")        
    elif keuze == "0":
        print("Programma afgesloten.")
        break
    else: 
         print("Ongeldige keuze. Probeer opnieuw.")
         