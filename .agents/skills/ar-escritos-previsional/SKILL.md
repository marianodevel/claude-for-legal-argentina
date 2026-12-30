---
name: ar-escritos-previsional
description: >-
  Redacta escritos previsionales argentinos ante ANSES / Fuero Federal de la Seguridad Social o ante la CPS de Santa Cruz (Ley 1782).
---

# Redacción de escritos · Derecho previsional

Esta skill es un wrapper universal (compatible con Antigravity, OpenCode, Codex y Cursor) que remite directamente a los archivos canónicos del repositorio sin duplicarlos.

## Lectura obligatoria antes de ejecutar

- `argentina/previsional/escritos/escritos-previsional-SKILL.md`
- `argentina/previsional-CLAUDE.md`
- `argentina/santacruz/previsional-santacruz-CLAUDE.md`
- `argentina/marcadores-GLOSARIO.md`

Si existe `argentina/legal.local.md`, leelo también para aplicar la configuración del estudio.

## Instrucciones

Primer filtro obligatorio: determiná si el beneficio corresponde a **ANSES** (fuero federal, `argentina/previsional-CLAUDE.md`) o a la **CPS de Santa Cruz** (Ley 1782, `argentina/santacruz/previsional-santacruz-CLAUDE.md`, TSJ en instancia única Ley 2600).

## Expediente de la causa (si existe)

Si el usuario aporta una ruta de expediente o existe `_dossier/00_FICHA_CAUSA.md` en la carpeta del caso, leé el dossier primero (o ejecutá `ar-ingesta-expediente` / `argentina/ingesta-expediente-SKILL.md` si solo hay archivos crudos) y citá siempre fojas, archivo y fecha verificados. Nunca copies expedientes ni `_dossier/` dentro del repositorio.
