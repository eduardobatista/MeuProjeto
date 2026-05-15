"""MeuProjeto package."""

__version__ = "0.1.0"
__author__ = "Eduardo Batista"

from meuprojeto.funcoes_basicas import (
    aplicar_seno,
    aplicar_cosseno,
    aplicar_exponencial,
)

__all__ = [
    "aplicar_seno",
    "aplicar_cosseno",
    "aplicar_exponencial",
]


def hello() -> str:
    return "Hello from meuprojeto!"
