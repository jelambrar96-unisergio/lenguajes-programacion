"""
Test - Ejercicio Bonus: Pistas con nombre de álbum (JOIN)
Verifica que query-bonus.sql una correctamente Track con Album.
"""
import unittest
import sqlite3
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DB_PATH = os.path.join(BASE_DIR, 'db.sqlite')
SQL_PATH = os.path.join(BASE_DIR, 'queries', 'query-bonus.sql')


class TestQueryBonusJoin(unittest.TestCase):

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
            len(self.rows), 3503,
            "La consulta debe retornar 3503 filas (todas las pistas con su álbum)."
        )

    def test_exactamente_dos_columnas(self):
        self.assertEqual(
            len(self.rows[0].keys()), 2,
            "La consulta debe retornar exactamente 2 columnas: 'pista' y 'album'."
        )

    def test_columna_pista(self):
        self.assertIn(
            'pista', self.rows[0].keys(),
            "La columna del nombre de pista debe tener el alias 'pista'."
        )

    def test_columna_album(self):
        self.assertIn(
            'album', self.rows[0].keys(),
            "La columna del título de álbum debe tener el alias 'album'."
        )

    def test_orden_por_album(self):
        albumes = [row['album'] for row in self.rows]
        self.assertEqual(
            albumes, sorted(albumes),
            "Los resultados deben estar ordenados por título de álbum (a.Title ASC)."
        )

    def test_primera_fila(self):
        self.assertEqual(
            self.rows[0]['pista'], 'Blackened',
            "La primera pista ordenada por álbum debe ser 'Blackened' del álbum '...And Justice For All'."
        )

    def test_primer_album(self):
        self.assertEqual(
            self.rows[0]['album'], '...And Justice For All',
            "El primer álbum en orden alfabético debe ser '...And Justice For All'."
        )


if __name__ == '__main__':
    unittest.main()
