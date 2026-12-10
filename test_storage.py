from decimal import Decimal
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest import TestCase
from unittest.mock import patch

import storage
from models import Transactie



class TestTransactieOpslag(TestCase):

    def test_transacties_opslaan_en_laden(self):
        with TemporaryDirectory() as tijdelijke_map:
            bestand = Path(tijdelijke_map) / "transacties_test.json"

            with patch("storage.BESTAND", bestand):
                transacties = [
                    Transactie(
                        id=1,
                        soort="uitgave",
                        datum="2026-12-06",
                        categorie="Boodschappen",
                        omschrijving="Supermarkt",
                        bedrag=Decimal("12.50")
                    )
                ]

                storage.bewaar_transacties(transacties)
                geladen = storage.laad_transacties()

                self.assertEqual(len(geladen), 1)
                self.assertEqual(
                    geladen[0].naar_dict(),
                    transacties[0].naar_dict()
                )

    def test_laden_zonder_bestand(self):
        with TemporaryDirectory() as tijdelijke_map:
            bestand = Path(tijdelijke_map) / "ontbreekt.json"

            with patch("storage.BESTAND", bestand):
                resultaat = storage.laad_transacties()

                self.assertEqual(resultaat, [])
    def test_beschadigd_json_bestand(self):
        with TemporaryDirectory() as tijdelijke_map:
            bestand = Path(tijdelijke_map) / "transacties_test.json"
            bestand.write_text("dit is geen geldige JSON", encoding="utf-8")

            with patch("storage.BESTAND", bestand):
                with self.assertRaisesRegex(SystemExit, "Het JSON-bestand is beschadigd."):
                    storage.laad_transacties()

            self.assertEqual(
                bestand.read_text(encoding="utf-8"),
                "dit is geen geldige JSON"
            )