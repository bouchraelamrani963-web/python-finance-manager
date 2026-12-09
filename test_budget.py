from decimal import Decimal
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch
from storage import bewaar_budgetten, laad_budgetten
from unittest import TestCase
from budget import voeg_budget_toe


class TestBudget(TestCase):
    def test_budget_toevoegen(self):
        budgetten = []   
        resultaat = voeg_budget_toe(budgetten, "Boodschappen", "2026-12", 500)
        self.assertEqual(resultaat, [
    {
        "categorie": "Boodschappen",
        "maand": "2026-12",
        "bedrag": 500
    }
])
    def test_budget_opslaan_en_laden(self):
        with TemporaryDirectory() as tijdelijke_map:
         bestand = Path(tijdelijke_map) / "budgetten_test.json"
         with patch("storage.BESTAND_BUDGETTEN", bestand):
            budgetten = [
                {
                    "categorie": "Boodschappen",
                    "maand": "2026-12",
                    "bedrag": Decimal("500")
                }
        ]                  
            bewaar_budgetten(budgetten)
            opgeslagen_budgetten = laad_budgetten()
            self.assertEqual(opgeslagen_budgetten, budgetten)  