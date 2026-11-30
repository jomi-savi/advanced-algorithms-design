"""
Implementación de tres variantes algorítmicas para el problema de la
Subsecuencia Común Más Larga (LCS):
  - Versión A: Recursiva directa sin memorización.
  - Versión B: Estrategia Divide y Vencerás de Hirschberg (espacio lineal).
  - Versión C: Programación Dinámica tabular bottom-up.
"""

from typing import List


def lcs_recursiva(x: str, y: str) -> str:
    """
    Versión A: Recursiva directa sin memorización.
    Complejidad temporal: O(2^(n+m)) en el peor caso.
    Complejidad espacial: O((n+m)*min(n,m)+n+m), cota superior con resultados parciales.
    """
    def _rec(i: int, j: int) -> str:
        if i == 0 or j == 0:
            return ""
        if x[i - 1] == y[j - 1]:
            return _rec(i - 1, j - 1) + x[i - 1]
        izq = _rec(i - 1, j)
        der = _rec(i, j - 1)
        return izq if len(izq) >= len(der) else der

    return _rec(len(x), len(y))


def _fila(x, y, a, b, c, d, inverso=False):
    """Última fila de LCS sobre intervalos, sin copiar cadenas."""
    m = d - c
    prev = [0] * (m + 1)
    curr = [0] * (m + 1)
    indices = range(b - 1, a - 1, -1) if inverso else range(a, b)
    for i in indices:
        for j in range(1, m + 1):
            q = d - j if inverso else c + j - 1
            curr[j] = prev[j - 1] + 1 if x[i] == y[q] else max(prev[j], curr[j - 1])
        prev, curr = curr, prev
    return prev


def lcs_hirschberg(x: str, y: str) -> str:
    """Hirschberg: O(n*m) tiempo; O(min(n,m)+log(max(n,m))) espacio."""
    if len(x) < len(y):
        x, y = y, x
    resultado = []

    def resolver(a, b, c, d):
        if a == b or c == d:
            return
        if b - a == 1:
            if any(x[a] == y[j] for j in range(c, d)):
                resultado.append(x[a])
            return
        if d - c == 1:
            if any(y[c] == x[i] for i in range(a, b)):
                resultado.append(y[c])
            return
        mid = (a + b) // 2
        m = d - c
        izq = _fila(x, y, a, mid, c, d)
        der = _fila(x, y, mid, b, c, d, True)
        k = max(range(m + 1), key=lambda j: izq[j] + der[m-j])
        del izq, der
        resolver(a, mid, c, c+k)
        resolver(mid, b, c+k, d)

    resolver(0, len(x), 0, len(y))
    return "".join(resultado)


def lcs_dp_tabular(x: str, y: str) -> str:
    """
    Versión C: Programación Dinámica tabular (bottom-up).
    Construye una tabla L de dimensiones (n+1) x (m+1) y reconstruye la
    subsecuencia óptima mediante backtracking desde L[n][m].
    Complejidad temporal: O(n * m).
    Complejidad espacial: O(n * m).
    """
    n = len(x)
    m = len(y)
    L = [[0] * (m + 1) for _ in range(n + 1)]

    # Rellenado de la tabla de arriba abajo y de izquierda a derecha
    for i in range(1, n + 1):
        ch_x = x[i - 1]
        fila_prev = L[i - 1]
        fila_act = L[i]
        for j in range(1, m + 1):
            if ch_x == y[j - 1]:
                fila_act[j] = fila_prev[j - 1] + 1
            else:
                arriba = fila_prev[j]
                izquierda = fila_act[j - 1]
                fila_act[j] = arriba if arriba >= izquierda else izquierda

    # Reconstrucción de la solución óptima (backtracking)
    i, j = n, m
    resultado: List[str] = []
    while i > 0 and j > 0:
        if x[i - 1] == y[j - 1]:
            resultado.append(x[i - 1])
            i -= 1
            j -= 1
        elif L[i - 1][j] >= L[i][j - 1]:
            i -= 1
        else:
            j -= 1

    resultado.reverse()
    return "".join(resultado)
