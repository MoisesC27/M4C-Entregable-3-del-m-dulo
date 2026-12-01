# Metricas actualizadas del pipeline

**Inicio:** 11/25/2026 00:00:00 -06:00

**Fecha y hora de corte:** 11/30/2026 19:49:11 -06:00

Fuente: API de GitHub Actions.

| Indicador | Resultado |
|---|---:|
| Ejecuciones completadas | 83 |
| Ejecuciones exitosas | 79 |
| Ejecuciones fallidas | 4 |
| Otras conclusiones | 0 |
| Tasa de fallo de CI | 4.82 % |
| Publicaciones exitosas de documentacion | 15 |
| Mediciones validas de commit a fin de publicacion | 2 |
| Tiempo promedio de commit a fin de publicacion (s) | 39 |
| Fallos con recuperacion posterior | 4 |
| Tiempo promedio de recuperacion (s) | 144 |

## Evidencia de publicaciones

| Commit | Segundos | Corrida |
|---|---:|---|
| ac4f83e | 39 | [Evidencia](https://github.com/MoisesC27/M4C-Entregable-3-del-m-dulo/actions/runs/46542153206) |
| f050fbb | 39 | [Evidencia](https://github.com/MoisesC27/M4C-Entregable-3-del-m-dulo/actions/runs/46540293795) |

## Evidencia de restauracion

| Workflow | Rama | Segundos | Roja | Verde |
|---|---|---:|---|---|
| Verificar contraste WCAG | main | 227 | [Fallo](https://github.com/MoisesC27/M4C-Entregable-3-del-m-dulo/actions/runs/46554322159) | [Recuperacion](https://github.com/MoisesC27/M4C-Entregable-3-del-m-dulo/actions/runs/46554839633) |
| Verificar contraste WCAG | prueba-contraste-e4 | 6 | [Fallo](https://github.com/MoisesC27/M4C-Entregable-3-del-m-dulo/actions/runs/46536530252) | [Recuperacion](https://github.com/MoisesC27/M4C-Entregable-3-del-m-dulo/actions/runs/46536543479) |
| Validar datos del tablero | prueba-dato-roto-e4 | 59 | [Fallo](https://github.com/MoisesC27/M4C-Entregable-3-del-m-dulo/actions/runs/46533973772) | [Recuperacion](https://github.com/MoisesC27/M4C-Entregable-3-del-m-dulo/actions/runs/46534083192) |
| .github/workflows/contraste.yml | main | 284 | [Fallo](https://github.com/MoisesC27/M4C-Entregable-3-del-m-dulo/actions/runs/45721594481) | [Recuperacion](https://github.com/MoisesC27/M4C-Entregable-3-del-m-dulo/actions/runs/45722187808) |


## Implicaciones para el mantenimiento

La frecuencia de publicación permite evaluar la capacidad
del equipo para mantener actualizada la documentación.

El tiempo entre el commit y la finalización del workflow
de publicación permite estimar la rapidez de entrega
de cambios a GitHub Pages.

La tasa de fallo de integración continua permite identificar
la proporción de ejecuciones que detectaron errores.

El tiempo de restauración permite evaluar la capacidad
del equipo para recuperar un workflow después de un fallo.

## Limitaciones de la medición

Las publicaciones de GitHub Pages corresponden al sitio
de documentación viva.

No equivalen necesariamente a despliegues efectivos
de Streamlit Community Cloud.

La tasa de fallo de CI incluye pruebas negativas controladas
y errores de integración. No representa directamente
la tasa de incidentes de producción.

El tiempo de restauración se mide entre una ejecución
fallida y una ejecución exitosa posterior del mismo
workflow y rama.

Los intervalos negativos entre timestamps se excluyen
de los cálculos de tiempo de publicación.

La medición del despliegue efectivo de Streamlit requiere
registros adicionales de publicación de dicha plataforma.


## Verificación del despliegue de Streamlit

Aplicación publicada:
https://airlincoln-entregable3.streamlit.app/

| Indicador | Evidencia |
|---|---|
| Disponibilidad de la aplicación | Acceso comprobado desde el navegador |
| Repositorio de origen | Rama main |
| Commit desplegado | Pendiente de comprobar |
| Fecha y hora de despliegue | Según registro de Streamlit |
| Tiempo de commit a despliegue | Según timestamps comprobados |

Las métricas de GitHub Actions y GitHub Pages se mantienen
separadas de las métricas de publicación de Streamlit.

No se atribuyen despliegues efectivos ni tiempos de
restauración de producción a eventos que únicamente
corresponden a integración continua o documentación.

## Comprobación final de disponibilidad de Streamlit

Aplicación:
https://airlincoln-entregable3.streamlit.app/

Fecha de medición: 30 de noviembre de 2026.

| Indicador | Resultado |
|---|---|
| Solicitudes HTTP realizadas | 5 |
| Solicitudes exitosas | [RESULTADO]/5 |
| Tiempo promedio de respuesta HTTP | [RESULTADO] segundos |
| Commit local de referencia | [COMMIT] |

### Interpretación

Esta medición permite comprobar la disponibilidad HTTP
de la aplicación publicada durante la revisión final.

Complementa las pruebas funcionales realizadas desde el
navegador y las validaciones de GitHub Actions.

### Alcance

El tiempo de respuesta HTTP no equivale al tiempo de
carga completa del dashboard ni al tiempo de despliegue.

Las métricas históricas del pipeline se obtuvieron de
GitHub Actions, mientras que las publicaciones de
documentación corresponden a GitHub Pages.

No se dispone de un historial completo de los tiempos
de despliegue efectivo de Streamlit Community Cloud,
por lo que estos valores no se estiman ni se inventan.