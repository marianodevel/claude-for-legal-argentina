---
name: ar-escritos-penal
description: >-
  Redacta escritos de derecho penal argentino (excarcelaciones, cese de prisión preventiva, planteos de nulidad, defensas).
---

# Redacción de escritos · Derecho penal

Esta skill es un wrapper universal (compatible con Antigravity, OpenCode, Codex y Cursor) que remite directamente a los archivos canónicos del repositorio sin duplicarlos.

## Lectura obligatoria antes de ejecutar

- `argentina/penal/escritos/escritos-penal-SKILL.md`
- `argentina/penal-CLAUDE.md`
- `argentina/santacruz/penal-santacruz-CLAUDE.md`
- `argentina/marcadores-GLOSARIO.md`

Si existe `argentina/legal.local.md`, leelo también para aplicar la configuración del estudio.

## Instrucciones

Si la causa tramita en Santa Cruz, aplicá `argentina/santacruz/penal-santacruz-CLAUDE.md` (CPP Ley 2424 act. 2025, Ley 3125 de Faltas, Ley 2378 y Ley 3950 art. 36). No extrapoles CPPN, CPPF ni CPPBA.

## Expediente de la causa (si existe)

Si el usuario aporta una ruta de expediente o existe `_dossier/00_FICHA_CAUSA.md` en la carpeta del caso, leé el dossier primero (o ejecutá `ar-ingesta-expediente` / `argentina/ingesta-expediente-SKILL.md` si solo hay archivos crudos) y citá siempre fojas, archivo y fecha verificados. Nunca copies expedientes ni `_dossier/` dentro del repositorio.
