"""
Test - Ejercicio 2: Facturas mayores a $10 (WHERE)
Verifica que query-02.sql filtre correctamente la tabla Invoice.
"""
import unittest
import sqlite3
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DB_PATH = os.path.join(BASE_DIR, 'db.sqlite')
SQL_PATH = os.path.join(BASE_DIR, 'queries', 'query-02.sql')


class TestQuery02Facturas(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        with open(SQL_PATH, encoding='utf-8') as f:
            cls.sql = f.read()
        cls.conn = sqlite3.connect(DB_PATH)
        cls.conn.row_factory = sqlite3.Row
        cur = cls.conn.cursor()
        cur.execute(cls.sql)
        cls.rows = cur.fetchall()

    @classmethod
    def tearDownClass(cls):
        cls.conn.close()

    def test_numero_de_filas(self):
        self.assertEqual(
            len(self.rows), 64,
            "La consulta debe retornar exactamente 64 facturas con Total > 10."
        )

    def test_columna_invoiceid(self):
        self.assertIn(
            'InvoiceId', self.rows[0].keys(),
            "El resultado debe incluir la columna InvoiceId."
        )

    def test_columna_invoicedate(self):
        self.assertIn(
            'InvoiceDate', self.rows[0].keys(),
            "El resultado debe incluir la columna InvoiceDate."
        )

    def test_columna_billingcountry(self):
        self.assertIn(
            'BillingCountry', self.rows[0].keys(),
            "El resultado debe incluir la columna BillingCountry."
        )

    def test_columna_total(self):
        self.assertIn(
            'Total', self.rows[0].keys(),
            "El resultado debe incluir la columna Total."
        )

    def test_todos_los_totales_son_mayores_a_10(self):
        for row in self.rows:
            self.assertGreater(
                row['Total'], 10,
                f"Todas las facturas deben tener Total > 10, pero se encontró Total = {row['Total']}."
            )


if __name__ == '__main__':
    unittest.main()
