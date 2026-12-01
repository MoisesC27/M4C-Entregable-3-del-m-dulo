
https://airlincoln-entregable3.streamlit.app/

# Air Lincoln · Inteligencia de No-Show (Streamlit)

**Equipo 4 | Proyecto final del módulo**

## Descripción del producto

AIRLINCOLN es un dashboard interactivo que utiliza análisis de datos,
modelos de aprendizaje automático y simulación de escenarios para
apoyar decisiones relacionadas con el No-Show y la sobreventa de vuelos.

El producto considera tres perfiles:

- **Laura:** planificación y estrategias de sobreventa.
- **Armando:** experiencia del pasajero y acciones preventivas.
- **Anna:** operación, calidad de datos y evaluación de modelos.

## Recursos principales

| Recurso | Enlace |
|---|---|
| Dashboard publicado | [Streamlit](https://airlincoln-entregable3.streamlit.app/) |
| Documentación viva | [GitHub Pages](https://moisesc27.github.io/M4C-Entregable-3-del-m-dulo/) |
| Documento final | [Entregable 4](docs/entregable-4.md) |
| Validaciones automatizadas | [GitHub Actions](https://github.com/MoisesC27/M4C-Entregable-3-del-m-dulo/actions) |

## Resultados principales

### Línea base histórica

| Indicador | Resultado |
|---|---:|
| Registros históricos | 10,000 |
| Clientes únicos | 9,994 |
| Registros con No-Show | 998 |
| Registros con asistencia | 9,002 |
| Tasa histórica de No-Show | 9.98% |
| Columnas numéricas validadas | 16 |

### Resultados del escenario simulado

| Indicador | Resultado |
|---|---:|
| Capacidad de referencia | 180 asientos |
| Boletos adicionales recomendados | 14 |
| Costo esperado sin sobreventa | $44,910.00 MXN |
| Costo esperado con sobreventa | $15,327.37 MXN |
| Ahorro esperado | $29,582.63 MXN |
| Reducción de asientos vacíos | 69.22% |
| Probabilidad de negar abordaje | 7.66% |

Los resultados anteriores corresponden a una simulación bajo los
supuestos documentados en el Entregable 4. No representan ahorros
financieros reales ni resultados operativos de una aerolínea.

## Ejecutar en Visual Studio Code (Windows)

En la terminal, dentro de la carpeta del proyecto:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m streamlit run app.py
```

La creación del entorno virtual solamente es necesaria la primera vez.

La primera carga puede requerir tiempo adicional debido al
entrenamiento de los modelos. Las cargas posteriores aprovechan
los mecanismos de caché de la aplicación.

## Estructura del repositorio

| Archivo o carpeta | Contenido |
|---|---|
| `app.py` | Aplicación principal, navegación y manejo de estados |
| `core/` | Datos, modelos, simulación, calidad y seguridad |
| `ui/` | Componentes visuales, gráficas, estilos y estado |
| `views/` | Vistas de Laura, Armando, Anna y descripción del producto |
| `data/` | Dataset y archivos de referencia |
| `tests/` | Pruebas automatizadas |
| `scripts/` | Validación, contraste, métricas y documentación |
| `docs/` | Documentación de los entregables y evidencias |
| `investigacion/` | Investigaciones del módulo |
| `prompts/` | Registros de uso de inteligencia artificial |
| `ideas/` | Propuestas individuales y compromisos de mantenimiento |
| `.github/workflows/` | Automatización de validaciones y publicación |
| `.streamlit/` | Configuración de Streamlit |
| `mkdocs.yml` | Configuración de documentación viva |
| `negocio.md` | Objetivo y línea base cuantitativa |
| `contrato-datos.md` | Contrato y reglas de calidad de datos |
| `contrato-prompt.md` | Contrato del prompt |
| `graficas.md` | Fichas metodológicas de visualizaciones |
| `acceso.md` | Matriz y reglas de acceso |

## Autenticación y control de acceso

La aplicación contempla perfiles diferenciados para Laura,
Armando y Anna.

La configuración de usuarios se realiza mediante Streamlit Secrets.

Para configurar usuarios localmente, consultar:

- `.streamlit/secrets.toml.example`
- `scripts/crear_usuario.py`
- `core/auth.py`
- `acceso.md`

Las contraseñas se protegen mediante PBKDF2-SHA256.

Los secretos se mantienen fuera del control de versiones.

La modificación del umbral oficial está reservada al perfil de Anna.
Las pruebas automatizadas comprueban que los usuarios no autorizados
no pueden modificarlo.

## Entregable 1 — Planeación y diseño

- [Objetivo de negocio](negocio.md)
- [Contrato del prompt](contrato-prompt.md)
- [Fichas de visualizaciones](graficas.md)
- [Cierre de observaciones](docs/cierre-observaciones.md)
- [Registro de prompts B1](prompts/B1.md)

Se documenta el objetivo cuantitativo del producto, la línea base,
los perfiles de usuario y las decisiones de negocio que facilita
cada visualización.

## Entregable 2 — Datos e integración continua

- [Contrato de datos](contrato-datos.md)
- [Investigación del SDLC](investigacion/00-sdlc-genai.md)
- [Registro de prompts B2](prompts/B2.md)
- [Ideas individuales](ideas/)

### Pipeline de validación de datos

En cada push y pull request, GitHub Actions ejecuta el workflow
`.github/workflows/validar-datos.yml`.

El workflow:

1. Valida `data/AIRLINCOLNDATA2.csv` contra el contrato de datos.
2. Comprueba los tipos y las reglas de calidad.
3. Ejecuta las pruebas automatizadas del proyecto.
4. Reporta un fallo cuando el dataset no cumple las condiciones.

### Evidencia de validación positiva y negativa

Fecha: 30 de noviembre de 2026.

La prueba negativa se realizó en la rama independiente
`prueba-dato-roto-e4`.

| Prueba | Commit | Resultado | Duración |
|---|---|---|---:|
| Validación del dataset original | `30f889f` | Correcto | 39 s |
| Introducción intencional de texto en No_Show | `06f3323` | Fallo esperado | 39 s |
| Restauración del dataset original | `cec31f5` | Correcto | 55 s |

Se sustituyó un valor numérico de la columna `No_Show` por
`ERROR_PRUEBA`.

El pipeline detectó:

- Un valor de texto en una columna numérica.
- Un registro inválido.
- 9,999 registros válidos durante la prueba.
- Incumplimiento del contrato de datos.

Después de restaurar el dataset original, el pipeline volvió
a aprobar la validación.

### Evidencias directas

- [Corrida roja del contrato](https://github.com/MoisesC27/M4C-Entregable-3-del-m-dulo/actions/runs/46533973772)
- [Corrida verde de restauración](https://github.com/MoisesC27/M4C-Entregable-3-del-m-dulo/actions/runs/46534083192)

Las modificaciones incorrectas no se integraron a `main`.

## Entregable 3 — Diseño, accesibilidad y seguridad

- [Documentación del Entregable 3](docs/entregable-3.md)
- [Investigación de jerarquía visual](investigacion/01-jerarquia.md)
- [Investigación de acceso y accesibilidad](investigacion/03-acceso-y-accesibilidad.md)
- [Matriz de acceso](acceso.md)
- [Registro de prompts B3](prompts/B3.md)

### Características del producto

- Preguntas de negocio documentadas para las visualizaciones.
- Jerarquía visual orientada a decisiones.
- Indicadores textuales y símbolos de riesgo.
- Controles interactivos.
- Tabla declarada con procedencia de columnas.
- Manejo del estado vacío.
- Diferenciación de perfiles.
- Validación automatizada de contraste.
- Pruebas de autorización.

### Validación de contraste WCAG

El workflow `.github/workflows/contraste.yml` ejecuta
`scripts/verificar_contraste.py`.

La verificación utiliza los umbrales de contraste correspondientes
a los elementos configurados:

- 4.5:1 para texto normal.
- 3:1 para texto grande y componentes no textuales aplicables.

Se comprobaron 40 combinaciones de contraste configuradas.

También se realizó una prueba negativa en la rama
`prueba-contraste-e4`, introduciendo intencionalmente colores
con contraste insuficiente.

| Prueba | Commit | Resultado |
|---|---|---|
| Contraste incorrecto | `936ee8d` | Fallo esperado |
| Restauración de la paleta | `788ab4d` | Correcto |

### Evidencias de contraste

- [Corrida roja intencional](https://github.com/MoisesC27/M4C-Entregable-3-del-m-dulo/actions/runs/46536530252)
- [Corrida verde de restauración](https://github.com/MoisesC27/M4C-Entregable-3-del-m-dulo/actions/runs/46536543479)
- [Validación de la rama principal](https://github.com/MoisesC27/M4C-Entregable-3-del-m-dulo/actions/runs/46536483494)

Estas pruebas comprueban las combinaciones configuradas y no
constituyen por sí mismas una auditoría integral de accesibilidad.

## Entregable 4 — Métricas y mantenimiento

- [Documento final del Entregable 4](docs/entregable-4.md)
- [Investigación de métricas](investigacion/04-metricas.md)
- [Registro de prompts B4](prompts/B4.md)
- [Documentación viva publicada](https://moisesc27.github.io/M4C-Entregable-3-del-m-dulo/)

El documento final incluye:

1. Métricas del producto frente a la línea base.
2. Métricas del pipeline y mantenimiento.
3. Evolución del mockup al producto mediante Design Thinking.
4. Análisis del uso de inteligencia artificial por etapa del SDLC.
5. Guía de calificación y evidencias.
6. Documentación viva y publicación automatizada.


### Métricas del pipeline

Corte histórico de medición: 30 de noviembre de 2026.

| Indicador | Resultado |
|---|---:|
| Ejecuciones registradas | 65 |
| Ejecuciones exitosas | 62 |
| Ejecuciones fallidas | 3 |
| Fallos intencionales | 2 |
| Tasa de éxito de ejecuciones | 95.38% |
| Tasa de fallo de ejecuciones | 4.62% |
| Publicaciones exitosas de documentación | 9 |
| Tiempo promedio válido de commit a publicación | 39 segundos |
| Tiempo promedio de recuperación controlada | 32.5 segundos |

Las cifras corresponden a un corte histórico y no a
un contador actualizado en tiempo real.

El tiempo promedio de commit a publicación se calculó
sobre dos mediciones válidas. Se descartaron siete
mediciones por inconsistencias temporales.

Las publicaciones corresponden a GitHub Pages y las
fallas registradas a ejecuciones de integración continua,
no necesariamente a incidentes de producción.

El procedimiento completo se encuentra en
[Entregable 4](docs/entregable-4.md).


## Documentación viva

El sitio de documentación se genera mediante MkDocs, Python,
GitHub Actions y GitHub Pages.

Cada modificación publicada en la rama `main` activa el workflow
de construcción y publicación de documentación.

### Evidencia de publicación

- Commit: `bd8da3c`.
- Fecha: 30 de noviembre de 2026.
- Duración del workflow: 33 segundos.
- Resultado: exitoso.

[Corrida exitosa de publicación](https://github.com/MoisesC27/M4C-Entregable-3-del-m-dulo/actions/runs/46539545549)

[Consultar documentación pública](https://moisesc27.github.io/M4C-Entregable-3-del-m-dulo/)

### Generar documentación localmente

```powershell
.\.venv\Scripts\python.exe -m pip install mkdocs mkdocs-material
.\.venv\Scripts\python.exe scripts/generar_docs.py
.\.venv\Scripts\python.exe -m mkdocs build
.\.venv\Scripts\python.exe -m mkdocs serve
```

## Reproducir las validaciones

### Instalar las herramientas de pruebas

```powershell
.\.venv\Scripts\python.exe -m pip install pytest
```

### Validar el contrato de datos

```powershell
.\.venv\Scripts\python.exe scripts/validar_datos.py data/AIRLINCOLNDATA2.csv
```

### Ejecutar las pruebas automatizadas

```powershell
.\.venv\Scripts\python.exe -m pytest -q
```

### Verificar contraste

```powershell
.\.venv\Scripts\python.exe scripts/verificar_contraste.py
```

### Reproducir métricas del producto

```powershell
.\.venv\Scripts\python.exe scripts/metricas_producto.py
```

### Resultados técnicos comprobados

| Validación | Resultado |
|---|---:|
| Registros válidos | 10,000 |
| Columnas numéricas aprobadas | 16 |
| Pruebas automatizadas aprobadas | 26 |
| Pruebas específicas de autorización | 6 |
| Combinaciones de contraste aprobadas | 40 |
| Fichas de visualizaciones | 12 |

## Equipo 4 — Integrantes

| Integrante | Propuesta individual |
|---|---|
| Moisés Castillo Chávez | [Trazabilidad e integración](ideas/A01666921.md) |
| Emiliano Espinoza Machuca | [Incertidumbre estadística](ideas/A01660117.md) |
| Antonio Meneses Cruz | [Monitoreo del modelo](ideas/A01660489.md) |
| Juan José Motta Acosta | [Priorización de acciones preventivas](ideas/A01664840.md) |
| Lizeth Jaqueline Balderas Sánchez | [Comparación visual de escenarios](ideas/A01752246.md) |
| Ana Lucía Cadena Castellanos | [Calidad de datos](ideas/A01659121.md) |

Las propuestas individuales se complementan con los compromisos
de mantenimiento y las contribuciones auténticas registradas
en el historial del repositorio.

## Uso responsable de inteligencia artificial

La inteligencia artificial se utilizó como herramienta de apoyo
durante la planeación, diseño, implementación, pruebas, revisión,
documentación y mantenimiento del proyecto.

Las decisiones de negocio y la validación de los resultados
requieren revisión humana.

Los registros del proceso se encuentran en:

- [B1](prompts/B1.md)
- [B2](prompts/B2.md)
- [B3](prompts/B3.md)
- [B4](prompts/B4.md)

## Conclusión

AIRLINCOLN integra análisis de datos, modelos predictivos,
simulación de sobreventa, accesibilidad y controles automatizados
en un producto orientado a decisiones de negocio.

Las pruebas positivas y negativas del contrato de datos y del
contraste WCAG fueron comprobadas mediante GitHub Actions.

La documentación viva permite consultar los resultados,
reproducir las validaciones y mantener la trazabilidad del proyecto.

Las pruebas negativas se realizaron en ramas independientes,
conservando la estabilidad de la rama principal.

El producto constituye una herramienta académica de apoyo
a decisiones. Sus resultados simulados no sustituyen la
validación operativa con datos reales.


## Resultados finales y cumplimiento de objetivos

Fecha de validación: 30 de noviembre de 2026.

### Desempeño del modelo predictivo

El modelo seleccionado fue Regresión Logística.
Se optimizó el umbral operativo utilizando el conjunto
de validación y se evaluó posteriormente en prueba.

| Indicador | Meta | Resultado | Cumplimiento |
|---|---:|---:|---|
| Recall | ≥60% | 65.00% | Cumple |
| Precision | ≥55% | 61.90% | Cumple |
| F1 Score | Maximizar | 63.41% | Resultado obtenido |
| Umbral operativo | Optimizado | 26% | Implementado |
| Reducción simulada de asientos vacíos | ≥20% | 69.22% | Cumple |
| Riesgo de negar abordaje en escenario de referencia | ≤10% | 7.66% | Cumple |

### Validación del simulador de sobreventa

Se incorporó una restricción máxima del 10% de riesgo
en las recomendaciones del simulador.

| Indicador | Antes | Después |
|---|---:|---:|
| Boletos adicionales | 30 | 28 |
| Riesgo de negar abordaje | 15.9% | 7.0% |
| Ahorro esperado | $58,840 MXN | $57,350 MXN |

Los resultados corresponden a escenarios simulados
y no representan resultados financieros reales.

![Simulador con riesgo controlado](docs/Evidencias/sobreventa-riesgo-controlado.png)

### Reproducir las métricas de alertas

```powershell
.\.venv\Scripts\python.exe scripts/metricas_alertas.py
```

### Validaciones finales del producto

- 10,000 registros válidos.
- 26 pruebas automatizadas aprobadas.
- 40 combinaciones de contraste WCAG aprobadas.
- Tres workflows de GitHub Actions exitosos.
- Documentación viva publicada automáticamente.
- Acceso comprobado desde otra computadora.
- Funcionamiento de los tres perfiles del dashboard.
- Evidencias de accesibilidad y manejo del estado vacío.

### Documentación y trazabilidad

- [Entregable 4](docs/entregable-4.md)
- [Investigación de métricas](investigacion/04-metricas.md)
- [Cierre de retroalimentaciones](docs/cierre-observaciones.md)
- [Documentación viva](https://moisesc27.github.io/M4C-Entregable-3-del-m-dulo/)
- [GitHub Actions](https://github.com/MoisesC27/M4C-Entregable-3-del-m-dulo/actions)
