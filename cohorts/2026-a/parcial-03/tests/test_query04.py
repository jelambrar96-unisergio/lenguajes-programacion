"""
Test - Ejercicio 4: Suma total de ventas (SUM / GROUP BY)
Verifica que query-04.sql calcule correctamente el total de ingresos de Invoice.
"""
import unittest
import sqlite3
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DB_PATH = os.path.join(BASE_DIR, 'db.sqlite')
SQL_PATH = os.path.join(BASE_DIR, 'queries', 'query-04.sql')


class TestQuery04SumVentas(unittest.TestCase):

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

    def test_una_sola_fila(self):
        self.assertEqual(
            len(self.rows), 1,
            "La consulta debe retornar exactamente 1 fila con el total de ingresos."
        )

    def test_valor_total_correcto(self):
        valor = self.rows[0][0]
        self.assertAlmostEqual(
            valor, 2328.6, places=2,
            msg="La suma total de todas las facturas debe ser aproximadamente 2328.60."
        )

    def test_alias_ingresos_totales(self):
        self.assertIn(
            'ingresos_totales', self.rows[0].keys(),
            "La columna resultado debe tener el alias 'ingresos_totales'."
        )


if __name__ == '__main__':
    unittest.main()
