---
name: ar-diagnostico
description: >-
  Ejecuta el diagnóstico jurídico previo transversal antes de redactar escritos o estrategias bajo derecho argentino.
---

# Diagnóstico jurídico previo

Esta skill es un wrapper universal (compatible con Antigravity, OpenCode, Codex y Cursor) que remite directamente a los archivos canónicos del repositorio sin duplicarlos.

## Lectura obligatoria antes de ejecutar

- `argentina/diagnostico-SKILL.md`
- `argentina/CLAUDE.md`
- `argentina/marcadores-GLOSARIO.md`

Si existe `argentina/legal.local.md`, leelo también para aplicar la configuración del estudio.

## Instrucciones

Aplicá el procedimiento completo de `argentina/diagnostico-SKILL.md` sin omitir controles de jurisdicción, legitimación, prescripción/caducidad ni vacíos probatorios.

## Expediente de la causa (si existe)

Si el usuario aporta una ruta de expediente o existe `_dossier/00_FICHA_CAUSA.md` en la carpeta del caso, leé el dossier primero (o ejecutá `ar-ingesta-expediente` / `argentina/ingesta-expediente-SKILL.md` si solo hay archivos crudos) y citá siempre fojas, archivo y fecha verificados. Nunca copies expedientes ni `_dossier/` dentro del repositorio.
