import pytest

from arearec import area_rectangulo


@pytest.mark.parametrize(
    "base, altura, esperado",
    [(5, 10, 50), (0, 7, 0), (2.5, 4, 10.0), (1, 1, 1)],
)
def test_area_rectangulo(base, altura, esperado):
    assert area_rectangulo(base, altura) == esperado