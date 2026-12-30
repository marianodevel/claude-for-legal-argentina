---
name: ar-escritos-civil
description: >-
  Redacta escritos de daños y responsabilidad civil bajo derecho argentino (demandas, contestaciones, intimaciones).
---

# Redacción de escritos · Derecho civil y daños

Esta skill es un wrapper universal (compatible con Antigravity, OpenCode, Codex y Cursor) que remite directamente a los archivos canónicos del repositorio sin duplicarlos.

## Lectura obligatoria antes de ejecutar

- `argentina/civil/escritos/escritos-civil-SKILL.md`
- `argentina/civil-CLAUDE.md`
- `argentina/civil-DOCTRINA.md`
- `argentina/marcadores-GLOSARIO.md`

Si existe `argentina/legal.local.md`, leelo también para aplicar la configuración del estudio.

## Instrucciones

Si la causa tramita en Santa Cruz, leé además `argentina/santacruz-CLAUDE.md` (CPCC Ley 1418/3453, Ley 3950 y Ley 3271). No inventes fallos ni montos sin fuente.

## Expediente de la causa (si existe)

Si el usuario aporta una ruta de expediente o existe `_dossier/00_FICHA_CAUSA.md` en la carpeta del caso, leé el dossier primero (o ejecutá `ar-ingesta-expediente` / `argentina/ingesta-expediente-SKILL.md` si solo hay archivos crudos) y citá siempre fojas, archivo y fecha verificados. Nunca copies expedientes ni `_dossier/` dentro del repositorio.
