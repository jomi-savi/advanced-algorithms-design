# Actividad 1 — Subsecuencia común más larga (LCS)

Python 3.8 o posterior. Sin dependencias externas.

Ejecutar `python3 main.py` desde esta carpeta. Opcionalmente, `python3 main.py --max-n 2000` limita el tamaño máximo para una prueba preliminar.

Se validan los tres algoritmos con 961 parejas exhaustivas y casos adicionales. Se generan once parejas de cadenas de ADN (semilla 42), hasta 10.000 caracteres, y diez parejas de casos extremos (cadenas idénticas y disjuntas, tamaños 4 a 12). A se omite para tamaños superiores a 12 por su coste exponencial. Se comprueba la validez de las subsecuencias y la coincidencia de longitudes entre algoritmos; los casos extremos tienen longitud óptima conocida.

CPU: media de cinco ejecuciones sin trazado. Memoria: pico de asignaciones Python mediante tracemalloc en una ejecución separada; no equivale a RSS total. Los CSV se actualizan tras cada pareja completada. Una nueva ejecución sustituye los resultados anteriores; conservar una copia si se desea compararlos. Los tamaños grandes pueden consumir varios GB de RAM y tardar varios minutos.
