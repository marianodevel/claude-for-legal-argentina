# claude-for-legal · Adaptación Argentina

**Sistema de perfiles jurídicos, skills y agentes de IA para práctica legal argentina**, con cobertura nacional actualizada a 2026 y una suite provincial profunda de la **Provincia de Santa Cruz**. Funciona de forma nativa en **Antigravity, OpenCode, Claude Code, Claude.ai Projects / Cowork, Codex CLI, Cursor y Gemini CLI**.

Incluye derecho nacional/federal (`CCCN`, `LCT` actualizada a **Ley 27.802**, `LDC`, `LGS`, `CPCCN`, `CPCCBA`, `LNPA`), 18 perfiles provinciales de derecho administrativo y **13 perfiles especializados de Santa Cruz** (civil y comercial, plazos, administrativo/contencioso, contrataciones y obra pública, empleo público y sumarios, tributario ASIP, energía/minería/aguas/ambiente/CAP, educación CPE, obra social CSS, laboral, penal/contravencional, previsional CPS y familia).

> **Principio de diseño:** cero invención de fallos, artículos o vigencias. Cada dato normativo lleva etiqueta explícita de certeza (`[CONFIRMADO]`, `[A VERIFICAR]`, `[PENDIENTE]`), y cada vacío probatorio o plazo fatal emite un marcador visible.

---

## Compatibilidad por agente

| Agente | Instrucciones | Skills / comandos | Estado |
|---|---|---|---|
| **Antigravity** | `AGENTS.md` + `argentina/AGENTS.md` | 13 skills `ar-*` en `.agents/skills/` + 118 skills upstream sin colisiones en `.agents/skills.json` | Nativo |
| **OpenCode** | `opencode.json` → `AGENTS.md`, `argentina/AGENTS.md` | 13 skills `ar-*` + 13 comandos slash (`.opencode/commands/`) + 3 agentes (`.opencode/agents/`) | Nativo |
| **Claude Code** | `argentina/CLAUDE.md` / `AGENTS.md` | Plugins en `.claude-plugin/marketplace.json` o skills globales (`~/.claude/skills/`) | Nativo |
| **Claude.ai Projects / Cowork** | Carga manual de `argentina/CLAUDE.md` + perfil | Archivos de `argentina/` | Compatible |
| **Codex CLI / Cursor / Gemini CLI** | `AGENTS.md` + `argentina/AGENTS.md` | `.agents/skills/ar-*/SKILL.md` | Compatible |

Para el detalle técnico de la arquitectura multi-agente ver [MULTIAGENT.md](MULTIAGENT.md). Para el arranque rápido en inglés de los plugins upstream ver [QUICKSTART.md](QUICKSTART.md).

---

## Instalación

### 1. Obtener el repositorio

**Con git (recomendado):**

```bash
git clone https://github.com/marianodevel/claude-for-legal-argentina.git
cd claude-for-legal-argentina
```

**Sin instalar git (solo uso local en Claude.ai / carpeta local):**

- Windows: [instaladores/instalar-sin-git.bat](instaladores/instalar-sin-git.bat)
- macOS / Linux: [instaladores/instalar-sin-git.sh](instaladores/instalar-sin-git.sh)
- Detalle completo: [instaladores/LEEME.md](instaladores/LEEME.md)

### 2. Usar según tu agente

#### Antigravity
1. **Dentro del repositorio:** abrí la carpeta raíz del repo. Antigravity detecta automáticamente `AGENTS.md`, `argentina/AGENTS.md`, las 13 skills argentinas de `.agents/skills/` y las 118 skills upstream de `.agents/skills.json` (0 colisiones).
2. **Global (para usar desde cualquier expediente fuera del repo):**
   ```bash
   ./scripts/install-agents.sh --target antigravity
   ```
   ```powershell
   .\scripts\install-agents.ps1 -Target antigravity
   ```
