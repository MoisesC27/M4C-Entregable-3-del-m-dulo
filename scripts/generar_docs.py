
from pathlib import Path
import shutil

ROOT = Path(__file__).resolve().parents[1]
DESTINO = ROOT / "docs_site"

DESTINO.mkdir(exist_ok=True)

archivos = [
    "negocio.md",
    "contrato-prompt.md",
    "contrato-datos.md",
    "graficas.md",
    "acceso.md",
    "docs/cierre-observaciones.md",
    "docs/entregable-3.md",
    "docs/entregable-4.md",
    "investigacion/00-sdlc-genai.md",
    "investigacion/01-jerarquia.md",
    "investigacion/03-acceso-y-accesibilidad.md",
    "investigacion/04-metricas.md",
]

for nombre in archivos:
    origen = ROOT / nombre

    if not origen.is_file():
        raise FileNotFoundError(
            f"Falta el documento: {nombre}"
        )

    shutil.copy2(origen, DESTINO / origen.name)
    print(f"Documento actualizado: {origen.name}")

inicio = """# AIRLINCOLN

## Inteligencia de No-Show

Documentacion tecnica y funcional del Equipo 4.

El proyecto utiliza analitica de datos y modelos de
aprendizaje automatico para apoyar decisiones relacionadas
con las ausencias de pasajeros y la sobreventa de vuelos.

## Recursos

- [Dashboard Streamlit](https://airlincoln-entregable3.streamlit.app/)
- [Repositorio GitHub](https://github.com/MoisesC27/M4C-Entregable-3-del-m-dulo)
- [GitHub Actions](https://github.com/MoisesC27/M4C-Entregable-3-del-m-dulo/actions)

## Contenido

- Objetivos y linea base del negocio.
- Contrato y calidad de datos.
- Fichas de visualizaciones.
- Accesibilidad y control de acceso.
- Evidencias de desarrollo y pruebas.
- Metricas y mantenimiento.

## Actualizacion automatica

Este sitio se genera desde los documentos del repositorio
mediante GitHub Actions y MkDocs.
"""

(DESTINO / "index.md").write_text(
    inicio,
    encoding="utf-8"
)

print("Documentacion generada correctamente.")

# Copiar evidencias visuales al sitio de documentacion
from pathlib import Path
import shutil

raiz = Path(__file__).resolve().parents[1]

origen = raiz / "docs" / "Evidencias"
destino = raiz / "docs_site" / "Evidencias"

if origen.exists():
    shutil.copytree(origen, destino, dirs_exist_ok=True)
    print("Evidencias visuales copiadas correctamente.")
else:
    raise FileNotFoundError("No se encontro la carpeta de evidencias.")

# REPORTES FINALES ADICIONALES
import shutil as _shutil
from pathlib import Path as _Path

_root = _Path(__file__).resolve().parents[1]
_source = _root / "docs"
_target = _root / "docs_site"

_target.mkdir(parents=True, exist_ok=True)

for _name in [
    "trazabilidad-prompts.md",
    "metricas-pipeline-final.md"
]:
    if (_source / _name).is_file():
        _shutil.copy2(
            _source / _name,
            _target / _name
        )

print("Reportes finales copiados correctamente.")
