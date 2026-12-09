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
