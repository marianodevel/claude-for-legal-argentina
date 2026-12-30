---
name: ar-escritos-familia
description: >-
  Redacta escritos de derecho de familia argentino (convenios reguladores, divorcio, alimentos, cuidado personal, violencia familiar).
---

# Redacción de escritos · Derecho de familia

Esta skill es un wrapper universal (compatible con Antigravity, OpenCode, Codex y Cursor) que remite directamente a los archivos canónicos del repositorio sin duplicarlos.

## Lectura obligatoria antes de ejecutar

- `argentina/familia/escritos/escritos-familia-SKILL.md`
- `argentina/familia-CLAUDE.md`
- `argentina/santacruz/familia-santacruz-CLAUDE.md`
- `argentina/marcadores-GLOSARIO.md`

Si existe `argentina/legal.local.md`, leelo también para aplicar la configuración del estudio.

## Instrucciones

Si la causa tramita en Santa Cruz, aplicá `argentina/santacruz/familia-santacruz-CLAUDE.md` (Ley 2466, Ley 2786/Dec. 2164, CPCC Ley 1418/3453 y Ley 3950 art. 6 inc. c).

## Expediente de la causa (si existe)

Si el usuario aporta una ruta de expediente o existe `_dossier/00_FICHA_CAUSA.md` en la carpeta del caso, leé el dossier primero (o ejecutá `ar-ingesta-expediente` / `argentina/ingesta-expediente-SKILL.md` si solo hay archivos crudos) y citá siempre fojas, archivo y fecha verificados. Nunca copies expedientes ni `_dossier/` dentro del repositorio.
