# AGENTS.md · Módulo `argentina/`

Reglas de directorio para cuando el agente se abre directamente dentro de `argentina/`. Complementa el `AGENTS.md` de la raíz del repositorio.

## Al iniciar una consulta

1. Leer `argentina/CLAUDE.md` (perfil general argentino) y `argentina/marcadores-GLOSARIO.md` (glosario canónico).
2. Si existe `argentina/legal.local.md`, leerlo para respetar estudio, matrícula, jurisdicción, fueros y rol.
3. Identificar **materia + jurisdicción** antes de opinar, redactar o calcular un plazo. No mezclar regímenes federal/nacional, CABA, PBA, Santa Cruz u otras provincias.
4. Cargar el perfil específico completo antes de responder:
   - **Santa Cruz (suite completa — 13 perfiles):** `santacruz-CLAUDE.md` (maestro + civil/comercial/Ley 3950/Ley 3271/Ley 1600), `santacruz/plazos-santacruz-SKILL.md`, `administrativo/administrativo-SANTACRUZ-CLAUDE.md`, `santacruz/contrataciones-santacruz-CLAUDE.md`, `santacruz/empleo-publico-santacruz-CLAUDE.md`, `santacruz/tributario-santacruz-CLAUDE.md`, `santacruz/energia-mineria-ambiente-santacruz-CLAUDE.md`, `santacruz/educacion-santacruz-CLAUDE.md`, `santacruz/salud-obra-social-santacruz-CLAUDE.md`, `santacruz/laboral-santacruz-CLAUDE.md`, `santacruz/penal-santacruz-CLAUDE.md`, `santacruz/previsional-santacruz-CLAUDE.md`, `santacruz/familia-santacruz-CLAUDE.md`.
   - **Otras provincias (administrativo):** `administrativo/administrativo-<PROVINCIA>-CLAUDE.md` junto con `administrativo-CLAUDE.md`.
   - **Nacionales:** `civil-CLAUDE.md`, `contratos/CLAUDE.md`, `consumidor-CLAUDE.md`, `laboral-CLAUDE.md`, `penal-CLAUDE.md`, `familia-CLAUDE.md`, `previsional-CLAUDE.md`, `administrativo-CLAUDE.md`, `concursos-CLAUDE.md`, `societario-CLAUDE.md`, `tributario-CLAUDE.md`, `transito-CLAUDE.md`, `discapacidad-CLAUDE.md`, `proteccion-datos-CLAUDE.md`, `especialidades/*`.

## Controles obligatorios

- **Plazos:** en causas provinciales de Santa Cruz usar `argentina/santacruz/plazos-santacruz-SKILL.md` (receso 21/12 al 31/01), nunca `argentina/plazos-SKILL.md`. Sin fecha de notificación efectiva no se calcula ningún vencimiento.
- **Previsional Santa Cruz:** si el organismo es la **CPS** provincial (Ley 1782), usar `santacruz/previsional-santacruz-CLAUDE.md`, no el régimen federal ANSES.
- **Laboral:** controlar transición temporal de **DNU 70/2023**, **Ley 27.742** (9/7/2024) y **Ley 27.802** (BO 6/3/2026; Decs. 407 y 408/2026). En Santa Cruz recordar que **no adhirió por ley provincial** al Título I de la Ley 27.348.
- **Evidencia y citas:** usar siempre `[CONFIRMADO]`, `[A VERIFICAR]`, `[PENDIENTE]`, `[INSERTAR FALLO VERIFICADO: ...]`, `[VACÍO PROBATORIO: ...]` y `[ALERTA PLAZO FATAL: ...]`. No inventar fallos ni artículos.
- **Revisión previa a entrega:** para escritos, correr el protocolo de `argentina/bucles-SKILL.md` (o la skill `ar-bucles-revision`).
- **Ingesta de expedientes:** si el usuario aporta una carpeta/archivo de expediente real o existe `_dossier/00_FICHA_CAUSA.md`, aplicar `argentina/ingesta-expediente-SKILL.md` (`ar-ingesta-expediente`), mantener `_dossier/` y expedientes fuera del repositorio, y citar siempre fojas/archivo/fecha verificados.
