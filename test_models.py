from decimal import Decimal
from unittest import TestCase

from models import Transactie


class TestTransactie(TestCase):

    def test_naar_dict(self):
        transactie = Transactie(id = 1, soort="Uitgave", datum="2026-12-06", categorie="Boodschappen", omschrijving="Supermarkt", bedrag="12.50")
        result = transactie.naar_dict()
        expected = {
            "id": 1,
            "soort": "Uitgave",
            "datum": "2026-12-06",
            "categorie": "Boodschappen",
            "omschrijving": "Supermarkt",
            "bedrag": "12.50"
        }
        self.assertEqual(result, expected)

class TestTransactieBedrag(TestCase):
    def test_bedrag_is_decimal(self):
        transactie = Transactie(id=1, soort="uitgave", datum="2026-12-06", categorie="Boodschappen", omschrijving="Supermarkt", bedrag="12.50")
        self.assertIsInstance(transactie.bedrag, Decimal)
        self.assertEqual(transactie.bedrag, Decimal("12.50"))
