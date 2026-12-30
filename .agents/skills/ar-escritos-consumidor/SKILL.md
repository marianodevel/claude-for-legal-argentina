---
name: ar-escritos-consumidor
description: >-
  Redacta escritos de derecho del consumidor argentino (amparos de salud/prepaga, reclamos, demandas LDC y daños punitivos).
---

# Redacción de escritos · Derecho del consumidor

Esta skill es un wrapper universal (compatible con Antigravity, OpenCode, Codex y Cursor) que remite directamente a los archivos canónicos del repositorio sin duplicarlos.

## Lectura obligatoria antes de ejecutar

- `argentina/consumidor/escritos/escritos-consumidor-SKILL.md`
- `argentina/consumidor-CLAUDE.md`
- `argentina/marcadores-GLOSARIO.md`

Si existe `argentina/legal.local.md`, leelo también para aplicar la configuración del estudio.

## Instrucciones

Si la causa tramita en Santa Cruz, leé además `argentina/santacruz-CLAUDE.md`. Verificá competencia, gratuidad y prescripción conforme `argentina/consumidor-CLAUDE.md`.

## Expediente de la causa (si existe)

Si el usuario aporta una ruta de expediente o existe `_dossier/00_FICHA_CAUSA.md` en la carpeta del caso, leé el dossier primero (o ejecutá `ar-ingesta-expediente` / `argentina/ingesta-expediente-SKILL.md` si solo hay archivos crudos) y citá siempre fojas, archivo y fecha verificados. Nunca copies expedientes ni `_dossier/` dentro del repositorio.
