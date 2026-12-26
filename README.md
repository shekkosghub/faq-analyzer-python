# FAQ Analyzer Python

Analiza consultas de clientes desde un CSV y genera un reporte de preguntas frecuentes para revisión. Complementa el artículo «Tu negocio responde las mismas preguntas todos los días: cómo automatizarlas con IA» de elblogdeia.blog.

El proyecto funciona con Python y su biblioteca estándar. No requiere claves API ni servicios externos.

## Requisitos

Python 3.10 o superior.

## Inicio rápido

```bash
git clone https://github.com/shekkosghub/faq-analyzer-python.git
cd faq-analyzer-python
python faq_analyzer.py --entrada datos/consultas.csv --salida salida --minimo 2
```

En algunos sistemas el comando es `python3` en lugar de `python`.

Se generan `salida/frecuentes.csv` y `salida/frecuentes.json`. Cada fila contiene la pregunta normalizada, su frecuencia y el estado `por revisar`. Los archivos de salida existentes se sobrescriben al ejecutar de nuevo.

## Usa tus consultas

Prepara un CSV UTF-8 con una columna llamada `pregunta`. Puedes incluir otras columnas, que el analizador ignora.

```csv
pregunta
¿Cuál es el horario?
Cual es el horario
¿Hay envíos?
¿Hay envíos?
```

```bash
python faq_analyzer.py --entrada mis_consultas.csv --salida mi_reporte --minimo 2
```

El mínimo filtra grupos por número de apariciones. Usa `--minimo 1` para incluir consultas únicas.

## Cómo funciona

El analizador normaliza mayúsculas, tildes y puntuación, cuenta las preguntas y ordena los grupos por frecuencia. Las preguntas vacías se omiten. El resultado sirve como lista de trabajo para que una persona revise las respuestas y sus excepciones.

La agrupación es textual. «¿Cuál es el horario?» y «Cual es el horario» coinciden. «¿A qué hora abren?» queda en otro grupo. Para agrupar paráfrasis necesitarías incorporar búsqueda semántica u otro método.

## Pruebas

```bash
python -m unittest discover -s tests -v
```

## Datos y privacidad

Los datos incluidos son ficticios. Usa únicamente mensajes que tengas autorización para analizar y elimina datos personales innecesarios antes de preparar el CSV. Los reportes contienen el texto normalizado y pueden conservar información sensible.

## Licencia

MIT. Consulta [LICENSE](LICENSE).
