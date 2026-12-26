"""Analiza preguntas de un CSV y exporta frecuencias sin servicios externos."""
import argparse
import csv
import json
import re
import unicodedata
from collections import Counter
from pathlib import Path


def normalizar(texto):
    base = unicodedata.normalize("NFKD", texto.casefold())
    sin_acentos = "".join(c for c in base if not unicodedata.combining(c))
    return " ".join(re.findall(r"\w+", sin_acentos))


def leer_preguntas(ruta):
    with Path(ruta).open(encoding="utf-8-sig", newline="") as archivo:
        lector = csv.DictReader(archivo)
        if not lector.fieldnames or "pregunta" not in lector.fieldnames:
            raise ValueError("El CSV debe incluir una columna llamada pregunta.")
        return [fila.get("pregunta") or "" for fila in lector]


def analizar(preguntas, minimo=2):
    if minimo < 1:
        raise ValueError("El mínimo debe ser mayor o igual a 1.")
    conteo = Counter(normalizar(p) for p in preguntas)
    conteo.pop("", None)
    ordenadas = sorted(conteo.items(), key=lambda par: (-par[1], par[0]))
    return [
        {"pregunta": pregunta, "veces": veces, "estado": "por revisar"}
        for pregunta, veces in ordenadas
        if veces >= minimo
    ]


def exportar(resultados, carpeta):
    carpeta = Path(carpeta)
    carpeta.mkdir(parents=True, exist_ok=True)
    with (carpeta / "frecuentes.csv").open("w", encoding="utf-8", newline="") as archivo:
        escritor = csv.DictWriter(archivo, fieldnames=["pregunta", "veces", "estado"])
        escritor.writeheader()
        escritor.writerows(resultados)
    with (carpeta / "frecuentes.json").open("w", encoding="utf-8") as archivo:
        json.dump(resultados, archivo, ensure_ascii=False, indent=2)
        archivo.write("\n")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--entrada", required=True, type=Path, help="CSV con columna pregunta")
    parser.add_argument("--salida", type=Path, default=Path("salida"), help="Carpeta de reportes")
    parser.add_argument("--minimo", type=int, default=2, help="Frecuencia mínima (predeterminado 2)")
    args = parser.parse_args()
    try:
        destinos = [args.salida / "frecuentes.csv", args.salida / "frecuentes.json"]
        if any(args.entrada.resolve() == destino.resolve() for destino in destinos):
            raise ValueError("La entrada no puede ser uno de los archivos de salida.")
        resultados = analizar(leer_preguntas(args.entrada), args.minimo)
        exportar(resultados, args.salida)
    except (OSError, ValueError, csv.Error, UnicodeError) as error:
        parser.exit(1, f"Error: {error}\n")
    print(f"Grupos encontrados: {len(resultados)}. Reportes en {args.salida}")


if __name__ == "__main__":
    main()
