# Changelog

Todos los cambios notables de este proyecto se documentan en este archivo.
Formato basado en [Keep a Changelog](https://keepachangelog.com/es-ES/1.1.0/);
versiones según [SemVer](https://semver.org/lang/es/).

## [2027-A.0] - 2026-12-02

### Agregado

- **mcdc**: agregar cobertura dinámica MC/DC con gcc y gcov (`ff57a41`)
- **mcdc**: dietrich mcdc, tabla de verdad en Markdown con condiciones enmascaradas y redundantes (Ola 13, QoL #250) (`086ff1a`)
- **lines**: --por-entrada da la huella de cada entrada (Ola 13, QoL #974) (`26d6984`)
- **mcdc**: cortocircuito de && y ||, vectores mínimos N+1 y aviso con más de 4 condiciones (QoL #245, #247, #250) (`7db8549`)
- **lines**: cobertura medida de líneas, ramas y condiciones con gcov (revisión 05 §3) (`6910db9`)

### Cambiado

- **cli**: tomar el contrato de línea de comandos y los textos en español de yutani (N-ECO-14) (`4499c79`)

### Corregido

- **mensajes**: unificar términos con el apunte (lazo, tiempo límite, falla) (`f6e1ad1`)

### Documentación

- **readme**: actualizar información de contacto (`62c1579`)
- **readme**: códigos de salida y salida JSON en la referencia generada (N-ECO-09) (`9bf33ba`)
- **manual**: instalar desde git y no desde la ruta local del docente (N-ECO-21) (`67869b4`)
- **readme**: referencia generada de requisitos por sistema y comandos (N-ECO-09) (`cc0fa98`)

### Mantenimiento

- **workflows**: actualizar actions a versiones con Node.js 24 (`1b6b4ef`)
- **deps**: actualizar pin de yutani a 6e42d7ab (`6680ee0`)
- **deps**: actualizar URL de yutani a INGCOM-UNRN (`9189ed7`)
- **mypy**: tipos del paquete sin errores y exigidos en el CI (`d8c30a9`)
- **ruff**: reglas B (bugbear, sin B008) corregidas y exigidas en el CI (`f0b9319`)
- **deps**: sube yutani a cf49348 (problemas de YAML en español) y alinea fijaciones (`d3e9af9`)
- **deps**: subir yutani a 31f79c9 (taxonomía común de hallazgos) (`79ba88f`)
- **deps**: subir yutani a 4b99a42 (N-ECO-14) (`afe069e`)

## [0.2.0] - 2026-09-28

Primera versión con registro de cambios; lo anterior está en el historial de git.

### Agregado

- **cli**: cumplir el contrato de línea de comandos de LINEAMIENTOS §3.2 (N-ECO-04) (`27f335a`)

### Documentación

- agregar el texto de la licencia GPL-3.0-or-later que declara pyproject (N-ECO-06) (`5db6a37`)
- incorporar manual de uso integral y referencia tecnica (dietrich) (`265268d`)

### Mantenimiento

- **calidad**: verificar errores de Python y dependencias vulnerables (N-ECO-08, N-ECO-13) (`7fc07a0`)
