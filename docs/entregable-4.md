https://moisesc27.github.io/M4C-Entregable-3-del-m-dulo/
(https://github.com/MoisesC27/M4C-Entregable-3-del-m-dulo/actions/runs/46552459573)

# Entregable 4 — AIRLINCOLN No-Show


**Equipo:** 4  
**Fecha:** 30 de noviembre de 2026  
**Producto:** Dashboard de inteligencia de No-Show  
**Dataset:** AIRLINCOLNDATA2  

**Aplicación publicada:** https://airlincoln-entregable3.streamlit.app/

## 1. Métricas del producto frente a la línea base

### 1.1 Objetivo del producto

AIRLINCOLN busca apoyar las decisiones de planificación de capacidad, reducir el costo esperado de los asientos vacíos y controlar el riesgo asociado con la sobreventa de vuelos.

El dashboard permite comparar escenarios, priorizar acciones preventivas y evaluar la calidad de los datos y de los modelos de clasificación.

### 1.2 Línea base histórica

La medición se realizó sobre data/AIRLINCOLNDATA2.csv.

| Indicador | Resultado |
|---|---:|
| Registros históricos | 10,000 |
| Clientes únicos | 9,994 |
| Registros con No-Show | 998 |
| Registros con asistencia | 9,002 |
| Tasa histórica de No-Show | 9.98% |
| Tasa histórica de asistencia | 90.02% |

Fórmula:

Tasa de No-Show = 998 / 10,000 × 100 = 9.98%.

El periodo operativo original de los registros no se encuentra identificado con suficiente precisión para atribuir estos resultados a un mes específico.

La fecha de medición corresponde al 30 de noviembre de 2026.

### 1.3 Evaluación mediante simulación

Se estableció un escenario de referencia utilizando la tasa histórica global y las fórmulas Beta-binomial implementadas en core/overbooking.py.

| Parámetro | Valor |
|---|---:|
| Probabilidad de No-Show | 9.98% |
| Tamaño de referencia | 10,000 registros |
| Capacidad | 180 asientos |
| Costo estimado por asiento vacío | $2,500 MXN |
| Costo estimado por negar abordaje | $9,000 MXN |
| Probabilidad máxima de negar abordaje | 10% |

Los costos corresponden a supuestos del ejercicio académico.

El escenario utiliza una tasa global histórica, no una probabilidad individual ni la tasa específica de un vuelo real.

### 1.4 Resultados del escenario

| Indicador | Sin sobreventa | Sobreventa recomendada |
|---|---:|---:|
| Boletos vendidos | 180 | 194 |
| Boletos adicionales | 0 | 14 |
| Asientos vacíos esperados | 17.964 | 5.529 |
| Asientos vacíos por cada 100 | 9.98 | 3.07 |
| Pasajeros sin asiento esperados | 0 | 0.167 |
| Probabilidad de negar al menos un abordaje | 0% | 7.66% |
| Costo esperado | $44,910.00 | $15,327.37 |

### 1.5 Evaluación de las metas

| Indicador | Meta propuesta | Resultado simulado | Evaluación |
|---|---:|---:|---|
| Reducción relativa de asientos vacíos | 20% | 69.22% | Cumple en simulación |
| Asientos vacíos por cada 100 | Máximo 7.984 | 3.07 | Cumple en simulación |
| Probabilidad de negar abordaje | Máximo 10% | 7.66% | Cumple en simulación |

Ahorro esperado por escenario:

$44,910.00 - $15,327.37 = $29,582.63 MXN.

La recomendación para el escenario de referencia consiste en vender 14 boletos adicionales.

Estos resultados no representan ahorros reales obtenidos por una aerolínea. Son resultados de una simulación bajo condiciones específicas.

### 1.6 Métricas de las alertas

Las metas propuestas para las alertas son:

- Recall mayor o igual a 60%.
- Precision mayor o igual a 55%.
- Umbral operativo recomendado de 0.80.

Su cumplimiento debe evaluarse sobre el conjunto de prueba mediante los resultados de core/model.py.

No se declara que estas metas se hayan alcanzado sin contar con la medición correspondiente.

### 1.7 Implicación para el negocio

Laura puede comparar el costo esperado de diferentes estrategias de sobreventa.

Armando puede priorizar acciones preventivas según el riesgo de No-Show.

Anna puede revisar la calidad del dato, evaluar el desempeño del modelo y modificar el umbral autorizado.

La reducción real de asientos vacíos deberá comprobarse posteriormente mediante información operativa de vuelos.

## 2. Métricas del pipeline y mantenimiento

### 2.1 Ventana de análisis

Periodo: del 25 al 30 de noviembre de 2026.

Zona horaria: America/Mexico_City.

Fuente: historial de GitHub Actions recuperado el 30 de noviembre de 2026.

Repositorio:

https://github.com/MoisesC27/M4C-Entregable-3-del-m-dulo/actions

### 2.2 Resultados de integración continua

| Indicador | Resultado |
|---|---:|
| Ejecuciones registradas | 38 |
| Ejecuciones exitosas | 35 |
| Ejecuciones fallidas | 3 |
| Fallos intencionales controlados | 2 |
| Tasa de éxito de CI | 92.11% |
| Tasa de fallo de CI | 7.89% |

Los fallos intencionales corresponden a una prueba del contrato de datos y a una prueba del contraste WCAG.

El tercer fallo corresponde a una ejecución anterior del workflow de contraste.

### 2.3 Cuatro métricas del pipeline

| Métrica | Resultado o estado | Interpretación |
|---|---|---|
| Frecuencia de despliegue | Pendiente de confirmar publicaciones reales | Las corridas verdes de CI no equivalen automáticamente a despliegues. |
| Tiempo commit a despliegue | No determinado con evidencia suficiente | Se requiere la hora de publicación real y la del commit. |
| Tasa de fallo de CI | 7.89% | Incluye dos pruebas negativas intencionales. No representa la tasa de fallo de producción. |
| Tiempo de restauración en pruebas controladas | 59 segundos para datos y 6 segundos para contraste | Mide la recuperación observada de los workflows, no una interrupción de producción. |

### 2.4 Tiempo de restauración

Se utilizaron los timestamps de actualización final de las ejecuciones fallidas y exitosas registrados por GitHub Actions.

Contrato de datos:

- Fallo: 30 de noviembre, 17:09:57.
- Recuperación: 30 de noviembre, 17:10:56.
- Diferencia: 59 segundos.

Contraste:

- Fallo: 30 de noviembre, 17:25:56.
- Recuperación: 30 de noviembre, 17:26:02.
- Diferencia: 6 segundos.

Tiempo promedio de recuperación de estas dos pruebas:

(59 + 6) / 2 = 32.5 segundos.

Estos tiempos corresponden a pruebas controladas en ramas independientes.

### 2.5 Evidencias directas

| Validación | Resultado | Evidencia |
|---|---|---|
| Contrato de datos incorrecto | Fallo esperado | [Corrida roja](https://github.com/MoisesC27/M4C-Entregable-3-del-m-dulo/actions/runs/46533973772) |
| Contrato de datos restaurado | Correcto | [Corrida verde](https://github.com/MoisesC27/M4C-Entregable-3-del-m-dulo/actions/runs/46534083192) |
| Contraste incorrecto | Fallo esperado | [Corrida roja](https://github.com/MoisesC27/M4C-Entregable-3-del-m-dulo/actions/runs/46536530252) |
| Contraste restaurado | Correcto | [Corrida verde](https://github.com/MoisesC27/M4C-Entregable-3-del-m-dulo/actions/runs/46536543479) |
| Validación de main | Correcto | [GitHub Actions](https://github.com/MoisesC27/M4C-Entregable-3-del-m-dulo/actions/runs/46536483666) |
| Contraste de main | Correcto | [GitHub Actions](https://github.com/MoisesC27/M4C-Entregable-3-del-m-dulo/actions/runs/46536483494) |

### 2.6 Interpretación y mantenimiento

Los resultados muestran que los controles automatizados pueden detectar errores de datos y contraste antes de aceptar una versión como válida.

Las pruebas negativas se realizaron en ramas independientes y no se integraron a main.

Para mejorar el mantenimiento se propone registrar cada publicación efectiva del dashboard, su commit asociado y sus timestamps.

La frecuencia de despliegue, el tiempo de entrega y los fallos de producción deberán actualizarse cuando exista evidencia suficiente de publicación real.

## 3. Design Thinking: evolución del mockup al producto

### 3.1 Empatizar

Se identificaron tres perfiles de usuario:

- Laura: planificación y sobreventa.
- Armando: experiencia del pasajero.
- Anna: operación y calidad.

Cada perfil necesita información diferente para tomar decisiones relacionadas con las ausencias.

### 3.2 Definir

Se establecieron tres preguntas principales:

- ¿Cuántos boletos adicionales conviene vender?
- ¿Qué pasajeros o segmentos deben atenderse primero?
- ¿Es suficientemente confiable el dato y el modelo para utilizar sus resultados?

### 3.3 Idear

Se plantearon indicadores, gráficas comparativas, simuladores, controles interactivos y estados de alerta.

Las alternativas visuales se evaluaron según su utilidad para cada decisión, no únicamente por su apariencia.

### 3.4 Prototipar y construir

| Elemento | Evolución respecto al diseño inicial | Decisión que facilita |
|---|---|---|
| Indicadores principales | Mayor jerarquía de la recomendación | Identificar la estrategia sugerida |
| Gráficas | Preguntas de negocio explícitas | Interpretar cada visualización |
| Simulador | Comparación de costos y riesgo | Elegir boletos adicionales |
| Tabla declarada | Orden, procedencia y tipos de datos | Comparar escenarios |
| Calidad de datos | Validación visible y automatizada | Aceptar o bloquear información |
| Estados de riesgo | Símbolos y etiquetas textuales | Identificar alertas sin depender del color |
| Permisos | Diferenciación de perfiles | Proteger operaciones sensibles |
| Estado vacío | Mensaje y detención de ejecución | Evitar resultados sin datos |

### 3.5 Probar

Durante el desarrollo se realizaron revisiones de código, pruebas locales y validaciones mediante GitHub Actions.

Resultados técnicos:

- 26 pruebas automatizadas aprobadas.
- 40 combinaciones de contraste configuradas aprobadas.
- 10,000 registros válidos.
- Pruebas negativas de contrato, contraste y permisos.

Las pruebas técnicas no sustituyen una evaluación formal de usabilidad con usuarios.

### 3.6 Aprendizajes

El producto evolucionó de una presentación de indicadores a una herramienta orientada a decisiones.

La retroalimentación permitió incorporar explicaciones de negocio, restricciones de acceso, controles de calidad y mecanismos de verificación.

La trazabilidad de estos cambios se conserva en el historial de commits, los documentos de los entregables y las evidencias del repositorio.

### 3.7 Trazabilidad de las decisiones de diseño

La evolución de AIRLINCOLN se documenta mediante las observaciones
recibidas durante el desarrollo, los archivos del repositorio,
las pruebas automatizadas y el historial de modificaciones.

| Fecha | Observación o necesidad | Decisión aplicada | Evidencia |
|---|---|---|---|
| 21/10/2026 | Presentación del diseño inicial | Organizar el producto según las decisiones de Laura, Armando y Anna | Presentación original del equipo |
| 28/10/2026 | Retroalimentación de la exposición | Especificar la frecuencia de vigilancia de Anna y justificar las visualizaciones | `docs/cierre-observaciones.md` |
| 25/11/2026 | Integración de la versión funcional | Consolidar los componentes interactivos y documentar el producto | Commit `ac5d7cf` |
| 30/11/2026 | Necesidad de comprobar la calidad de los datos | Restaurar las validaciones y las pruebas negativas del pipeline | Commit `4b9695b` |
| 30/11/2026 | Necesidad de identificar la procedencia de los resultados | Corregir la tabla declarada y sus encabezados | Commit `30f889f` |
| 30/11/2026 | Diferenciación de responsabilidades | Incorporar pruebas automatizadas de permisos | Commit `77bf21f` |
| 30/11/2026 | Sostenibilidad del producto | Automatizar la documentación y documentar métricas | Commit `bd8da3c` |
| 30/11/2026 | Control del riesgo operativo | Limitar el riesgo de negar abordaje al 10% y optimizar las alertas | Commit `25d7ee2` |
| 30/11/2026 | Mantenimiento de la identidad visual | Centralizar la paleta de colores y verificar su sincronización | Commits `e917eaa` y `6ff9110` |

### 3.8 Comparación del diseño inicial con el producto final

| Elemento | Diseño inicial o necesidad identificada | Producto final | Justificación |
|---|---|---|---|
| Laura | Análisis de sobreventa | Simulador interactivo con costos y restricción de riesgo | Facilitar una recomendación operativa cuantificable |
| Armando | Identificación de pasajeros de riesgo | Priorización de alertas y acciones preventivas | Convertir las predicciones en decisiones |
| Anna | Supervisión de calidad | Evaluación de modelos, datos y umbral de alertas | Establecer condiciones de confiabilidad |
| Visualizaciones | Representaciones conceptuales | Gráficas funcionales relacionadas con decisiones | Facilitar la interpretación |
| Accesibilidad | Identidad visual propuesta | Colores verificados, símbolos y etiquetas | Evitar depender exclusivamente del color |
| Calidad de datos | Requisitos del diseño | Contrato de datos y validaciones automatizadas | Evitar resultados incorrectos |
| Mantenimiento | Producto conceptual | Documentación viva y pruebas automatizadas | Facilitar la continuidad del desarrollo |

### Conclusión de la evolución

El producto final conserva el objetivo original, pero incorpora
controles, validaciones y restricciones que permiten utilizar
los resultados de forma más consistente.

Las modificaciones responden a necesidades identificadas durante
el desarrollo y a la retroalimentación recibida, no solamente
a preferencias visuales.


## 4. Análisis del registro de prompts por etapa del SDLC

El desarrollo utilizó inteligencia artificial como herramienta de apoyo bajo un proceso de revisión humana.

| Etapa del registro | Uso de IA | Validación humana |
|---|---|---|
| Planeación | Definir actividades y organizar requisitos | Revisar alcance y objetivos |
| Diseño | Proponer gráficas y jerarquía | Seleccionar elementos útiles |
| Diseño técnico | Proponer estructura y contratos | Revisar compatibilidad |
| Implementación | Apoyar cambios de código | Ejecutar la aplicación |
| Pruebas | Proponer casos positivos y negativos | Ejecutar pytest y workflows |
| Revisión | Identificar errores y omisiones | Comparar contra la rúbrica |
| Documentación | Estructurar explicaciones y evidencias | Verificar datos y referencias |
| Incidentes | Proponer diagnóstico y restauración | Comprobar recuperación |
| Datos y analítica | Apoyar métricas y simulaciones | Validar cálculos y supuestos |

### 4.1 Análisis cualitativo

Durante las primeras etapas, la IA se utilizó principalmente para estructurar el producto y proponer visualizaciones.

Posteriormente se utilizó para revisar contratos, implementar pruebas y solucionar errores.

En el cierre se orientó a la recuperación de evidencias, mantenimiento, documentación viva y cálculo de métricas.

El equipo conserva la responsabilidad de revisar el contenido y comprobar que las recomendaciones sean compatibles con el proyecto.

### 4.2 Limitaciones

Los registros B1, B2, B3 y B4 contienen fragmentos literales y reconstrucciones identificadas como tales.

No se presenta un conteo completo de prompts históricos porque no existe una transcripción íntegra de todas las conversaciones.

### 4.3 Evidencias

- prompts/B1.md
- prompts/B2.md
- prompts/B3.md
- prompts/B4.md
- contrato-prompt.md
- investigacion/00-sdlc-genai.md

## 5. Guía de calificación y evidencias

### Entregable 1 — Planeación y diseño

| Criterio | Evidencia |
|---|---|
| URL publicada | README.md |
| Objetivo cuantitativo | negocio.md |
| Contrato del prompt | contrato-prompt.md |
| Preguntas y fichas visuales | graficas.md |
| Cierre de retroalimentación | docs/cierre-observaciones.md |
| Registro de IA | prompts/B1.md |

### Entregable 2 — Datos e integración continua

| Criterio | Evidencia |
|---|---|
| Investigación SDLC | investigacion/00-sdlc-genai.md |
| Contrato de datos | contrato-datos.md |
| Validación de tipos | core/contract.py |
| Validación visible | app.py |
| Tabla declarada y procedencia | core/flight_table.py y app.py |
| Pipeline automatizado | .github/workflows/validar-datos.yml |
| Prueba roja y verde | README.md y sección 2.5 |
| Ideas individuales | ideas/ |
| Registro de IA | prompts/B2.md |

La autoría y los compromisos individuales deben comprobarse mediante aportaciones auténticas de cada integrante.

### Entregable 3 — Diseño y accesibilidad

| Criterio | Evidencia |
|---|---|
| Pregunta por visualización | graficas.md y ui/component/index.html |
| Contraste WCAG | scripts/verificar_contraste.py |
| Automatización de contraste | .github/workflows/contraste.yml |
| Jerarquía visual | docs/entregable-3.md |
| Paleta inclusiva | ui/theme.py y ui/component/index.html |
| Estado vacío | app.py |
| Controles interactivos | ui/component/index.html |
| Matriz de acceso | acceso.md |
| Pruebas de permisos | tests/test_permissions.py |
| Registro de IA | prompts/B3.md |

### Entregable 4 — Métricas y mantenimiento

| Criterio | Evidencia |
|---|---|
| Métricas de producto | Sección 1 de este documento |
| Métricas del pipeline | Sección 2 de este documento |
| Design Thinking | Sección 3 de este documento |
| Análisis de prompts | Sección 4 de este documento |
| Guía de calificación | Sección 5 de este documento |
| Documentación viva | Sección 6 de este documento |
| Investigación de métricas | investigacion/04-metricas.md |
| Registro de IA | prompts/B4.md |
| Generador de documentación | scripts/generar_docs.py |
| Configuración MkDocs | mkdocs.yml |
| Publicación automatizada | .github/workflows/documentacion.yml |

### Verificación de criterios binarios

| Criterio | Evidencia técnica | Comprobación final |
|---|---|---|
| URL accesible sin sesión | README.md | Probar en incógnito y otra computadora |
| Tipos numéricos correctos | Contrato y validación | Comprobar en aplicación publicada |
| Tabla declarada | column_order y hide_index | Comprobar orden y procedencia |
| Pregunta por gráfica | Fichas y títulos | Revisar gráficas publicadas |
| Contraste WCAG | Corridas roja y verde | Confirmar versión final |
| Estado vacío | st.stop() | Probar sin seleccionar archivo |
| Cumplimiento simultáneo | Versión final en main | Ejecutar revisión conjunta |

## 6. Documentación viva y publicación

### 6.1 Sitio de documentación

https://moisesc27.github.io/M4C-Entregable-3-del-m-dulo/

Esta es la URL configurada para el sitio. Su disponibilidad debe comprobarse después de ejecutar el workflow de publicación.

### 6.2 Arquitectura

El sistema de documentación utiliza:

- Markdown como fuente.
- Python para generar la estructura documental.
- MkDocs para construir el sitio estático.
- GitHub Actions para automatizar la construcción.
- GitHub Pages para publicar la documentación.

### 6.3 Flujo de actualización

1. Se modifica un documento del repositorio.
2. Se registra un commit en main.
3. GitHub Actions ejecuta el generador.
4. MkDocs construye el sitio.
5. GitHub Pages publica la versión generada.
6. Se verifica la disponibilidad del sitio.

### 6.4 Protección de información

La generación utiliza una lista explícita de documentos autorizados.

No se incorporan automáticamente datasets, entornos virtuales, archivos de configuración privada ni secretos.

Los documentos y evidencias seleccionados deben revisarse antes de publicarse para evitar información sensible.

### 6.5 Conclusión

AIRLINCOLN integra análisis de datos, modelos de clasificación, simulación de sobreventa, accesibilidad y mecanismos de integración continua en un producto orientado a decisiones de negocio.

La recuperación de los entregables anteriores permitió fortalecer la trazabilidad del proyecto y establecer una línea base cuantitativa.

Las pruebas automatizadas y las pruebas negativas aportan evidencia de que los controles técnicos detectan errores específicos.

La documentación viva facilita consultar el funcionamiento del producto, reproducir sus validaciones y mantener actualizadas las evidencias.

Los resultados simulados constituyen una referencia para apoyar decisiones, pero no deben interpretarse como resultados financieros u operativos reales.

El cierre definitivo requiere comprobar el sitio de documentación, el dashboard publicado y las aportaciones individuales del equipo.


---

## Actualización final de métricas y publicación

**Fecha de corte:** 30 de noviembre de 2026.

### Resultados actualizados del pipeline

| Indicador | Resultado |
|---|---:|
| Ejecuciones registradas | 41 |
| Ejecuciones exitosas | 38 |
| Ejecuciones fallidas | 3 |
| Fallos intencionales | 2 |
| Tasa de éxito de ejecuciones | 92.68% |
| Tasa de fallo de ejecuciones | 7.32% |

Estos resultados actualizan la medición anterior de 38 ejecuciones.

### Cuatro métricas de mantenimiento y despliegue

Ventana de observación: 25 al 30 de noviembre de 2026,
con corte posterior a la primera publicación de GitHub Pages.

| Métrica | Resultado | Implicación |
|---|---|---|
| Frecuencia de despliegue de documentación | 1 publicación exitosa en la ventana de 6 días | El equipo cuenta con un mecanismo automatizado de publicación. |
| Tiempo commit a despliegue | No determinable por inconsistencia de timestamps. Tiempo de ejecución del workflow: 33 segundos. | Se requiere sincronizar los relojes para medir correctamente el tiempo de entrega. |
| Tasa de fallo de ejecuciones | 7.32% (3 de 41) | Los controles detectan errores. Dos fallos fueron provocados intencionalmente. |
| Tiempo de restauración de pruebas controladas | 32.5 segundos en promedio | Los controles permiten comprobar rápidamente la recuperación de datos y contraste. |

La tasa de fallo del workflow de publicación de documentación
fue de 0 de 1 ejecuciones observadas.

Este resultado tiene una muestra insuficiente para establecer
la confiabilidad futura del sistema.

### Evidencia de publicación efectiva

- Commit: bd8da3c.
- Inicio del workflow: 30/11/2026, 17:46:20.
- Finalización del workflow: 30/11/2026, 17:46:53.
- Duración: 33 segundos.
- Resultado: exitoso.
- Zona horaria: America/Mexico_City.

Corrida de publicación:

https://github.com/MoisesC27/M4C-Entregable-3-del-m-dulo/actions/runs/46539545549

Sitio publicado y abierto correctamente:

https://moisesc27.github.io/M4C-Entregable-3-del-m-dulo/

### Limitaciones de la medición

La hora del commit reportada por Git fue 17:47:07,
posterior por 14 segundos a la finalización registrada
por GitHub Actions.

Por esta inconsistencia no se utiliza dicha diferencia
como tiempo válido de commit a despliegue.

Las métricas de GitHub Pages corresponden a la publicación
de documentación y no certifican los tiempos de despliegue
de Streamlit Cloud.

Las recuperaciones de 59 y 6 segundos corresponden a pruebas
controladas y no a incidentes reales de producción.

### Resultado del cierre técnico

La documentación viva fue construida y publicada exitosamente.

Los tres workflows correspondientes al commit bd8da3c
obtuvieron resultados satisfactorios:

- Validar datos del tablero.
- Verificar contraste WCAG.
- Publicar documentación viva.

La publicación permite consultar los objetivos, contratos,
investigaciones, métricas y evidencias del producto desde
un sitio web independiente de Streamlit.


## Anexo: verificación de la tabla declarada

Fecha de verificación: 30 de noviembre de 2026.

Se comprobó visualmente la revisión de tipos y el contrato de
datos en la aplicación publicada en Streamlit.

El archivo Excel analizado presentó 18 de 18 columnas correctas,
10,000 registros válidos y cero registros excluidos.

La tabla del contrato permite consultar el nombre, tipo, unidad,
origen y significado de los valores vacíos de cada variable.

### Evidencias visuales

![Tabla declarada](Evidencias/tabla-declarada.png)

![Tabla declarada en Laura](Evidencias/tabla-declarada-laura.png)


## Anexo: validación del estado vacío

Fecha de verificación: 30 de noviembre de 2026.

Se comprobó el comportamiento de la aplicación cuando
no existe un documento seleccionado.

La aplicación muestra un mensaje que solicita seleccionar
un archivo Excel o CSV, o utilizar el archivo de ejemplo.

La ejecución se detiene mediante `st.stop()` en app.py,
evitando generar indicadores, predicciones o gráficas
sin datos válidos.

También se verificó la existencia de controles que detienen
la ejecución cuando el archivo no cumple el contrato.

### Evidencia visual

![Estado vacío](Evidencias/estado-vacio.png)

### Evidencia de implementación

- `app.py`: mensaje de orientación y detención de ejecución.
- `app.py`: validación del contrato de datos.
- `app.py`: declaración del orden de columnas mediante column_order.
- `app.py`: ocultamiento del índice mediante hide_index=True.


## Anexo: optimización del umbral de alertas

Fecha: 30 de noviembre de 2026.

El modelo seleccionado fue Regresión Logística.

Se evaluó el comportamiento del modelo sobre 1,000 registros
del conjunto de prueba, de los cuales 100 correspondieron
a pasajeros que no se presentaron.

Inicialmente se utilizó un umbral operativo de 0.80.
Aunque la precisión fue satisfactoria, el recall no alcanzó
la meta establecida.

### Selección del nuevo umbral

Se evaluaron umbrales entre 0.05 y 0.90 utilizando
exclusivamente el conjunto de validación.

Se seleccionó el umbral de 0.26 considerando el cumplimiento
de las metas de recall y precisión, además del F1 Score.

### Resultados en validación

| Indicador | Resultado |
|---|---:|
| Umbral seleccionado | 0.26 |
| Recall | 63.00% |
| Precision | 61.17% |

### Comparación en el conjunto de prueba

| Indicador | Meta | Umbral 0.80 | Umbral 0.26 |
|---|---:|---:|---:|
| Recall | Mínimo 60% | 24.00% | 65.00% |
| Precision | Mínimo 55% | 82.76% | 61.90% |
| F1 Score | Maximizar | 37.21% | 63.41% |

### Matriz de confusión con el umbral seleccionado

| Indicador | Cantidad |
|---|---:|
| Verdaderos positivos | 65 |
| Falsos positivos | 40 |
| Falsos negativos | 35 |
| Verdaderos negativos | 860 |

### Interpretación de negocio

El nuevo umbral permite identificar una mayor proporción
de pasajeros con riesgo de no presentarse.

Aunque aumenta la cantidad de falsas alertas, se conserva
una precisión superior a la meta mínima establecida.

Ambas metas se cumplen en el conjunto de prueba analizado.

La recomendación es utilizar 0.26 como umbral operativo
inicial y monitorear su comportamiento con datos nuevos.

### Reproducibilidad

Los resultados pueden reproducirse mediante:

    python scripts/metricas_alertas.py

### Limitaciones

Los resultados corresponden al dataset histórico y no
garantizan el mismo rendimiento en vuelos futuros.

El umbral fue seleccionado con validación y evaluado
posteriormente en prueba.


## Cierre de las métricas de mantenimiento y despliegue

Fecha de medición: 30 de noviembre de 2026.

| Indicador | Resultado |
|---|---:|
| Ejecuciones de CI registradas | 65 |
| Ejecuciones exitosas | 62 |
| Ejecuciones fallidas | 3 |
| Tasa de éxito de CI | 95.38% |
| Tasa de fallo de CI | 4.62% |
| Fallos intencionales | 2 |
| Publicaciones exitosas de documentación | 9 |
| Tiempo promedio válido de commit a publicación | 39 segundos |
| Recuperación promedio de pruebas controladas | 32.5 segundos |

### Evidencia de despliegue efectivo

| Commit | Tiempo commit a publicación |
|---|---:|
| ac4f83e | 39 segundos |
| f050fbb | 39 segundos |

Se consultaron nueve despliegues de GitHub Pages.

Dos mediciones presentaron intervalos temporales válidos.
Las siete restantes fueron descartadas debido a
inconsistencias entre los timestamps.

El promedio corresponde exclusivamente a las dos
mediciones válidas.

La tasa de fallo corresponde a ejecuciones de integración
continua y no a incidentes de producción.

La medición de despliegue corresponde a GitHub Pages,
no a Streamlit Cloud.

### Decisión de mantenimiento

Mantener las validaciones automatizadas, sincronizar
los relojes de desarrollo, conservar las evidencias
de publicación y actualizar periódicamente las métricas.


## Validación final de la restricción de sobreventa

Se incorporó una restricción máxima del 10% de riesgo
de negar abordaje en el simulador de Laura.

| Indicador | Antes | Después |
|---|---:|---:|
| Boletos adicionales | 30 | 28 |
| Boletos totales | 210 | 208 |
| Capacidad del avión | 180 | 180 |
| Riesgo de negar abordaje | 15.9% | 7.0% |
| Ahorro esperado | $58,840 | $57,350 |
| Cumplimiento del límite del 10% | No | Sí |

La nueva recomendación prioriza el equilibrio entre
el beneficio económico y el riesgo para los pasajeros.

Los resultados corresponden a un escenario simulado,
no a resultados operativos reales.

### Evidencia visual

![Sobreventa con riesgo controlado](Evidencias/sobreventa-riesgo-controlado.png)

### Evidencia original del diseño

[Presentación original del 21 de octubre](Evidencias/mockup-original-octubre.pdf)
### Evidencia del historial de prompts

El historial verificable de incorporación y modificación
de los registros se encuentra en:

[Historial de prompts](trazabilidad-prompts.md).