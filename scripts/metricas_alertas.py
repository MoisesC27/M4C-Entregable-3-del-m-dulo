"""Evaluacion de las alertas del modelo seleccionado."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from core.data import DATA_FILE, prepare_bytes
from core.model import train_all, confusion
from core.catalog import TARGET
from core.settings import RECOMMENDED_THRESHOLD

df, info = prepare_bytes(DATA_FILE.read_bytes(), DATA_FILE.name)

tm = train_all(df)

modelo = tm.selected
prueba = df.part == "test"

y = df.loc[prueba, TARGET]
p = tm.probs[modelo].loc[prueba]

umbral = RECOMMENDED_THRESHOLD
resultado = confusion(y, p, umbral)

print("METRICAS DE ALERTAS - AIRLINCOLN")
print("-" * 50)

print(f"Modelo seleccionado: {modelo}")
print(f"Registros de prueba: {resultado['n']}")
print(f"No-show reales: {resultado['positivos']}")
print(f"Umbral operativo: {umbral:.2f}")

print("\nMATRIZ DE CONFUSION")
print(f"Verdaderos positivos: {resultado['vp']}")
print(f"Falsos positivos: {resultado['fp']}")
print(f"Falsos negativos: {resultado['fn']}")
print(f"Verdaderos negativos: {resultado['vn']}")

print("\nMETRICAS")
print(f"Precision: {resultado['precision']:.2%}")
print(f"Recall: {resultado['recall']:.2%}")
print(f"F1: {resultado['f1']:.2%}")
print(f"Alertas generadas: {resultado['alertas']}")

print("\nCUMPLIMIENTO DE METAS")
print("Recall minimo del 60%:", resultado["recall"] >= 0.60)
print("Precision minima del 55%:", resultado["precision"] >= 0.55)

print("\nEvaluacion realizada sobre el conjunto de prueba.")

print("\nBUSQUEDA DE UMBRAL EN VALIDACION")

validacion = df.part == "valid"

y_val = df.loc[validacion, TARGET]
p_val = tm.probs[modelo].loc[validacion]

candidatos = []

for i in range(5, 91):

    t = i / 100

    c = confusion(y_val, p_val, t)

    if c["recall"] >= 0.60 and c["precision"] >= 0.55:
        candidatos.append(c)

if candidatos:

    mejor = max(candidatos, key=lambda x: x["f1"])
    nuevo_umbral = mejor["umbral"]

    print(f"Umbral propuesto: {nuevo_umbral:.2f}")
    print(f"Recall validacion: {mejor['recall']:.2%}")
    print(f"Precision validacion: {mejor['precision']:.2%}")

    final = confusion(y, p, nuevo_umbral)

    print("\nEVALUACION DEL UMBRAL PROPUESTO EN PRUEBA")
    print(f"Recall: {final['recall']:.2%}")
    print(f"Precision: {final['precision']:.2%}")
    print(f"F1: {final['f1']:.2%}")

    print("Recall cumple:", final["recall"] >= 0.60)
    print("Precision cumple:", final["precision"] >= 0.55)

else:

    print("No existe un umbral que cumpla ambas metas")
    print("dentro del rango evaluado en validacion.")