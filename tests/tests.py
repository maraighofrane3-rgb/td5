import unittest
from datetime import date

from stock import Stock


class TestStock(unittest.TestCase):
    def setUp(self):
        self.stock = Stock(1, 20, date(2024, 1, 1))

    def test_mettre_a_jour_quantite_normale(self):
        self.stock.mettre_a_jour_quantite(15)

        self.assertEqual(self.stock.quantite, 15)

    def test_mettre_a_jour_quantite_negative_leve_value_error(self):
        with self.assertRaises(ValueError):
            self.stock.mettre_a_jour_quantite(-1)

        self.assertEqual(self.stock.quantite, 20)

    def test_alerter_stock_faible_quand_quantite_inferieure_ou_egale_a_10(self):
        for quantite in (10, 5, 0):
            with self.subTest(quantite=quantite):
                self.stock.mettre_a_jour_quantite(quantite)
                self.assertTrue(self.stock.alerter_stock_faible())

    def test_ne_pas_alerter_quand_quantite_superieure_a_10(self):
        self.stock.mettre_a_jour_quantite(11)

        self.assertFalse(self.stock.alerter_stock_faible())


if __name__ == "__main__":
    unittest.main()