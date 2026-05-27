"""
Test - Ejercicio 1: Listar todos los clientes (SELECT)
Verifica que query-01.sql retorne los datos correctos de la tabla Customer.
"""
import unittest
import sqlite3
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DB_PATH = os.path.join(BASE_DIR, 'db.sqlite')
SQL_PATH = os.path.join(BASE_DIR, 'queries', 'query-01.sql')


class TestQuery01Clientes(unittest.TestCase):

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
            len(self.rows), 59,
            "La consulta debe retornar exactamente 59 clientes."
        )

    def test_exactamente_tres_columnas(self):
        self.assertEqual(
            len(self.rows[0].keys()), 3,
            "La consulta debe retornar exactamente 3 columnas: FirstName, LastName, Email."
        )

    def test_columna_firstname(self):
        self.assertIn(
            'FirstName', self.rows[0].keys(),
            "El resultado debe incluir la columna FirstName."
        )

    def test_columna_lastname(self):
        self.assertIn(
            'LastName', self.rows[0].keys(),
            "El resultado debe incluir la columna LastName."
        )

    def test_columna_email(self):
        self.assertIn(
            'Email', self.rows[0].keys(),
            "El resultado debe incluir la columna Email."
        )

    def test_emails_no_vacios(self):
        emails = [row['Email'] for row in self.rows if row['Email']]
        self.assertGreater(
            len(emails), 0,
            "Los clientes deben tener correos electrónicos."
        )


if __name__ == '__main__':
    unittest.main()
