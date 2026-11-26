"""Prueba de cobertura MC/DC dinámica real con gcc/gcov (ola R5) en dietrich."""

from __future__ import annotations

import shutil
from pathlib import Path

import pytest

from dietrich.core.mcdc_analyzer import audit_mcdc_coverage


@pytest.mark.skipif(not (shutil.which("gcc") and shutil.which("gcov")), reason="requiere gcc y gcov")
def test_mcdc_dinamico_detecta_condiciones_faltantes_en_if(tmp_path: Path):
    fuente = tmp_path / "logic.c"
    fuente.write_text(
        "int evaluar(int a, int b) {\n"
        "    if (a > 0 && b > 0) return 1;\n"
        "    return 0;\n"
        "}\n",
        encoding="utf-8",
    )
    prueba = tmp_path / "test_logic.c"
    prueba.write_text(
        "int evaluar(int a, int b);\n"
        "int main(void) {\n"
        "    return evaluar(0, 1);\n"
        "}\n",
        encoding="utf-8",
    )

    estatico = audit_mcdc_coverage(fuente)
    assert estatico.passed is True
    assert estatico.average_mcdc_coverage == 100.0

    dinamico = audit_mcdc_coverage(fuente, test_sources=[prueba])
    assert dinamico.passed is False
    assert dinamico.average_mcdc_coverage < 100.0
    assert dinamico.decisions[0].missing_independence_pairs
