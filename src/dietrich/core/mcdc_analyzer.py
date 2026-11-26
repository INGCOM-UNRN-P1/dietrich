"""Auditor y calculador de cobertura MC/DC para archivos de código C."""

from pathlib import Path
from typing import List, Optional, Sequence
from dietrich.core.models import McDcAuditReport, DecisionPoint
from dietrich.core.condition_extractor import extract_decision_points


def _aplicar_cobertura_dinamica(
    source_file: Path,
    decisions: List[DecisionPoint],
    test_sources: Sequence[Path],
    inputs: Sequence[Path],
    cflags: Sequence[str],
) -> None:
    """Cruza las decisiones estáticas con la cobertura real medida por `gcc` + `gcov`."""
    from dietrich.core.lineas import medir_cobertura

    fuentes = [source_file, *[p for p in test_sources if Path(p).resolve() != source_file.resolve()]]
    reporte = medir_cobertura(
        fuentes=fuentes,
        entradas=inputs,
        medir=[source_file],
        cflags=cflags,
    )
    if not reporte.archivos:
        return
    archivo_cov = reporte.archivos[0]
    sin_ejecutar = set(archivo_cov.lineas_sin_ejecutar)
    ramas_por_linea = {r.linea: r for r in archivo_cov.ramas_pendientes}
    conds_por_linea: dict[int, list] = {}
    for c in archivo_cov.condiciones_pendientes:
        conds_por_linea.setdefault(c.linea, []).append(c)

    for d in decisions:
        if not d.atomic_conditions:
            continue
        if d.line_number in sin_ejecutar:
            d.covered_vectors_count = 0
            d.mcdc_coverage_percent = 0.0
            d.missing_independence_pairs = sorted(a.id for a in d.atomic_conditions)
            continue

        faltantes = set(d.missing_independence_pairs)
        pendientes = conds_por_linea.get(d.line_number, [])
        if pendientes:
            for cp in pendientes:
                expr_cp = cp.condicion.strip()
                emparejada = False
                for a in d.atomic_conditions:
                    if a.expression.strip() == expr_cp:
                        faltantes.add(a.id)
                        emparejada = True
                if not emparejada and expr_cp.startswith("condición "):
                    partes = expr_cp.split()
                    if len(partes) >= 2 and partes[1].isdigit():
                        idx = int(partes[1]) - 1
                        if 0 <= idx < len(d.atomic_conditions):
                            faltantes.add(d.atomic_conditions[idx].id)
            cubiertas = max(0, len(d.atomic_conditions) - len(faltantes))
            d.missing_independence_pairs = sorted(faltantes)
            d.mcdc_coverage_percent = round((cubiertas / len(d.atomic_conditions)) * 100.0, 2)
            d.covered_vectors_count = cubiertas
        elif archivo_cov.condiciones_totales is None and d.line_number in ramas_por_linea:
            rama = ramas_por_linea[d.line_number]
            if rama.tomadas < rama.total:
                d.missing_independence_pairs = sorted(a.id for a in d.atomic_conditions)
                d.mcdc_coverage_percent = round((rama.tomadas / rama.total) * 100.0, 2)
                d.covered_vectors_count = rama.tomadas


def audit_mcdc_coverage(
    source_file: Path,
    min_coverage: float = 100.0,
    test_sources: Optional[Sequence[Path]] = None,
    inputs: Optional[Sequence[Path]] = None,
    cflags: Optional[Sequence[str]] = None,
    dynamic: bool = False,
) -> McDcAuditReport:
    """Analiza las decisiones lógicas y calcula la cobertura y pares de independencia MC/DC requeridos.

    `min_coverage` es el porcentaje promedio de condiciones con par de independencia
    por debajo del cual el veredicto es negativo (100 exige que todas lo tengan).
    Si se pasan `test_sources`, `inputs` o `dynamic=True`, compila y ejecuta con
    `gcc --coverage -fcondition-coverage` y `gcov` para descontar pares no ejercitados.
    """
    decisions = extract_decision_points(source_file)

    if decisions and (dynamic or test_sources or inputs):
        _aplicar_cobertura_dinamica(
            source_file,
            decisions,
            test_sources or (),
            inputs or (),
            cflags or (),
        )

    compound_count = len(decisions)
    total_mcdc = sum(d.mcdc_coverage_percent for d in decisions)
    avg_mcdc = (total_mcdc / compound_count) if compound_count > 0 else 100.0

    # El veredicto surge de los pares de independencia realmente hallados: una
    # decisión con condiciones enmascaradas o no cubiertas no debe aprobarse
    # salvo que el umbral pedido lo permita.
    sin_cubrir = [d for d in decisions if d.missing_independence_pairs]
    aprobado = not sin_cubrir if min_coverage >= 100.0 else round(avg_mcdc, 2) >= min_coverage

    return McDcAuditReport(
        source_file=str(source_file),
        compound_decisions_count=compound_count,
        average_mcdc_coverage=round(avg_mcdc, 2),
        decisions=decisions,
        min_coverage_required=min_coverage,
        passed=aprobado,
    )
