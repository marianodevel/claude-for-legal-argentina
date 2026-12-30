# Guía multi-agente · claude-for-legal-argentina

Este repositorio está preparado para funcionar sin duplicar contenido legal en **Antigravity, OpenCode, Claude Code, Codex CLI, Cursor y Gemini CLI**.

La única fuente de verdad de perfiles, doctrina y normativa sigue siendo `argentina/` (más los plugins upstream en inglés). Las capas multi-agente (`AGENTS.md`, `.agents/`, `.opencode/` y `opencode.json`) son enrutadores livianos.

## Qué se carga automáticamente en cada agente

| Agente | Instrucciones de proyecto | Skills | Comandos / Subagentes |
|---|---|---|---|
| **Antigravity** | `AGENTS.md` + `argentina/AGENTS.md` | `.agents/skills/ar-*/SKILL.md` (13) + `.agents/skills.json` (118 upstream sin colisiones) | MCP opcional: `.agents/mcp_config.example.json` |
| **OpenCode** | `opencode.json` → `AGENTS.md`, `argentina/AGENTS.md` | `.agents/skills/ar-*/SKILL.md` (descubrimiento nativo) | `.opencode/commands/*.md` (13) + `.opencode/agents/*.md` (3) |
| **Claude Code** | `argentina/CLAUDE.md` (o `AGENTS.md`) | `.claude-plugin/marketplace.json` / `~/.claude/skills/` | Plugins en `.claude-plugin/` |
| **Codex CLI / Cursor / Gemini CLI** | `AGENTS.md` + `argentina/AGENTS.md` | `.agents/skills/ar-*/SKILL.md` | Invocación directa por nombre de skill o ruta |

## Uso dentro del repositorio

1. **Antigravity:** abrí la carpeta raíz del repositorio. Descubre automáticamente `AGENTS.md`, las 13 skills argentinas de `.agents/skills/` y las 118 skills upstream sin colisiones vía `.agents/skills.json`.
2. **OpenCode:** abrí la carpeta raíz del repositorio y ejecutá `opencode`.
   - Comandos slash listos: `/setup-legal`, `/ingestar-expediente`, `/diagnostico`, `/revisar-escrito`, `/plazos`, `/plazos-sc`, `/escrito-civil`, `/escrito-consumidor`, `/escrito-familia`, `/escrito-penal`, `/escrito-previsional`, `/telegrama`, `/descargo-transito`.
   - Agentes personalizados: `abogado-argentina`, `abogado-santacruz` y `auditor-normativo` (subagente de solo lectura).
3. **Configuración local del estudio:** copiá `argentina/legal.local.template.md` a `argentina/legal.local.md` (o corré `/setup-legal` / skill `ar-setup-legal`). `argentina/legal.local.md` está ignorado por git y nunca se sobrescribe.

## Instalación global (para usar desde cualquier expediente fuera del repo)

Los scripts copian las 13 skills `ar-*` (y comandos/agentes en OpenCode) a la carpeta global de cada herramienta, **reescribiendo automáticamente `argentina/` a la ruta absoluta de este repo** para que funcionen desde cualquier directorio:

```bash
# Linux / macOS
chmod +x scripts/install-agents.sh scripts/validate-multiagent.py
./scripts/install-agents.sh --target all --dry-run   # previsualizar
./scripts/install-agents.sh --target antigravity
./scripts/install-agents.sh --target opencode
./scripts/install-agents.sh --target claude
```

```powershell
# Windows (PowerShell)
.\scripts\install-agents.ps1 -Target all -DryRun
.\scripts\install-agents.ps1 -Target opencode
```

## Conectores MCP opcionales

- Para **Antigravity**, copiá `.agents/mcp_config.example.json` a `.agents/mcp_config.json` (ignorado por git), completá las variables de entorno necesarias y cambiá `"disabled": false` solo en los servidores que quieras activar.
- Para el detalle de conectores argentinos (`mcp-legal-ar`: InfoLeg, SAIJ, CSJN, etc.) ver `argentina/CLAUDE.md` y `CONNECTORS.md`.

## Validación

Después de editar perfiles, skills, comandos o agentes, ejecutá:

```bash
python3 scripts/validate-multiagent.py
```
