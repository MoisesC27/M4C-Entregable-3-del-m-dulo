"""Sincroniza las paletas del dashboard desde estilos.py."""

import sys
import re
from pathlib import Path
from pprint import pformat

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from estilos import COLORS, LIGHT, DARK


def sincronizar_python():
    ruta = ROOT / "ui/theme.py"
    texto = ruta.read_text(encoding="utf-8")

    texto, cantidad = re.subn(
        r"(?ms)^COLORS\s*=\s*\{.*?^\}",
        lambda _: "COLORS = " + pformat(COLORS, sort_dicts=False),
        texto,
        count=1
    )

    if cantidad != 1:
        raise ValueError("No se encontro la paleta Python")

    ruta.write_text(texto, encoding="utf-8")


def sincronizar_html(ruta):
    texto = ruta.read_text(encoding="utf-8")

    temas = [
        (r":root\s*\{([^{}]*)\}", LIGHT),
        (r':root\[data-theme=["\']dark["\']\]\s*\{([^{}]*)\}', DARK),
    ]

    for patron, colores in temas:

        def actualizar(coincidencia):
            bloque = coincidencia.group(0)

            for nombre, color in colores.items():
                bloque = re.sub(
                    rf"(--{re.escape(nombre)}\s*:\s*)#[0-9a-fA-F]{{6}}",
                    lambda m: m.group(1) + color,
                    bloque
                )

            return bloque

        texto, cantidad = re.subn(
            patron, actualizar, texto, count=1
        )

        if cantidad != 1:
            raise ValueError(f"No se encontro el tema en {ruta}")

    ruta.write_text(texto, encoding="utf-8")


sincronizar_python()
sincronizar_html(ROOT / "ui/component/index.html")

print("Paletas sincronizadas desde estilos.py")