3. **MCP opcional:** copiá `.agents/mcp_config.example.json` a `.agents/mcp_config.json` (ignorado por git) y habilitá solo los conectores que uses.

#### OpenCode
1. **Dentro del repositorio:** ejecutá `opencode` desde la carpeta raíz. Carga automáticamente `opencode.json`, las 13 skills `ar-*`, los 13 comandos slash y los 3 agentes personalizados.
2. **Global (desde cualquier carpeta):**
   ```bash
   ./scripts/install-agents.sh --target opencode
   ```
   ```powershell
   .\scripts\install-agents.ps1 -Target opencode
   ```

#### Claude Code / Claude Cowork / Claude.ai Projects
- **Claude Code (skills argentinas globales):**
  ```bash
  ./scripts/install-agents.sh --target claude
  ```
- **Claude Code (plugins upstream en inglés):**
  ```text
  /plugin marketplace add /ruta/a/claude-for-legal-argentina
  /plugin install commercial-legal@claude-for-legal
  ```
  *(Recomendado instalar en alcance de usuario / `user scope`.)*
- **Claude.ai Projects (plan gratuito o pago):** creá un Project por área y subí `argentina/CLAUDE.md`, `argentina/marcadores-GLOSARIO.md`, tu `argentina/legal.local.md` (opcional) y el perfil de la materia/provincia que necesites.

#### Codex CLI / Cursor / Gemini CLI
Abrí la carpeta raíz del repositorio: todos leen `AGENTS.md`, `argentina/AGENTS.md` y descubren `.agents/skills/ar-*/SKILL.md` de forma directa.

> **¿Qué hacen los instaladores globales?** Copian las skills (y en OpenCode también comandos y agentes) a la carpeta global del usuario (`~/.gemini/config/skills/`, `~/.config/opencode/` o `~/.claude/skills/`) y **reescriben `argentina/` a la ruta absoluta de este repo** para que funcionen desde cualquier directorio. Son idempotentes y nunca tocan `argentina/legal.local.md`. Podés previsualizar con `--dry-run` (o `-DryRun` en PowerShell).

### 3. Configurar tu estudio (`argentina/legal.local.md`)

1. Copiá `argentina/legal.local.template.md` a `argentina/legal.local.md`, **o**
2. Ejecutá `/setup-legal` (OpenCode) o la skill `ar-setup-legal` (Antigravity / otros agentes) para correr la entrevista guiada de configuración (`argentina/setup-interview.md`, una pregunta por vez).

`argentina/legal.local.md` está protegido en `.gitignore`: nunca se sube ni se pisa con `git pull`.

---

## Uso diario

### Skills universales (`.agents/skills/`) y comandos slash (OpenCode)

| Skill universal | Comando OpenCode | Función |
|---|---|---|
| `ar-setup-legal` | `/setup-legal` | Entrevista inicial y generación de `argentina/legal.local.md` |
| `ar-ingesta-expediente` | `/ingestar-expediente` | Ingesta una carpeta de expediente real y genera `_dossier/` reusable fuera del repo |
| `ar-diagnostico` | `/diagnostico` | Diagnóstico jurídico previo (jurisdicción, vía, prescripción, vacíos) |
| `ar-bucles-revision` | `/revisar-escrito` | Auditoría iterativa de escritos, citas y marcadores |
| `ar-plazos` | `/plazos` | Cómputo de plazos procesales y administrativos (federal, CABA, PBA) |
| `ar-plazos-santacruz` | `/plazos-sc` | Cómputo de plazos de Santa Cruz (receso 21/12–31/01, notif. electrónica) |
| `ar-telegramas-laborales` | `/telegrama` | Telegramas laborales y cartas documento (actualizado a Ley 27.802) |
| `ar-escritos-civil` | `/escrito-civil` | Demandas, contestaciones y escritos de daños / responsabilidad civil |
| `ar-escritos-consumidor` | `/escrito-consumidor` | Amparos de salud/prepaga, LDC y daños punitivos |
| `ar-escritos-familia` | `/escrito-familia` | Divorcio, alimentos, cuidado personal, violencia familiar |
| `ar-escritos-penal` | `/escrito-penal` | Excarcelaciones, nulidades y defensas penales |
| `ar-escritos-previsional` | `/escrito-previsional` | Escritos previsionales (ANSES federal o CPS de Santa Cruz) |
| `ar-descargos-transito` | `/descargo-transito` | Descargos y recursos contra multas de tránsito |

