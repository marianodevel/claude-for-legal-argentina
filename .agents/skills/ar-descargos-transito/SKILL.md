---
name: ar-descargos-transito
description: >-
  Redacta descargos y recursos contra infracciones y multas de tránsito en cualquier jurisdicción argentina.
---

# Descargos y recursos contra multas de tránsito

Esta skill es un wrapper universal (compatible con Antigravity, OpenCode, Codex y Cursor) que remite directamente a los archivos canónicos del repositorio sin duplicarlos.

## Lectura obligatoria antes de ejecutar

- `argentina/transito/descargos/descargos-SKILL.md`
- `argentina/transito/descargos/modelo-acapite-prescripcion-CABA.md`
- `argentina/transito-CLAUDE.md`
- `argentina/marcadores-GLOSARIO.md`

Si existe `argentina/legal.local.md`, leelo también para aplicar la configuración del estudio.

## Instrucciones

Seguí `argentina/transito/descargos/descargos-SKILL.md` verificando la ley provincial de adhesión/faltas y la competencia del juzgado de faltas antes de invocar prescripción o defensa a distancia.

## Expediente de la causa (si existe)

Si el usuario aporta una ruta de expediente o existe `_dossier/00_FICHA_CAUSA.md` en la carpeta del caso, leé el dossier primero (o ejecutá `ar-ingesta-expediente` / `argentina/ingesta-expediente-SKILL.md` si solo hay archivos crudos) y citá siempre fojas, archivo y fecha verificados. Nunca copies expedientes ni `_dossier/` dentro del repositorio.
