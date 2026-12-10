# python-finance-manager
Personal Finance Manager - Python eindopdracht Bee

## Beschrijving

Personal Finance Manager is een Python-terminalapplicatie waarmee gebruikers hun inkomsten en uitgaven kunnen beheren.

Het programma biedt mogelijkheden om transacties toe te voegen, te zoeken, te wijzigen en te verwijderen. Daarnaast kunnen gebruikers budgetten beheren en maandoverzichten bekijken.

De gegevens worden opgeslagen in JSON-bestanden, zodat ze bewaard blijven wanneer het programma wordt afgesloten.

## Functionaliteiten

- Inkomsten en uitgaven toevoegen.
- Transacties bekijken en zoeken op ID.
- Transacties wijzigen en verwijderen.
- Transacties filteren op inkomsten en uitgaven.
- Budgetten per categorie en maand beheren.
- Maandoverzichten bekijken.
- Gegevens automatisch opslaan en laden via JSON.
- Bedragen nauwkeurig verwerken met Decimal.

## Bestandsstructuur

Het project is verdeeld over meerdere Python-bestanden:

- `main.py` – Het hoofdprogramma en het gebruikersmenu.
- `models.py` – Bevat de klasse Transactie.
- `budget.py` – Beheert de budgetten.
- `storage.py` – Verzorgt het opslaan en laden van gegevens.
- `test_models.py` – Bevat automatische tests voor transacties.
- `test_budget.py` – Bevat automatische tests voor budgetten.
- `transacties.json` – Slaat transacties op.
- `budgetten.json` – Slaat budgetten op.

Door de code te verdelen over meerdere modules blijft het project overzichtelijk en makkelijker te onderhouden.

## Installatie en starten

### Benodigdheden
- Python 3
- Visual Studio Code (optioneel)

### Applicatie starten

1. Open de projectmap in VS Code.
2. Open de terminal.
3. Voer het volgende commando uit:

   py main.py

Het hoofdmenu verschijnt in de terminal.

## Tests uitvoeren

De automatische tests worden uitgevoerd met Python unittest.

Gebruik het volgende commando in de terminal:

py -m unittest -v

Dit voert de beschikbare tests uit en toont per test of deze geslaagd is.

test_main.py – Bevat automatische tests voor filters, sorteren en het maandoverzicht.
test_storage.py – Bevat automatische tests voor het opslaan en laden van transacties.