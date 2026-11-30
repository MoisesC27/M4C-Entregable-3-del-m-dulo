
# Control de acceso — AIRLINCOLN

**Equipo:** 4
**Fecha:** 30 de noviembre de 2026.

## 1. Objetivo

Proteger las operaciones sensibles del dashboard y diferenciar
las funciones disponibles según las responsabilidades de cada usuario.

## 2. Autenticación

La aplicación utiliza usuarios configurados mediante Streamlit Secrets.

Las contraseñas se verifican mediante PBKDF2-SHA256 con una sal
individual y 200,000 iteraciones.

Las credenciales privadas no deben almacenarse en GitHub.

## 3. Matriz funcional de acceso

| Función | Laura | Armando | Anna |
|---|---|---|---|
| Iniciar sesión | Sí | Sí | Sí |
| Seleccionar datos | Sí | Sí | Sí |
| Simulador de sobreventa | Sí | No | No |
| Calendario de vuelos | Sí | No | No |
| Tabla declarada de tipos de vuelo | Sí | No | No |
| Priorización de contactos | No | Sí | No |
| Análisis de segmentos | No | Sí | No |
| Evaluación de modelos | No | No | Sí |
| Operación y calidad | No | No | Sí |
| Modificar el umbral oficial | No | No | Sí |

La matriz describe la distribución funcional prevista en la interfaz.
La autorización de cada operación sensible debe comprobarse
también en el servidor.

## 4. Autorización del umbral

El umbral recomendado es 0.80.

La función set_threshold de core/settings.py rechaza cualquier
solicitud cuyo usuario sea diferente de anna mediante PermissionError.

La aplicación también comprueba el usuario autenticado antes
de ejecutar dicha operación.

## 5. Pruebas de autorización

Las pruebas automatizadas se encuentran en:

tests/test_permissions.py

Casos evaluados:

- Laura intenta modificar el umbral.
- Armando intenta modificar el umbral.
- Un usuario público intenta modificar el umbral.
- Anna realiza una modificación autorizada.
- Laura intenta alterar un umbral previamente establecido.
- Armando intenta alterar un umbral previamente establecido.

Los resultados se verifican mediante pytest y GitHub Actions.

## 6. Protección de información

- Mantener las credenciales fuera del repositorio.
- Priorizar resultados agregados.
- Aplicar restricciones a las consultas individuales.
- Evitar la publicación de información personal real.
- Suprimir grupos pequeños cuando corresponda.
- Utilizar únicamente conjuntos de datos autorizados.

## 7. Limitaciones

El sistema de autenticación activo utiliza core/auth.py.

El módulo core/security.py contiene mecanismos adicionales de
autorización, seudonimización y supresión de grupos pequeños.
Su existencia no demuestra que todas las funciones estén
integradas en el flujo activo del dashboard.

La separación visual de perfiles no sustituye la autorización
del servidor.

Las pruebas del umbral no constituyen una auditoría integral
de seguridad.

La persistencia de configuración utiliza almacenamiento local,
por lo que su conservación en un entorno cloud depende de
las características del despliegue.

## 8. Evidencias

- app.py
- core/auth.py
- core/security.py
- core/settings.py
- tests/test_permissions.py
- docs/entregable-3.md
- .github/workflows/validar-datos.yml
