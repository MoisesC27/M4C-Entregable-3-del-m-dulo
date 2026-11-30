https://airlincoln-entregable3.streamlit.app/

# Air Lincoln · Inteligencia de No-show (Streamlit)

## Ejecutar en Visual Studio Code (Windows)

En la terminal, dentro de esta carpeta:

```powershell
python -m venv .venv                                   # solo la primera vez (omitir si .venv ya existe)
.venv\Scripts\python.exe -m pip install -r requirements.txt
.venv\Scripts\python.exe -m streamlit run app.py
```

La primera carga entrena los 5 modelos (≈20 s); después queda en caché.

Pruebas de cálculo: `.venv\Scripts\python.exe -m pip install pytest` y luego `.venv\Scripts\python.exe -m pytest -q`

## Estructura

| Carpeta | Contenido |
|---|---|
| `app.py` | Entrada: encabezado global, selector de perfil y manejo de errores |
| `core/` | Datos, modelos, simulador de sobreventa, calidad, reglas de intervención, seguridad y textos |
| `ui/` | Tema oscuro, componentes, gráficas Plotly y estado de sesión |
| `views/` | Laura, Armando, Anna y Acerca del producto |
| `data/` | `AIRLINCOLNDATA2.csv` (y opcionalmente `particion.csv` con la partición oficial) |
| `tests/` | Pruebas de consistencia numérica |

## Inicio de sesión (opcional)

Sin configuración la app funciona como vista pública (solo agregados). Para activar OIDC, roles y seudónimos,
copia `.streamlit/secrets.toml.example` como `.streamlit/secrets.toml` y complétalo. En Streamlit Community Cloud,
pega el contenido en *Settings → Secrets*.

## Pipeline de validación de datos (Entregable 2)

En cada push y pull request, GitHub Actions (`.github/workflows/validar-datos.yml`):
1. valida `data/AIRLINCOLNDATA2.csv` contra el contrato (`python scripts/validar_datos.py`);
2. corre las pruebas (`python -m pytest -q`).

Si el dato se rompe (texto en una columna numérica, código fuera de rango, columna faltante, variable derivada incoherente), la corrida queda en rojo y el cambio se detiene. El contrato está en [`contrato-datos.md`](contrato-datos.md).

### Evidencia de validación y corrección del pipeline

**Validación automática WCAG**

Se implementó un workflow de GitHub Actions para verificar los contrastes de color del dashboard.

La primera ejecución presentó un error de configuración: `No event triggers defined in on`. El workflow fue corregido y las ejecuciones posteriores finalizaron correctamente.

