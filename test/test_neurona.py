import pytest
import sys

sys.path.append("src")

from neurona import crear_neurona, sumar_pesos

@pytest.mark.simple
def test_simple():
    assert sumar_pesos(crear_neurona([1], 1), [1]) == 2

@pytest.mark.pesos_negativos
@pytest.mark.parametrize(
    "pesos, sesgo, entradas, resultado",
    [
        ([-1, -1, -1], 0, [2, 2, 2], -6)
    ]
)
def test_pesos_negativos(pesos, sesgo, entradas, resultado):
    assert sumar_pesos(crear_neurona(pesos, sesgo), entradas) == resultado

@pytest.mark.sesgo_negativo
@pytest.mark.parametrize(
    "pesos, sesgo, entradas, resultado",
    [
        ([2, 2, 2], -10, [2, 2, 2], 2)
    ]
)
def test_pesos_negativos(pesos, sesgo, entradas, resultado):
    assert sumar_pesos(crear_neurona(pesos, sesgo), entradas) == resultado