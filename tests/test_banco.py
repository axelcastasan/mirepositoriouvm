import threading

import banco


def test_semaforo_permite_un_cliente_a_la_vez(monkeypatch):
    dentro = 0
    maximo = 0
    candado = threading.Lock()

    def sleep_falso(_segundos):
        nonlocal dentro, maximo
        with candado:
            dentro += 1
            maximo = max(maximo, dentro)
        threading.Event().wait(0.01)
        with candado:
            dentro -= 1

    monkeypatch.setattr(banco.time, "sleep", sleep_falso)
    banco.simular(clientes=5, espera=0)
    assert maximo == 1


def test_todos_los_clientes_son_atendidos(capsys):
    banco.simular(clientes=3, espera=0)
    salida = capsys.readouterr().out
    for i in range(3):
        assert f"Cliente {i} ha salido del banco" in salida