
import pytest

from core import settings


@pytest.mark.parametrize("usuario", ["laura", "armando", "publico"])
def test_usuario_sin_permiso(monkeypatch, tmp_path, usuario):
    archivo = tmp_path / "configuracion.json"
    monkeypatch.setattr(settings, "FILE", archivo)

    with pytest.raises(PermissionError):
        settings.set_threshold(
            "dataset_prueba",
            0.65,
            usuario,
            "30/11/2026"
        )

    assert not archivo.exists()


def test_anna_puede_modificar_umbral(monkeypatch, tmp_path):
    archivo = tmp_path / "configuracion.json"
    monkeypatch.setattr(settings, "FILE", archivo)

    settings.set_threshold(
        "dataset_prueba",
        0.65,
        "anna",
        "30/11/2026"
    )

    resultado = settings.get_threshold("dataset_prueba")

    assert resultado["umbral"] == 0.65
    assert resultado["por"] == "anna"


@pytest.mark.parametrize("usuario", ["laura", "armando"])
def test_usuario_no_altera_umbral_existente(
    monkeypatch, tmp_path, usuario
):
    archivo = tmp_path / "configuracion.json"
    monkeypatch.setattr(settings, "FILE", archivo)

    settings.set_threshold(
        "dataset_prueba",
        0.80,
        "anna",
        "30/11/2026"
    )

    with pytest.raises(PermissionError):
        settings.set_threshold(
            "dataset_prueba",
            0.50,
            usuario,
            "30/11/2026"
        )

    resultado = settings.get_threshold("dataset_prueba")

    assert resultado["umbral"] == 0.80
    assert resultado["por"] == "anna"