### Agentes personalizados (OpenCode)

| Agente | Modo | Rol |
|---|---|---|
| `abogado-argentina` | `primary` | Práctica general argentina (federal, CABA, PBA y provincias) |
| `abogado-santacruz` | `primary` | Especialista en normativa y práctica judicial de Santa Cruz |
| `auditor-normativo` | `subagent` *(solo lectura)* | Controla citas derogadas, reformas 2023–2026 y marcadores sin editar archivos |

### Trabajar sobre expedientes reales (`_dossier/`)

Podés pasar la ruta de una carpeta de expediente local (descargas de SNE/SIPED Santa Cruz, PJN, MEV o carpeta del estudio) tanto en dos pasos (`/ingestar-expediente` → `/escrito-civil`) como directo desde cualquiera de las 11 skills jurídicas (ej. *"/plazos-sc usando el expediente en `~/causas/perez-c-provincia`"*).

- La skill `ar-ingesta-expediente` genera 5 archivos compactos en `<carpeta_expediente>/_dossier/` (`00_FICHA_CAUSA.md`, `01_CRONOLOGIA_ACTUACIONES.md`, `02_HECHOS_Y_PRUEBA.md`, `03_RESOLUCIONES_Y_PLAZOS.md`, `04_INVENTARIO_ARCHIVOS.md`) que las demás skills reutilizan citando fojas, archivo y fecha verificados.
- **Privacidad y git:** los expedientes y `_dossier/` **nunca** deben guardarse dentro del repo (`expedientes/`, `casos/` y `_dossier/` están ignorados en `.gitignore`). Recordá el deber de secreto profesional y protección de datos personales (`Ley 25.326`): evaluá anonimizar piezas sensibles o usar modelos locales (p. ej. vía OpenCode) antes de procesar un expediente real.

### Ejemplos rápidos

- **Plazos en Santa Cruz:** `"/plazos-sc Cédula electrónica emitida el 29/12/2026, plazo de 5 días hábiles para apelar honorarios"`
- **Telegrama laboral actualizado:** `"/telegrama Despido indirecto por negativa de tareas, ingreso 03/2022, jornada parcial no registrada"` *(aplica transición DNU 70/2023 + Ley 27.742 + Ley 27.802)*
- **Revisión de borrador:** `"/revisar-escrito revisá demanda.md y marcá normas derogadas, plazos y fallos sin verificar"`
- **Previsional provincial:** *"Un docente de Río Gallegos consulta jubilación por la CPS: ¿qué requisitos y vía judicial aplican?"* *(carga `argentina/santacruz/previsional-santacruz-CLAUDE.md`, no ANSES)*
- **Contencioso administrativo:** *"Me notificaron rechazo del jerárquico en Santa Cruz hace 20 días: ¿qué plazo tengo y qué rige para cautelares?"* *(carga `argentina/administrativo/administrativo-SANTACRUZ-CLAUDE.md` — Ley 1260, Ley 2600 y Ley 3947/2025)*

---

## Perfiles jurídicos incluidos

