# Planificación multiobjetivo de rutas de drones

Actividad 2 — Diseño avanzado de algoritmos, UNIPRO.

## Modelo
Grafo dirigido de visibilidad con distancia euclídea, riesgo (longitud dentro de zonas sensibles circulares multiplicada por su peso) y consumo proporcional a distancia. Se prohíbe tocar o cruzar polígonos restringidos. El hub solo aparece al inicio y al final; cada entrega se visita una vez. Estaciones y auxiliares pueden repetirse. Cada llegada a una estación recarga completamente. Se minimizan distancia, riesgo y número de recargas mediante dominancia de Pareto.

## Estructura
- `common/`: geometría, grafo, modelo, evaluación, Pareto y métricas.
- `exact_bb/`: búsqueda con ramificación y poda (A).
- `geo_heuristic/`: Dijkstra y construcción voraz (B).
- `metaheuristic/`: recocido simulado sobre órdenes de entrega (C).
- `instances/`: cuatro datasets JSON reproducibles.
- `tests/`: pruebas automáticas.
- `main.py`: experimentos; `graficas.py`: visualización; `generate_instances.py`: generación de datasets.

## Requisitos y ejecución
Python 3.10 o posterior (biblioteca estándar); matplotlib solo para gráficas. Desde la carpeta del proyecto:

```bash
python3 -m unittest discover -s tests -v
python3 main.py instances/N25.json --replicas 1 --limite 1000 --iteraciones 10 --salida prueba
```

La segunda orden es una calibración, no un resultado definitivo. Para reproducir el experimento definitivo sin sobrescribir los resultados originales, ejecutar:

```bash
python3 main.py --replicas 5 --limite 10000 --iteraciones 100 --semilla 42 --salida reproduccion
```

Los parámetros definitivos son 10 000 estados para A y 100 iteraciones por perfil de pesos para C, constantes entre tamaños. `make run` equivale a `python3 main.py` con los valores por defecto; `make test` y `make smoke` son alternativas opcionales. No mezclar resultados de calibración con los definitivos. Usar una carpeta de salida nueva para cada ejecución.

Para generar las gráficas desde el resumen experimental incluido, sin repetir los experimentos, instalar Matplotlib si no está disponible:

```bash
python3 -m venv .venv
.venv/bin/python -m pip install matplotlib
.venv/bin/python graficas.py resultados
```

Si Matplotlib ya está instalado en el intérprete activo, ejecutar `python graficas.py resultados`. Para visualizar una nueva ejecución, utilizar `python graficas.py reproduccion`. Las imágenes se guardan en la carpeta indicada.

## Instancias
`python3 generate_instances.py` regenera los JSON con semilla 42. Contienen hub, destinos, estaciones, auxiliares, coordenadas, polígonos, zonas sensibles, batería y consumo. Los cuatro tamaños son 10, 15, 20 y 25 entregas, con tres estaciones y tres polígonos. Los destinos se agrupan cerca de estaciones y se comprueba una ruta testigo; no se garantiza representatividad de otros mapas.

## Resultados y reproducibilidad
- `replicas.csv`: CPU, pico de memoria Python en bytes, semilla, número de soluciones, estado de búsqueda, hipervolumen, diversidad, escalas y referencia.
- `resumen.csv`: medias y desviaciones estándar muestrales por instancia y algoritmo (la memoria corresponde a una única medición); `completas` solo tiene significado para A.
- `pareto.csv`: rutas y objetivos por réplica (se genera si hay soluciones).
- `entorno.json`: versión de Python, plataforma y parámetros.
- `cpu_s.png`, `hipervolumen.png`, `diversidad.png`: gráficas generadas desde el resumen.

Por cada combinación de instancia y algoritmo se realizan cinco ejecuciones para medir el tiempo de CPU y una adicional para medir el pico de memoria, con la misma semilla que la primera réplica temporal. En total: 60 ejecuciones de tiempo y 12 de memoria (72 ejecuciones). Se comprueba que la ejecución adicional reproduce las soluciones de la primera réplica y se verifica la factibilidad de las rutas. No se calcula desviación estándar de memoria porque solo hay una medición por combinación. El grafo y las métricas se calculan fuera de la medición. La memoria no representa la RAM total. B y A son deterministas; C utiliza semillas 42–46. La referencia de hipervolumen es común dentro de cada instancia, no entre tamaños. Frente vacío: hipervolumen cero; diversidad cero para menos de dos soluciones distintas. No confundir ausencia de solución encontrada con inviabilidad.

## Limitaciones
A solo certifica la frontera del grafo discreto si agota la búsqueda; el límite puede detenerlo sin soluciones. B y C consideran un conjunto limitado de caminos y no garantizan optimalidad ni factibilidad en todas las instancias. C archiva candidatos factibles incluso si no los acepta como estado actual. No se modelan recargas parciales, tiempos de carga ni consumo variable. Se utiliza coma flotante.

## Estado
Experimento definitivo realizado en Steam Deck, Linux x86_64, Python 3.14.6. Los resultados definitivos se encuentran en `resultados/`. A alcanzó el límite de búsqueda en los cuatro tamaños, por lo que sus frentes no están certificados como óptimos. Los tiempos pueden variar según el equipo.

## Tabla de resultados

Ejecutar `python3 tablas.py resultados` para generar la tabla Markdown a partir de las mediciones.
