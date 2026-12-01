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


---

## Resultados de la investigación aplicada

Fecha: 30 de noviembre de 2026.

### Métricas del producto

La línea base histórica de No-Show corresponde al 9.98%,
calculada sobre 10,000 registros del dataset AIRLINCOLNDATA2.

El escenario de referencia utiliza 180 asientos, un costo
estimado de $2,500 MXN por asiento vacío y $9,000 MXN por
negación de abordaje.

| Indicador | Resultado simulado |
|---|---:|
| Boletos adicionales recomendados | 14 |
| Reducción de asientos vacíos | 69.22% |
| Probabilidad de negar abordaje | 7.66% |
| Costo esperado sin sobreventa | $44,910.00 |
| Costo esperado con sobreventa | $15,327.37 |
| Ahorro esperado | $29,582.63 |

La simulación cumple las metas propuestas de reducción
de asientos vacíos y tolerancia máxima al riesgo.

Estos resultados son estimaciones del simulador, no
resultados financieros reales.

Reproducción:

python scripts/metricas_producto.py

### Métricas de integración continua

Ventana: 25 al 30 de noviembre de 2026.

Fuente: historial de GitHub Actions.

| Indicador | Resultado |
|---|---:|
| Ejecuciones totales | 38 |
| Ejecuciones exitosas | 35 |
| Ejecuciones fallidas | 3 |
| Tasa de fallo de CI | 7.89% |
| Fallos intencionales | 2 |
| Recuperación del contrato de datos | 59 segundos |
| Recuperación del contraste | 6 segundos |
| Recuperación promedio de pruebas controladas | 32.5 segundos |

### Implicaciones

La simulación permite comparar estrategias de sobreventa
antes de aplicar una decisión operativa.

Las pruebas automatizadas permiten detectar errores de
datos, accesibilidad y autorización.

La existencia de pruebas negativas demuestra que los
controles pueden rechazar configuraciones incorrectas.

Las métricas de despliegue se complementarán con la
evidencia de publicación efectiva de GitHub Pages.

### Limitaciones

Las corridas de CI no equivalen a despliegues de producción.

Los fallos intencionales no representan incidentes reales
de la aerolínea.

La frecuencia de publicación y el tiempo commit a despliegue
requieren timestamps de publicaciones efectivas.

Los resultados detallados y las evidencias se encuentran
en docs/entregable-4.md.


---

## Cierre de la investigación

Fecha de actualización: 30 de noviembre de 2026.

La primera publicación de documentación viva se completó
correctamente mediante GitHub Actions y GitHub Pages.

Resultados al corte:

- 41 ejecuciones registradas.
- 38 ejecuciones exitosas.
- 3 ejecuciones fallidas.
- 7.32% de fallo de ejecuciones.
- 1 publicación exitosa de documentación.
- 33 segundos de ejecución del workflow de publicación.
- 32.5 segundos de recuperación promedio en las dos
  pruebas negativas controladas.

La tasa de fallo de publicaciones de documentación fue
0 de 1 ejecuciones observadas.

No fue posible determinar un tiempo válido de commit
a despliegue debido a una inconsistencia entre los
timestamps locales y los registrados por GitHub.

La duración del workflow se conserva como una métrica
alternativa de ejecución, sin confundirla con el lead time.

## Decisiones de mantenimiento

- Ejecutar validaciones antes de considerar estable una versión.
- Realizar pruebas negativas en ramas independientes.
- Conservar evidencias directas de los workflows.
- Registrar cada publicación efectiva y su commit.
- Sincronizar los relojes de los ambientes de desarrollo.
- Actualizar las métricas cuando exista nueva evidencia.

## Evidencias

https://github.com/MoisesC27/M4C-Entregable-3-del-m-dulo/actions/runs/46539545549

https://moisesc27.github.io/M4C-Entregable-3-del-m-dulo/

Los resultados de negocio simulados y el análisis completo
se encuentran en docs/entregable-4.md.


## Cierre de métricas del pipeline

Fecha: 30 de noviembre de 2026.

### Tiempo de recuperación

| Prueba controlada | Tiempo de recuperación |
|---|---:|
| Incumplimiento del contrato de datos | 59 segundos |
| Incumplimiento de contraste WCAG | 6 segundos |
| Promedio | 32.5 segundos |

El tiempo se calculó desde la finalización de la ejecución
fallida hasta la finalización de la ejecución exitosa
posterior a la restauración.

### Evidencias

- [Fallo de datos](https://github.com/MoisesC27/M4C-Entregable-3-del-m-dulo/actions/runs/46533973772)
- [Restauración de datos](https://github.com/MoisesC27/M4C-Entregable-3-del-m-dulo/actions/runs/46534083192)
- [Fallo de contraste](https://github.com/MoisesC27/M4C-Entregable-3-del-m-dulo/actions/runs/46536530252)
- [Restauración de contraste](https://github.com/MoisesC27/M4C-Entregable-3-del-m-dulo/actions/runs/46536543479)

### Publicación de documentación viva

Se registraron ocho publicaciones exitosas, con las
siguientes duraciones en segundos:

33, 36, 36, 37, 34, 34, 42 y 45.

Tiempo promedio: 37.13 segundos.

### Limitaciones

Los tiempos de recuperación corresponden a pruebas
controladas de integración continua y no a incidentes
reales de producción.

La duración del workflow de documentación no equivale
al tiempo entre commit y despliegue de Streamlit.

Los indicadores se utilizan para evaluar el mantenimiento,
la automatización y la capacidad de detectar errores.


## Análisis de la medición

Los resultados numéricos del producto se obtuvieron mediante
scripts/metricas_producto.py y las métricas del pipeline
mediante el historial de GitHub Actions.

Las métricas permiten evaluar las estrategias de sobreventa,
la estabilidad del producto y la capacidad de recuperación
ante errores controlados.

Los resultados y sus limitaciones se presentan en los
apartados siguientes.


## Medición efectiva de commit a despliegue

Fecha de medición: 30 de noviembre de 2026.

Se consultaron los registros de despliegue de GitHub
Pages y sus estados exitosos mediante la API de GitHub.

| Indicador | Resultado |
|---|---:|
| Despliegues exitosos consultados | 9 |
| Mediciones válidas | 2 |
| Mediciones descartadas | 7 |
| Tiempo mínimo válido | 39 segundos |
| Tiempo máximo válido | 39 segundos |
| Tiempo promedio válido | 39 segundos |

### Evidencia por commit

| Commit | Tiempo |
|---|---:|
| ac4f83e | 39 segundos |
| f050fbb | 39 segundos |

Se descartaron siete mediciones debido a inconsistencias
temporales entre los timestamps de los commits y los
estados de publicación registrados por GitHub.

El promedio de 39 segundos corresponde exclusivamente
a las dos mediciones válidas y no representa la totalidad
de los despliegues del proyecto.

Esta medición corresponde a GitHub Pages y no al
despliegue de la aplicación en Streamlit Cloud.

### Decisión de mantenimiento

Sincronizar los relojes de los ambientes de desarrollo
y conservar los timestamps de publicación para mejorar
la confiabilidad de las mediciones posteriores.