### Materias nacionales (`argentina/`)
- **Transversales:** `CLAUDE.md`, `marcadores-GLOSARIO.md`, `fuentes.md`, `CHANGELOG.md`, `setup-interview.md`, `diagnostico-SKILL.md`, `bucles-SKILL.md`, `plazos-SKILL.md`.
- **Derecho privado y comercial:** `civil-CLAUDE.md` (+ `civil-DOCTRINA.md`), `contratos/` (`CLAUDE.md`, `red-flags.md`, `indices-y-tasas.md`), `consumidor-CLAUDE.md`, `familia-CLAUDE.md` (+ `familia-DOCTRINA.md`), `concursos-CLAUDE.md`, `societario-CLAUDE.md`.
- **Derecho laboral (actualizado a diciembre 2026):** `laboral-CLAUDE.md` y `laboral/telegrama/` — incluye **DNU 70/2023**, **Ley 27.742** (derogación de Ley 24.013 arts. 8–11/15, Ley 25.323, Ley 25.345 arts. 43–48 y art. 50 Ley 26.844), **Ley 27.802** (BO 06/03/2026: arts. 54–56 → arts. 276–277 LCT, período de prueba unificado de 6 meses en casas particulares, derogación diferida al 1/1/2027 de Ley 27.555 y otros estatutos), **Decreto 407/2026** y **Decreto 408/2026** (FAL operativo desde el 1/11/2026).
- **Derecho penal, público y especial:** `penal-CLAUDE.md` (+ `penal-DOCTRINA.md`, `penal-APUNTES-DOCTRINA.md`), `previsional-CLAUDE.md`, `administrativo-CLAUDE.md`, `tributario-CLAUDE.md`, `transito-CLAUDE.md`, `discapacidad-CLAUDE.md` (+ `discapacidad-DOCTRINA.md`), `proteccion-datos-CLAUDE.md`, `especialidades/medicina-legal-CLAUDE.md`, `especialidades/violencia-digital-CLAUDE.md`, `especialidades/notarial/`.

### Suite provincial · Santa Cruz

