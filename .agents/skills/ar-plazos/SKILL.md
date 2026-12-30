---
name: ar-plazos
description: >-
  Computa plazos procesales y administrativos en derecho argentino (federal, CABA, PBA). En causas provinciales de Santa Cruz derivar a ar-plazos-santacruz.
---

# Cómputo de plazos procesales y administrativos (Argentina)

Esta skill es un wrapper universal (compatible con Antigravity, OpenCode, Codex y Cursor) que remite directamente a los archivos canónicos del repositorio sin duplicarlos.

## Lectura obligatoria antes de ejecutar

- `argentina/plazos-SKILL.md`
- `argentina/marcadores-GLOSARIO.md`

Si existe `argentina/legal.local.md`, leelo también para aplicar la configuración del estudio.

## Instrucciones

Si la causa es provincial de Santa Cruz, **detené esta skill y usá `ar-plazos-santacruz`** (`argentina/santacruz/plazos-santacruz-SKILL.md`). En los demás casos, exigí la fecha de notificación efectiva y seguí `argentina/plazos-SKILL.md`.

## Expediente de la causa (si existe)

Si el usuario aporta una ruta de expediente o existe `_dossier/00_FICHA_CAUSA.md` en la carpeta del caso, leé el dossier primero (o ejecutá `ar-ingesta-expediente` / `argentina/ingesta-expediente-SKILL.md` si solo hay archivos crudos) y citá siempre fojas, archivo y fecha verificados. Nunca copies expedientes ni `_dossier/` dentro del repositorio.
