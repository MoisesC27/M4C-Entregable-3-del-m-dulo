# Investigación 4 — Métricas de producto y de pipeline

**Objetivo:** comprobar que AIRLINCOLN facilita una decisión real y que el proceso de desarrollo mantiene el producto sin romper versiones anteriores.

## Familia 1. Métricas del producto

La línea base debe ser una medición auténtica, con numerador, denominador, unidad, periodo y fuente. La meta debe expresar un valor comprobable y la decisión que habilita. Para el negocio de No-Show se pueden medir proporción de asientos vacíos y riesgo de negación de abordaje. Si solo se conoce la probabilidad predicha, reportarla como cálculo o simulación, nunca como mejora operativa observada.

Una alternativa medible con una persona es registrar los segundos requeridos para seleccionar una estrategia de sobreventa antes y después de usar el dashboard con la misma tarea y condiciones, aclarando el tamaño de muestra.

## Familia 2. Métricas del pipeline

| Métrica | Fórmula | Cuidado al interpretarla |
|---|---|---|
| Frecuencia de despliegue | número de despliegues exitosos / ventana de días | una corrida verde de contraste no certifica por sí sola que Streamlit Cloud publicó |
| Tiempo del commit al despliegue | timestamp de publicación real - timestamp del commit | no confundir con el tiempo de CI si no está medido el despliegue |
| Tasa de fallo del cambio | cambios o corridas fallidas / total medido | las fallas intencionales de prueba deben etiquetarse |
| Tiempo de restauración | hora de recuperación - hora del fallo | debe medirse sobre el mismo problema y no atribuirse a otro cambio |

## Ventanas y fuentes

Usar la ventana del 10 al 30 de noviembre de 2026 **solo si coincide con el historial real**; registrar fechas y zona `America/Mexico_City`. Las corridas se obtienen de GitHub Actions y los despliegues reales de Streamlit Cloud u otra evidencia de publicación.

## Análisis de la medición

**Resultados numéricos reales:** PENDIENTE: completar tras ejecutar `scripts/metricas_actions.py` y medir el producto.

**Implicación:** PENDIENTE: vincular cada número con una decisión concreta.

**Limitaciones:** una prueba verde no certifica todas las combinaciones posibles de la interfaz y los tiempos de GitHub Actions no son necesariamente tiempos de despliegue.
