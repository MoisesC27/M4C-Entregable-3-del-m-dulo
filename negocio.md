
# Objetivo de negocio — AIRLINCOLN No-Show

**Equipo:** 4  
**Producto:** Dashboard de inteligencia de No-Show  
**Dataset:** AIRLINCOLNDATA2  
**Fecha de actualización:** 30 de noviembre de 2026

## 1. Contexto del problema

Air Lincoln necesita anticipar las ausencias de pasajeros para mejorar la planificación de capacidad, reducir el costo asociado con asientos vacíos y evitar una sobreventa excesiva que afecte la experiencia del pasajero.

El producto desarrollado permite analizar el comportamiento histórico, estimar probabilidades de No-Show y evaluar escenarios de sobreventa antes de tomar una decisión operativa.

## 2. Objetivo de negocio

Reducir el costo esperado asociado con el No-Show mediante recomendaciones de sobreventa y estrategias de contacto basadas en datos, manteniendo controlado el riesgo de negar el abordaje.

## 3. Línea base cuantitativa

La línea base se calculó directamente sobre el archivo
`data/AIRLINCOLNDATA2.csv` el 30 de noviembre de 2026.

| Indicador | Resultado | Procedencia |
|---|---:|---|
| Registros históricos | 10,000 | Dataset original |
| Clientes únicos | 9,994 | Recuento distinto de Customer_ID |
| Registros con No_Show = 1 | 998 | Dataset original |
| Registros con No_Show = 0 | 9,002 | Dataset original |
| Tasa histórica de No-Show | 9.98% | Indicador calculado |
| Tasa histórica de asistencia | 90.02% | Indicador calculado |

### Fórmula de la línea base

Tasa de No-Show = (998 / 10,000) × 100 = 9.98%.

La unidad de análisis corresponde a registros del dataset, no a clientes únicos ni a vuelos reales.

## 4. Estimación económica de referencia

Para establecer un escenario económico de referencia se propone un costo estimado de $2,500 MXN por asiento vacío.

Este valor es un supuesto económico del ejercicio y no una pérdida financiera auditada de la aerolínea.

Bajo el supuesto de un asiento reservado por registro, sin reemplazo de los pasajeros ausentes:

Costo estimado = 998 × $2,500 MXN.

Costo potencial de referencia: $2,495,000 MXN.

El costo real dependería de las tarifas, la capacidad, las compensaciones y la ocupación efectiva de cada vuelo.

## 5. Metas del producto

Las siguientes metas corresponden a las propuestas de negocio incorporadas en core/content.py y están sujetas a validación del equipo.

| Indicador | Línea base | Meta propuesta |
|---|---:|---:|
| Asientos vacíos esperados por cada 100 asientos, escenario sin sobreventa | 9.98 | 7.984 o menos |
| Probabilidad simulada de negar al menos un abordaje | Según escenario | Máximo 10% |
| Recall de las alertas | Medir en evaluación del modelo | Mayor o igual a 60% |
| Precision de las alertas | Medir en evaluación del modelo | Mayor o igual a 55% |

La meta principal representa una reducción relativa del 20% de los asientos vacíos esperados en el escenario de referencia.

El objetivo de sobreventa no implica necesariamente reducir la tasa histórica de No-Show, sino reducir sus consecuencias económicas.

## 6. Decisiones que habilita el producto

| Persona | Decisión |
|---|---|
| Laura — Planificación | Determinar cuántos boletos adicionales conviene vender por tipo de vuelo, considerando capacidad, costos y tolerancia al riesgo. |
| Armando — Experiencia del pasajero | Priorizar segmentos con mayor riesgo de No-Show y seleccionar intervenciones de contacto. |
| Anna — Operación y calidad | Validar la calidad del dato, evaluar el modelo, administrar el umbral de alerta y aceptar o bloquear un corte. |

## 7. Frecuencia de revisión

- Laura: una revisión semanal y cuando cambien las condiciones de capacidad.
- Armando: una revisión diaria de prioridades y una revisión mensual de segmentos.
- Anna: una revisión por cada nuevo corte de datos, una revisión operativa diaria cuando exista información nueva y una revisión semanal de indicadores.
- Anna y el equipo: evaluación completa cada vez que se actualice el modelo.

El umbral recomendado de alerta es 0.80, establecido como una decisión de negocio y configurable únicamente por Anna.

## 8. Metodología de evaluación

Para comparar el escenario base con el escenario recomendado se utilizará el simulador de sobreventa implementado en `core/overbooking.py`.

El costo esperado considera:

- Costo de los asientos vacíos.
- Costo de los pasajeros sin asiento.
- Número de boletos vendidos.
- Capacidad del vuelo.
- Probabilidad estimada de ausencia.
- Incertidumbre asociada con el tamaño del grupo.

Se comparará el escenario sin sobreventa contra la recomendación del simulador, manteniendo constantes los costos, la capacidad y las condiciones del escenario.

Los resultados simulados se identificarán explícitamente como simulaciones y no como resultados operativos reales.

## 9. Alcance y limitaciones

El dataset contiene registros históricos de pasajeros, pero no proporciona vuelos reales completos ni información suficiente para medir directamente la ocupación efectiva o las pérdidas financieras de la empresa.

Los tipos de vuelo son agrupaciones analíticas construidas a partir de las variables disponibles.

Por lo tanto:

- La tasa histórica de No-Show es un dato calculado.
- El costo económico de referencia es una estimación.
- La recomendación de sobreventa es una simulación.
- Las metas son objetivos propuestos, no resultados alcanzados.
- La efectividad real requiere una evaluación operativa posterior.

## 10. Evidencia reproducible

- Dataset: `data/AIRLINCOLNDATA2.csv`
- Contrato de datos: `contrato-datos.md`
- Simulador: `core/overbooking.py`
- Configuración del umbral: `core/settings.py`
- Definición de personas y objetivos: `core/content.py`
- Pruebas automatizadas: `tests/`
- Aplicación: https://airlincoln-entregable3.streamlit.app/
