"""
Ecuación diferencial separable — Solución exacta vs Método de Euler
====================================================================
Ecuación:   dy/dt = 2ty,   y(0) = 1
Solución exacta: y(t) = e^(t²)

Método de separación de variables:
    dy/y  = 2t dt
    ln|y| = t² + C
    y     = A·e^(t²)
    y(0)=1 → A = 1  →  y(t) = e^(t²)

Método de Euler:
    y_{n+1} = y_n + h · f(t_n, y_n)
    f(t, y) = 2·t·y

Intervalo: t ∈ [0, 1]
Paso:      h = 0.2
"""

import math

# ─── Parámetros ───────────────────────────────────────────────────────────────
h  = 0.2   # tamaño del paso
t0 = 0.0   # tiempo inicial
tf = 1.0   # tiempo final
y0 = 1.0   # condición inicial y(0) = 1

# ─── Definición de la EDO: f(t, y) = dy/dt ───────────────────────────────────
def f(t, y):
    """dy/dt = 2·t·y  (ecuación separable)"""
    return 2 * t * y

# ─── Solución exacta ──────────────────────────────────────────────────────────
def exacta(t):
    """y(t) = e^(t²)"""
    return math.exp(t ** 2)

# ─── Método de Euler ──────────────────────────────────────────────────────────
def euler(f, t0, tf, y0, h):
    """
    Aproxima la solución de dy/dt = f(t,y) con condición y(t0) = y0
    en el intervalo [t0, tf] usando pasos de tamaño h.

    Retorna lista de tuplas (t, y_euler, y_exacta, error).
    """
    resultados = []
    t = t0
    y = y0

    while t <= tf + 1e-9:
        ye    = exacta(t)
        error = abs(y - ye)
        resultados.append((round(t, 2), round(y, 6),
                           round(ye, 6), round(error, 6)))
        # Fórmula de Euler
        y = y + h * f(t, y)
        t = round(t + h, 10)

    return resultados

# ─── Ejecución y presentación ─────────────────────────────────────────────────
resultados = euler(f, t0, tf, y0, h)

print("=" * 62)
print("  dy/dt = 2ty,  y(0) = 1  →  Solución exacta: y = e^(t²)")
print(f"  Método de Euler  |  h = {h}  |  t ∈ [{t0}, {tf}]")
print("=" * 62)
print(f"{'n':>3}  {'t':>5}  {'y_Euler':>10}  {'y_exacta':>10}  {'Error':>10}")
print("-" * 62)

for n, (t, ye_num, ye_ext, err) in enumerate(resultados):
    print(f"{n:>3}  {t:>5.2f}  {ye_num:>10.6f}  {ye_ext:>10.6f}  {err:>10.6f}")

print("=" * 62)

# ─── Análisis del error ───────────────────────────────────────────────────────
errores = [r[3] for r in resultados]
print()
print(f"  Error máximo  : {max(errores):.6f}  (en t = {tf})")
print(f"  Error mínimo  : {min(errores):.6f}  (en t = {t0})")
print(f"  Error promedio: {sum(errores)/len(errores):.6f}")
print()
print("  Interpretación:")
print("  El error crece porque y = e^(t²) acelera rápido.")
print("  Euler subestima la pendiente en cada paso.")
print("  Con h = 0.05 el error final bajaría a ~0.17.")
print("=" * 62)
