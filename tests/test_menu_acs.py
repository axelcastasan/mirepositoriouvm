import pytest

import menu_acs


@pytest.mark.parametrize(
    "opcion, comando",
    [("1", "ls"), ("3", "cat menu.py"), ("7", "pwd")],
)
def test_opcion_ejecuta_comando(monkeypatch, opcion, comando):
    ejecutados = []
    entradas = iter([opcion, "8"])
    monkeypatch.setattr("builtins.input", lambda _: next(entradas))
    monkeypatch.setattr(menu_acs, "ejecuta_comando", ejecutados.append)
    menu_acs.main()
    assert ejecutados == [comando]


def test_opcion_invalida(monkeypatch, capsys):
    entradas = iter(["9", "8"])
    monkeypatch.setattr("builtins.input", lambda _: next(entradas))
    monkeypatch.setattr(menu_acs, "ejecuta_comando", lambda c: None)
    menu_acs.main()
    assert "Opción no válida" in capsys.readouterr().out