| Materia / función | Archivo | Normas núcleo |
|---|---|---|
| Maestro, civil/comercial, tasas, abogacía y organización judicial | [argentina/santacruz-CLAUDE.md](argentina/santacruz-CLAUDE.md) | Ley 1418/3453, Ley 3950, Ley 3271, Ley 2804, Ley 1600 (act. 2026), Ley 3628/Dec. 1144, Ley 3910 *(deroga Ley 2552)*, Ley 3947, Ley 3929 *(Ley 2052 derogada por Ley 3858)* |
| Plazos procesales (civil y comercial) | [argentina/santacruz/plazos-santacruz-SKILL.md](argentina/santacruz/plazos-santacruz-SKILL.md) | Receso 21/12 al 31/01, notif. electrónica, cargo art. 124, Ley 3950 |
| Administrativo y contencioso | [argentina/administrativo/administrativo-SANTACRUZ-CLAUDE.md](argentina/administrativo/administrativo-SANTACRUZ-CLAUDE.md) | Ley 1260 + Dec. 181/79, Ley 2600, Ley 3947/2025, Ley 1117, Ley 55, Ley 2658, Ley 3438 (Fiscalía), Ley 3540 (Acceso Info), Ley 3034 (Ética) y jurisprudencia TSJ/CSJN |
| Contrataciones, LAF y obra pública | [argentina/santacruz/contrataciones-santacruz-CLAUDE.md](argentina/santacruz/contrataciones-santacruz-CLAUDE.md) | Ley 3755/3810 (LAF), Dec. 1678/22, Ley 2743/3571 (Obra Pública), Dec. 0960/24, DI-2026-47 (Subastas), Ley 3974/25 |
| Empleo público, CCTs y sumarios | [argentina/santacruz/empleo-publico-santacruz-CLAUDE.md](argentina/santacruz/empleo-publico-santacruz-CLAUDE.md) | CCT 2026, Ley 2986, Ley 1615 (Tribunal Disciplinario), Dec. 253/76 (Sumarios), Leyes 1795, 1200, 1831, 1863/86 y 1662 |
| Tributario provincial (ASIP) | [argentina/santacruz/tributario-santacruz-CLAUDE.md](argentina/santacruz/tributario-santacruz-CLAUDE.md) | Ley 3486/3934 (Código Fiscal), Ley 3485 (Impositiva), Ley 3470 (ASIP), RIGI Ley 3912, Leyes 3996 y 4011/2026, Ley 3877 |
| Energía, minería, aguas, ambiente y CAP | [argentina/santacruz/energia-mineria-ambiente-santacruz-CLAUDE.md](argentina/santacruz/energia-mineria-ambiente-santacruz-CLAUDE.md) | Ley 3854 (EnerMin), Ley 990 (Minería), Ley 3751/Dec. 1494/22, Ley 1451 (Aguas), Leyes 2567, 3123, 3466, 2373 y 3798 |
| Educación provincial (CPE) | [argentina/santacruz/educacion-santacruz-CLAUDE.md](argentina/santacruz/educacion-santacruz-CLAUDE.md) | Decretos 1609/69, 813/78, 834/13, 280/17, 595/17; Resoluciones 2024–2026 y Acuerdos CPE 2023–2026 |
| Obra social provincial (CSS) | [argentina/santacruz/salud-obra-social-santacruz-CLAUDE.md](argentina/santacruz/salud-obra-social-santacruz-CLAUDE.md) | Ley 3677 *(deroga Ley 364)*, Dec. 0252/20 mod. Dec. 0379/22, amparo Ley 1117 y cautelares Ley 3947/2025 |
| Laboral | [argentina/santacruz/laboral-santacruz-CLAUDE.md](argentina/santacruz/laboral-santacruz-CLAUDE.md) | Ley 1444, Ley 2450, Ley 1620, Ley 26.844 *(reformas 2024–2026)*, Ley 27.348 *(sin adhesión provincial)*, Ley 27.802 |
| Penal y contravencional | [argentina/santacruz/penal-santacruz-CLAUDE.md](argentina/santacruz/penal-santacruz-CLAUDE.md) | Ley 2424 (act. 2025 c/ Leyes 3886 y 3915), Ley 3125, Ley 2378, Ley 3950 art. 36 |
| Previsional (CPS no transferida) | [argentina/santacruz/previsional-santacruz-CLAUDE.md](argentina/santacruz/previsional-santacruz-CLAUDE.md) | Ley 1782, Ley 3841/2023 *(deroga aporte solidario en pasividad)*, Ley 1260, Ley 2600 |
| Familia y violencia familiar | [argentina/santacruz/familia-santacruz-CLAUDE.md](argentina/santacruz/familia-santacruz-CLAUDE.md) | Ley 2466, Ley 2786 + Dec. 2164, Ley 1418/3453, CCCN, Ley 26.485 |

### Otros perfiles administrativos provinciales (`argentina/administrativo/`)
`CABA`, `CHACO`, `CHUBUT`, `CORDOBA`, `CORRIENTES`, `ENTRERIOS`, `FORMOSA`, `MENDOZA`, `MISIONES`, `NEUQUEN`, `PBA`, `RIONEGRO`, `SALTA`, `SANJUAN`, `SANLUIS`, `SANTAFE`, `SANTACRUZ`, `TUCUMAN` y la plantilla `administrativo-_PROVINCIA_-CLAUDE.md`.

### Plugins upstream en inglés (in-house / US / EU)
Los 13 plugins de `.claude-plugin/marketplace.json` (`commercial-legal`, `privacy-legal`, `product-legal`, `corporate-legal`, `employment-legal`, `regulatory-legal`, `ai-governance-legal`, `litigation-legal`, `law-student`, `legal-clinic`, `legal-builder-hub`, `ip-legal`, `external_plugins/cocounsel-legal`) permanecen intactos y registrados sin colisiones en `.agents/skills.json` (118 skills únicas). **No se usan para derecho argentino salvo pedido expreso.**

---

## Marcadores y control de certeza

Definiciones completas en [argentina/marcadores-GLOSARIO.md](argentina/marcadores-GLOSARIO.md):

