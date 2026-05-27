"""
Test - Ejercicio 3: Top 10 pistas más largas (ORDER BY / LIMIT)
Verifica que query-03.sql retorne las 10 pistas de mayor duración en orden descendente.
"""
import unittest
import sqlite3
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DB_PATH = os.path.join(BASE_DIR, 'db.sqlite')
SQL_PATH = os.path.join(BASE_DIR, 'queries', 'query-03.sql')


class TestQuery03Top10Pistas(unittest.TestCase):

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

    def test_exactamente_10_filas(self):
        self.assertEqual(
            len(self.rows), 10,
            "La consulta debe retornar exactamente 10 pistas."
        )

    def test_columna_name(self):
        self.assertIn(
            'Name', self.rows[0].keys(),
            "El resultado debe incluir la columna Name."
        )

    def test_columna_milliseconds(self):
        self.assertIn(
            'Milliseconds', self.rows[0].keys(),
            "El resultado debe incluir la columna Milliseconds."
        )

    def test_primera_pista_es_la_mas_larga(self):
        self.assertEqual(
            self.rows[0]['Name'], 'Occupation / Precipice',
            "La primera pista debe ser 'Occupation / Precipice' (la más larga con 5286953 ms)."
        )

    def test_duracion_primera_pista(self):
        self.assertEqual(
            self.rows[0]['Milliseconds'], 5286953,
            "La pista más larga debe tener una duración de 5286953 milisegundos."
        )

    def test_orden_descendente(self):
        duraciones = [row['Milliseconds'] for row in self.rows]
        self.assertEqual(
            duraciones, sorted(duraciones, reverse=True),
            "Las pistas deben estar ordenadas de mayor a menor duración (ORDER BY Milliseconds DESC)."
        )

    def test_ultima_pista(self):
        self.assertEqual(
            self.rows[9]['Name'], 'Fire In Space',
            "La décima pista debe ser 'Fire In Space' con 2926593 ms."
        )


if __name__ == '__main__':
    unittest.main()
