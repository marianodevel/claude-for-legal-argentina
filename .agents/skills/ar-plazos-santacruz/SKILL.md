---
name: ar-plazos-santacruz
description: >-
  Computa plazos procesales civiles y comerciales de la Provincia de Santa Cruz (Ley 1418/3453, receso del 21/12 al 31/01, notif. electrónica y cargo art. 124).
---

# Cómputo de plazos procesales · Santa Cruz

Esta skill es un wrapper universal (compatible con Antigravity, OpenCode, Codex y Cursor) que remite directamente a los archivos canónicos del repositorio sin duplicarlos.

## Lectura obligatoria antes de ejecutar

- `argentina/santacruz/plazos-santacruz-SKILL.md`
- `argentina/santacruz-CLAUDE.md`

Si existe `argentina/legal.local.md`, leelo también para aplicar la configuración del estudio.

## Instrucciones

Aplicá estrictamente `argentina/santacruz/plazos-santacruz-SKILL.md` (receso 21/12 al 31/01, notificación electrónica, cargo art. 124 y plazos de honorarios Ley 3950). No uses la feria nacional ni de PBA.

## Expediente de la causa (si existe)

Si el usuario aporta una ruta de expediente o existe `_dossier/00_FICHA_CAUSA.md` en la carpeta del caso, leé el dossier primero (o ejecutá `ar-ingesta-expediente` / `argentina/ingesta-expediente-SKILL.md` si solo hay archivos crudos) y citá siempre fojas, archivo y fecha verificados. Nunca copies expedientes ni `_dossier/` dentro del repositorio.
