import csv
import json
import tempfile
import unittest
from pathlib import Path

from faq_analyzer import analizar, exportar, leer_preguntas, normalizar


class AnalizadorTest(unittest.TestCase):
    def test_normaliza_acentos_y_puntuacion(self):
        self.assertEqual(normalizar("¿Cuál es el HORARIO?"), "cual es el horario")

    def test_agrupa_y_ordena(self):
        grupos = analizar(["¿Hay envíos?", "Hay envios", "Horario", "¿Hay envíos?", ""], 2)
        self.assertEqual(grupos, [{"pregunta": "hay envios", "veces": 3, "estado": "por revisar"}])

    def test_empates_orden_alfabetico(self):
        self.assertEqual([r["pregunta"] for r in analizar(["b", "a"], 1)], ["a", "b"])

    def test_minimo_invalido(self):
        with self.assertRaises(ValueError):
            analizar(["hola"], 0)

    def test_csv_y_exportacion(self):
        with tempfile.TemporaryDirectory() as tmp:
            carpeta = Path(tmp)
            entrada = carpeta / "entrada.csv"
            entrada.write_text("\ufeffpregunta\n¿Hay envíos?\nHay envios\n", encoding="utf-8")
            resultados = analizar(leer_preguntas(entrada))
            exportar(resultados, carpeta / "salida")
            self.assertEqual(json.loads((carpeta / "salida/frecuentes.json").read_text(encoding="utf-8")), resultados)
            with (carpeta / "salida/frecuentes.csv").open(encoding="utf-8", newline="") as archivo:
                filas = list(csv.DictReader(archivo))
            self.assertEqual(filas[0]["veces"], "2")

    def test_columna_obligatoria(self):
        with tempfile.TemporaryDirectory() as tmp:
            ruta = Path(tmp) / "entrada.csv"
            ruta.write_text("texto\nhola\n", encoding="utf-8")
            with self.assertRaises(ValueError):
                leer_preguntas(ruta)


if __name__ == "__main__":
    unittest.main()
