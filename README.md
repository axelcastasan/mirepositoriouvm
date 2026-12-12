# mirepositoriouvm

[![CI](https://github.com/axelcastasan/mirepositoriouvm/actions/workflows/ci.yml/badge.svg)](https://github.com/axelcastasan/mirepositoriouvm/actions/workflows/ci.yml)

Mi repositorio de UVM: ejercicios de Python (funciones, archivos, hilos con semáforos y un menú de comandos).

## Pruebas automatizadas

Cada push ejecuta en GitHub Actions las pruebas con pytest en Python 3.10, 3.11 y 3.12, con lint (ruff) y reporte de cobertura.

```bash
pip install -r requirements-dev.txt
pytest -v --cov=.
```