**Ejecución aprobada:**
[Ver GitHub Actions WCAG #8](https://github.com/MoisesC27/M4C-Entregable-3-del-m-dulo/actions/runs/45736483277)

**Error inicial de configuración:**
[Ver GitHub Actions WCAG #1](https://github.com/MoisesC27/M4C-Entregable-3-del-m-dulo/actions/runs/45721594481)

**Validación de datos**

El proyecto incluye validaciones de estructura, tipos de datos y valores antes de utilizar los archivos en el dashboard.

Se documentó un caso de prueba que consiste en cambiar un valor `0` por el texto `abc` en la columna `No_Show`, utilizando la rama `prueba-dato-roto`.

Aunque se describió el procedimiento, todavía no se ha verificado en este repositorio una ejecución fallida específica que demuestre el rechazo automático de ese dato.

**Conclusión:** La validación automatizada de contraste WCAG tiene ejecuciones aprobadas. La evidencia de rechazo de datos incorrectos mediante GitHub Actions queda pendiente de verificación.


**Conclusión:** El pipeline de contraste WCAG cuenta con ejecuciones aprobadas. La evidencia de rechazo automático de datos incorrectos queda pendiente de verificación.

Cómo se rompió a propósito:
1. Rama `prueba-dato-roto`: en la fila 6 del CSV, `No_Show` se cambió de `0` a `abc`.
2. Push → la acción falló con «No_Show: 1 valores con texto en una columna numérica».
3. Se borró la rama; `main` sigue en verde.

## Evidencia de validación del contrato de datos

Fecha de verificación: 30 de noviembre de 2026.

Para comprobar que el pipeline detecta modificaciones incorrectas
en el dataset, se realizó una prueba controlada en la rama
`prueba-dato-roto-e4`, sin modificar la rama principal.

| Prueba | Commit | Resultado | Duración |
|---|---|---|---|
| Validación del dataset original | `30f889f` | Correcto | 39 s |
| Introducción intencional de texto en No_Show | `06f3323` | Fallo esperado | 39 s |
| Restauración del dataset original | `cec31f5` | Correcto | 55 s |

### Resultado de la prueba negativa

Se sustituyó un valor numérico de la columna No_Show por
ERROR_PRUEBA.

El pipeline detectó correctamente:

- Una columna numérica con un valor de texto incorrecto.
- Un registro inválido.
- 9,999 registros válidos durante la prueba.
- Incumplimiento del contrato de datos.

Después de restaurar el archivo original, el pipeline volvió
a aprobar la validación.

La prueba se realizó en una rama independiente que no fue
integrada a main.

Historial de ejecuciones:
https://github.com/MoisesC27/M4C-Entregable-3-del-m-dulo/actions

Esta evidencia demuestra que el pipeline detecta datos incorrectos
y produce un resultado fallido en lugar de aprobarlos silenciosamente.

### Ligas directas de validacion

- Corrida roja: https://github.com/MoisesC27/M4C-Entregable-3-del-m-dulo/actions/runs/46533973772
- Corrida verde: https://github.com/MoisesC27/M4C-Entregable-3-del-m-dulo/actions/runs/46534083192


## Documentación viva — Entregable 4

Sitio de documentación:

https://moisesc27.github.io/M4C-Entregable-3-del-m-dulo/

La documentación se genera automáticamente mediante
MkDocs y GitHub Actions a partir de los archivos del
repositorio.

### Recursos del proyecto

- [Entregable 4](docs/entregable-4.md)
- [Objetivo de negocio](negocio.md)
- [Contrato de datos](contrato-datos.md)
- [Fichas de visualizaciones](graficas.md)
- [Control de acceso](acceso.md)
- [Investigación de métricas](investigacion/04-metricas.md)
- [Registro de prompts B4](prompts/B4.md)

### Evidencias de contraste WCAG

- [Corrida roja intencional](https://github.com/MoisesC27/M4C-Entregable-3-del-m-dulo/actions/runs/46536530252)
- [Corrida verde de restauración](https://github.com/MoisesC27/M4C-Entregable-3-del-m-dulo/actions/runs/46536543479)
- [Validación de la rama principal](https://github.com/MoisesC27/M4C-Entregable-3-del-m-dulo/actions/runs/46536483494)

### Generar documentación localmente

```bash
python -m pip install mkdocs mkdocs-material
python scripts/generar_docs.py
python -m mkdocs build
python -m mkdocs serve
```

### Reproducir métricas de producto

```bash
python scripts/metricas_producto.py
```

## Evidencia de publicación de documentación viva

Fecha: 30 de noviembre de 2026.

- [Sitio de documentación publicado](https://moisesc27.github.io/M4C-Entregable-3-del-m-dulo/)
- [Workflow exitoso de publicación](https://github.com/MoisesC27/M4C-Entregable-3-del-m-dulo/actions/runs/46539545549)
- [Documento final del Entregable 4](docs/entregable-4.md)

La primera publicación automatizada se completó en
33 segundos mediante GitHub Actions.

Al corte de la medición se registraron 41 ejecuciones,
38 exitosas y 3 fallidas, incluyendo dos pruebas
negativas intencionales.

El sitio de documentación se actualiza automáticamente
cuando se publican cambios en la rama main.