| Marcador | Significado |
|---|---|
| `[CONFIRMADO]` | Verificado directamente en fuente oficial o PDF local citado |
| `[A VERIFICAR]` | Fuente secundaria, extracción incompleta o posible reforma posterior |
| `[PENDIENTE]` | Dato o norma ausente; no completar con supuestos |
| `[ALERTA PLAZO FATAL: ...]` | Vencimiento o caducidad crítica que exige control inmediato |
| `[INSERTAR FALLO VERIFICADO: ...]` | Cita jurisprudencial pendiente de verificación en fuente oficial |
| `[VACÍO PROBATORIO: ...]` | Documento, acto o hecho faltante que impide dictaminar en firme |

---

## Conectores MCP (opcionales) y fuentes primarias

Los perfiles funcionan sin conectores. Si querés consultar normativa y jurisprudencia directamente desde el agente:

- **Recomendado (Argentina):** [MCP LEGAL AR](https://github.com/Probanza-ar/mcp-legal-ar) — hub local unificado con 14 conectores (`BORA`, `InfoLEG`, `BOPBA`, `Normativa PBA`, `SCBA`, `JUBA`, `SAIJ`, `PJN Jurisprudencia`, `CSJN`, `PTN`, `TFN`, `PJN Consulta`, `JusCABA`, `Portal PJN`).
- **Alternativas sueltas:** [saij-mcp](https://github.com/hernan-cc/saij-mcp), [csjn-mcp](https://github.com/hernan-cc/csjn-mcp), [juscaba-mcp](https://github.com/hernan-cc/juscaba-mcp), [saij-mcp (Escalante)](https://github.com/joaquinescalante23/saij-mcp) y [argentina-law-mcp-server](https://github.com/guidobonomini/argentina-law-mcp-server).
- **Plantilla Antigravity:** `.agents/mcp_config.example.json` (copiar a `.agents/mcp_config.json`). Detalle completo de conectores en [CONNECTORS.md](CONNECTORS.md).

**Fuentes primarias oficiales clave:**
- Nación: `infoleg.gob.ar` · `boletinoficial.gob.ar` · `saij.gob.ar` · `sj.csjn.gov.ar` · `pjn.gov.ar`
- Santa Cruz: `boletinoficial.santacruz.gob.ar` · `jussantacruz.gob.ar` · `diputadosdesantacruz.gob.ar`
- PBA / CABA: `normas.gba.gob.ar` · `boletinoficial.gba.gob.ar` · `juba.scba.gov.ar` · `eje.juscaba.gob.ar`

---

## Estructura del repositorio

```text
AGENTS.md                   # Enrutador universal (Antigravity, OpenCode, Codex, Cursor)
MULTIAGENT.md               # Guía detallada multi-agente e instaladores globales
QUICKSTART.md               # Guía rápida de plugins upstream
CONNECTORS.md               # Referencia de conectores MCP
opencode.json               # Configuración nativa de OpenCode
.agents/                    # Skills universales (ar-*), skills.json y plantilla MCP
.opencode/                  # Comandos slash (13) y agentes personalizados (3)
.claude-plugin/             # Marketplace para Claude Code
argentina/                  # Fuente de verdad de perfiles, doctrina y skills argentinas
  AGENTS.md                 # Reglas de directorio para argentina/
  santacruz-CLAUDE.md       # Perfil maestro de Santa Cruz
  santacruz/                # 11 perfiles modulares SC (contrataciones, empleo, tributario, energía, educación, CSS, laboral, penal, previsional, familia y plazos)
  administrativo/           # 18 perfiles provinciales (incluye Santa Cruz) + plantilla
  civil/ consumidor/ contratos/ especialidades/ familia/ laboral/ penal/ previsional/ transito/ evals/
instaladores/               # Actualización automática local (con y sin git)
scripts/                    # install-agents.sh/.ps1, validate-multiagent.py y utilidades upstream
```

---

## Actualización y validación

- **Manual:** `git pull` en la carpeta del repositorio.
- **Automática:** ver [instaladores/LEEME.md](instaladores/LEEME.md) (`auto-update-git.*` con git, `instalar-sin-git.*` sin git). Si reinstalaste skills globales, volvé a correr `scripts/install-agents.sh` (o `.ps1`) después de cambios en `.agents/` o `.opencode/`.
- **Validar estructura multi-agente, enlaces y perfiles Santa Cruz:**
  ```bash
  python3 scripts/validate-multiagent.py
  ```

---

## Lo que no reemplaza

El criterio del abogado. La responsabilidad profesional. La firma.

Todo output del sistema es un borrador. No sabe qué pasó en la negociación, no conoce la relación con la contraparte ni tiene el expediente completo. Acelera la parte mecánica; las decisiones jurídicas y el control de vigencia final son siempre del profesional.

---

## Contribuciones

- **Reportar un error normativo:** abrí un issue con la norma correcta, fuente oficial, archivo/sección afectada y texto actual.
- **Proponer mejoras o nuevas provincias:** abrí un PR con fuentes normativas citadas (para nuevas provincias administrativas, partí de `argentina/administrativo/administrativo-_PROVINCIA_-CLAUDE.md`).
- **Casos de evaluación:** ver `argentina/evals/evals-README.md` (formato de caso anonimizado, rúbrica y resultado esperado).

---

## Licencia

Este repositorio es un fork en **tres capas de licencia**, respetando íntegramente las licencias preexistentes:

1. **Upstream (`anthropics/claude-for-legal`, Anthropic, Inc.):** permanece bajo la **Apache License, Version 2.0** — ver [LICENSE](LICENSE).
2. **Adaptación argentina original (`Probanza-ar/claude-for-legal-argentina`, Cristian Aboitiz):** permanece bajo su **licencia dual** (uso no comercial libre con atribución; uso comercial requiere autorización previa) — ver [LICENSE-FORK.md](LICENSE-FORK.md).

   **Copyright (c) 2024-2025 Cristian Aboitiz. Todos los derechos reservados.**

   > "Basado en contribuciones originales de Cristian Aboitiz (github.com/Probanza-ar), publicadas bajo licencia dual. El codigo base proviene de claude-for-legal (Anthropic, Inc.), licenciado bajo Apache 2.0."

3. **Ampliación provincial de Santa Cruz, ingesta de expedientes y capa multi-agente (Mariano Bustos · `@marianodevel`):** licenciada con copyleft débil — ver detalle completo de archivos cubiertos en [LICENSE-SANTACRUZ.md](LICENSE-SANTACRUZ.md):
   - **CC BY-SA 4.0** para los perfiles jurídicos, skills y documentación originales (`argentina/santacruz-CLAUDE.md`, `argentina/santacruz/*`, `argentina/ingesta-expediente-SKILL.md`, `MULTIAGENT.md` y partes originales de `administrativo-SANTACRUZ-CLAUDE.md`).
   - **MPL-2.0** para los scripts, configuraciones y capa multi-agente (`AGENTS.md`, `argentina/AGENTS.md`, `opencode.json`, `.agents/*`, `.opencode/*`, `scripts/*`).

   **Copyright (c) 2026 Mariano Bustos.** *(El uso comercial del repositorio completo continúa sujeto a [LICENSE-FORK.md](LICENSE-FORK.md) respecto de los archivos de `Probanza-ar`.)*

---

## Autoría y mantenimiento

- **Autor original de la adaptación argentina:** Dr. Cristian Aboitiz · [@abogadoaboitiz](https://x.com/abogadoaboitiz) · Abogado (CPACF), CABA y GBA.
- **Ampliación provincial de Santa Cruz, integración normativa ministerial y adaptación multi-agente (Antigravity, OpenCode, Codex CLI, Cursor, Gemini CLI):** **Mariano Bustos** · [@marianodevel](https://github.com/marianodevel) (diciembre 2026).
