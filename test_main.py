from unittest.mock import patch
from contextlib import redirect_stdout
from io import StringIO
from main import toon_maandoverzicht
from unittest import TestCase
from models import Transactie
from main import filter_op_soort
from main import filter_op_soort, filter_op_maand_en_categorie
from main import sorteer_transacties

class TestFilterOpSoort(TestCase):
    def test_filter_inkomsten(self):
        transacties = [
            Transactie(1, "inkomsten", "2026-12-01", "Salaris", "Salaris", "2500"),
            Transactie(2, "uitgave", "2026-12-02", "Wonen", "Huur", "900"),
            Transactie(3, "inkomsten", "2026-12-03", "overige", "Overig", "100")
        ]

        resultaat = filter_op_soort(transacties, "inkomsten")

        self.assertEqual(len(resultaat), 2)

    def test_sorteren_op_datum(self):
        transacties = [
            Transactie(1, "uitgave", "2026-12-07", "Boodschappen", "Supermarkt", "12.50"),
            Transactie(2, "uitgave", "2026-12-05", "Wonen", "Huur", "900"),
            Transactie(3, "uitgave", "2026-12-06", "Vervoer", "Bus", "3.00")
        ]

        resultaat = sorteer_transacties(transacties, "datum")

        self.assertEqual([t.id for t in resultaat], [2, 3, 1])

    def test_sorteren_op_bedrag(self):
        transacties = [
            Transactie(1, "uitgave", "2026-12-07", "Boodschappen", "Supermarkt", "12.50"),
            Transactie(2, "uitgave", "2026-12-05", "Wonen", "Huur", "900"),
            Transactie(3, "uitgave", "2026-12-06", "Vervoer", "Bus", "3.00")
        ]

        resultaat = sorteer_transacties(transacties, "bedrag")

        self.assertEqual([t.id for t in resultaat], [3, 1, 2])

    def test_filter_maand_en_categorie(self):
        transacties = [
            Transactie(1, "uitgave", "2026-12-06", "Boodschappen", "Supermarkt", "12.50"),
            Transactie(2, "uitgave", "2026-11-06", "Boodschappen", "Supermarkt", "15.00"),
            Transactie(3, "uitgave", "2026-12-07", "Vervoer", "Bus", "3.00")
    ]

        resultaat = filter_op_maand_en_categorie(
        transacties, "2026-12", "Boodschappen"
    )

        self.assertEqual(len(resultaat), 1)
        self.assertEqual(resultaat[0].id, 1)    

    def test_filter_uitgaven(self):
        transacties = [
            Transactie(1, "inkomsten", "2026-12-01", "Salaris", "Salaris", "2500"),
            Transactie(2, "uitgave", "2026-12-02", "Wonen", "Huur", "900")
        ]

        resultaat = filter_op_soort(transacties, "uitgave")

        self.assertEqual(len(resultaat), 1)
        self.assertEqual(resultaat[0].soort, "uitgave")

    def test_filter_geen_resultaten(self):
        transacties = [
            Transactie(1, "inkomsten", "2026-12-01", "Salaris", "Salaris", "2500")
        ]

        resultaat = filter_op_soort(transacties, "uitgave")

        self.assertEqual(resultaat, [])

class TestMaandoverzicht(TestCase):

    def test_berekening_maandsaldo(self):
        transacties = [
            Transactie(1, "inkomsten", "2026-12-01", "Salaris", "Salaris", "1000.10"),
            Transactie(2, "uitgave", "2026-12-02", "Boodschappen", "Boodschappen", "25.35")
        ]

        uitvoer = StringIO()

        with patch("builtins.input", return_value="2026-12"):
            with redirect_stdout(uitvoer):
                toon_maandoverzicht(transacties)

        self.assertIn("Saldo: €974.75", uitvoer.getvalue())
    
    def test_ongeldige_maand(self):
        uitvoer = StringIO()

        with patch("builtins.input", return_value="2026-13"):
            with redirect_stdout(uitvoer):
                toon_maandoverzicht([])

        self.assertIn("Ongeldige maand", uitvoer.getvalue())        