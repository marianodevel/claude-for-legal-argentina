# Licencias de contribuciones originales · Santa Cruz y capa multi-agente

**Copyright (c) 2026 Mariano Bustos ([@marianodevel](https://github.com/marianodevel)).**

Este documento licencia **únicamente** las contribuciones originales de la ampliación provincial de Santa Cruz, la skill de ingesta de expedientes y la capa de adaptación multi-agente desarrolladas en la rama `santa-cruz`. **No modifica ni reemplaza** las licencias preexistentes del repositorio upstream ni del fork argentino original.

---

## 1. Alcance y respeto de licencias preexistentes

- **Código base upstream (`anthropics/claude-for-legal`, Anthropic, Inc.):** permanece bajo la **Apache License, Version 2.0** — ver [LICENSE](LICENSE).
- **Contribuciones originales del fork argentino (`Probanza-ar/claude-for-legal-argentina`, Cristian Aboitiz):** permanecen bajo su **licencia dual** (uso no comercial libre con atribución; uso comercial con autorización previa) — ver [LICENSE-FORK.md](LICENSE-FORK.md). Esto incluye las modificaciones realizadas sobre archivos preexistentes de dicho fork (por ejemplo, `argentina/laboral-CLAUDE.md`, `argentina/tributario-CLAUDE.md`, `argentina/consumidor-CLAUDE.md`, `argentina/legal.local.template.md` y `argentina/legal.local.md.template`).

Atribución requerida conforme a la sección 3 de [LICENSE-FORK.md](LICENSE-FORK.md):

> "Basado en contribuciones originales de Cristian Aboitiz
> (github.com/Probanza-ar), publicadas bajo licencia dual.
> El codigo base proviene de claude-for-legal (Anthropic, Inc.),
> licenciado bajo Apache 2.0."

---

## 2. Perfiles jurídicos, skills y documentación originales — CC BY-SA 4.0

Los siguientes archivos originales se publican bajo la licencia **Creative Commons Atribución-CompartirIgual 4.0 Internacional (`CC-BY-SA-4.0`)**:

- Resumen oficial: <https://creativecommons.org/licenses/by-sa/4.0/deed.es>
- Texto legal completo: <https://creativecommons.org/licenses/by-sa/4.0/legalcode.es>

### Archivos cubiertos
- `argentina/santacruz-CLAUDE.md`
- `argentina/santacruz/plazos-santacruz-SKILL.md`
- `argentina/santacruz/contrataciones-santacruz-CLAUDE.md`
- `argentina/santacruz/empleo-publico-santacruz-CLAUDE.md`
- `argentina/santacruz/tributario-santacruz-CLAUDE.md`
- `argentina/santacruz/energia-mineria-ambiente-santacruz-CLAUDE.md`
- `argentina/santacruz/educacion-santacruz-CLAUDE.md`
- `argentina/santacruz/salud-obra-social-santacruz-CLAUDE.md`
- `argentina/santacruz/laboral-santacruz-CLAUDE.md`
- `argentina/santacruz/penal-santacruz-CLAUDE.md`
- `argentina/santacruz/previsional-santacruz-CLAUDE.md`
- `argentina/santacruz/familia-santacruz-CLAUDE.md`
- `argentina/ingesta-expediente-SKILL.md`
- `MULTIAGENT.md`

> **Nota sobre `argentina/administrativo/administrativo-SANTACRUZ-CLAUDE.md`:** los contenidos sustantivos originales elaborados sobre fuentes oficiales de la Provincia de Santa Cruz se licencian bajo **CC BY-SA 4.0** en cuanto resulten separables. Los elementos estructurales heredados de la plantilla `argentina/administrativo/administrativo-_PROVINCIA_-CLAUDE.md` del fork original permanecen sujetos a [LICENSE-FORK.md](LICENSE-FORK.md).

### Condiciones resumidas (CC BY-SA 4.0)
- **Libertad de uso:** podés copiar, redistribuir, adaptar y construir sobre estos archivos para cualquier fin (incluso comercial).
- **Atribución (BY):** debés otorgar crédito apropiado a **Mariano Bustos (`@marianodevel`)**, enlazar a esta licencia e indicar si se hicieron cambios.
- **CompartirIgual (SA):** si remezclás, transformás o creás a partir de estos archivos, debés distribuir tus contribuciones bajo la misma licencia **CC BY-SA 4.0** (o compatible).

*(Nota: el uso comercial conjunto del repositorio completo continúa sujeto a las restricciones de [LICENSE-FORK.md](LICENSE-FORK.md) respecto de los archivos pertenecientes a `Probanza-ar`.)*

---

## 3. Scripts, configuraciones y capa multi-agente — MPL-2.0

Los siguientes archivos originales se publican bajo la **Mozilla Public License, Version 2.0 (`MPL-2.0`)**:

- Texto legal oficial: <https://www.mozilla.org/en-US/MPL/2.0/>

### Archivos cubiertos
- `AGENTS.md` y `argentina/AGENTS.md`
- `opencode.json`
- `.agents/skills.json`, `.agents/mcp_config.example.json` y todos los wrappers `.agents/skills/ar-*/SKILL.md`
- `.opencode/commands/*.md` y `.opencode/agents/*.md`
- `scripts/install-agents.sh`, `scripts/install-agents.ps1` y `scripts/validate-multiagent.py`

### Condiciones resumidas (MPL-2.0)
- **Libertad de uso:** podés usar, modificar y distribuir estos archivos libremente (incluso con fines comerciales) y combinarlos con archivos bajo Apache 2.0 u otras licencias en el mismo repositorio.
- **Copyleft a nivel de archivo:** toda modificación o mejora sobre cualquiera de los archivos listados arriba debe mantenerse disponible en forma fuente bajo **MPL-2.0**.

---

## 4. Aviso legal y sin garantías

Estos materiales se proveen **"tal como están" (*as is*)**, sin garantía de ningún tipo, expresa o implícita. No constituyen asesoramiento jurídico ni reemplazan la revisión profesional y el control de vigencia normativa en fuentes oficiales.

Esta licencia no otorga derechos sobre marcas registradas de terceros (incluidas *"Claude"* de Anthropic, PBC, u otras denominaciones protegidas) ni sobre el nombre o identificadores de Cristian Aboitiz / `@abogadoaboitiz`.
