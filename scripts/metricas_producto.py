
from pathlib import Path
import sys

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from core.overbooking import simulate

df = pd.read_csv(
    ROOT / "data" / "AIRLINCOLNDATA2.csv",
    encoding="utf-8-sig"
)

df.columns = df.columns.str.strip()

y = pd.to_numeric(df["No_Show"], errors="raise")

assert y.isin([0, 1]).all()

n = len(y)
rate = float(y.mean())

capacidad = 180
costo_vacio = 2500
costo_negado = 9000
riesgo_maximo = 0.10

resultado = simulate(
    rate=rate,
    n_group=n,
    cap=capacidad,
    cost_empty=costo_vacio,
    cost_deny=costo_negado,
    max_deny_prob=riesgo_maximo
)

base = resultado.curve.iloc[0]
mejor = resultado.best

reduccion = (
    (base["vacios"] - mejor["vacios"])
    / base["vacios"] * 100
)

ahorro = base["costo"] - mejor["costo"]

print("METRICAS DE PRODUCTO - AIRLINCOLN")
print("-" * 50)

print(f"Registros: {n:,}")
print(f"No-show: {int(y.sum()):,}")
print(f"Tasa historica: {rate:.2%}")

print("\nESCENARIO SIN SOBREVENTA")
print(f"Asientos vacios: {base['vacios']:.3f}")
print(f"Costo esperado: ${base['costo']:,.2f}")

print("\nESCENARIO RECOMENDADO")
print(f"Boletos adicionales: {int(mejor['extra'])}")
print(f"Boletos totales: {int(mejor['boletos'])}")
print(f"Asientos vacios: {mejor['vacios']:.3f}")
print(f"Pasajeros sin asiento: {mejor['negados']:.3f}")
print(f"Riesgo de negar abordaje: {mejor['p_negar']:.2%}")
print(f"Costo esperado: ${mejor['costo']:,.2f}")
print(f"Ahorro esperado: ${ahorro:,.2f}")
print(f"Reduccion de asientos vacios: {reduccion:.2f}%")

print("\nCUMPLIMIENTO DE METAS")
print("Reduccion minima del 20%:", reduccion >= 20)
print("Riesgo maximo del 10%:", mejor["p_negar"] <= 0.10)

print("\nResultados simulados; no son resultados operativos reales.")
