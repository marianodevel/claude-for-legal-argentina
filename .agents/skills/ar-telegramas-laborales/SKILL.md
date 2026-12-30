---
name: ar-telegramas-laborales
description: >-
  Redacta telegramas laborales y cartas documento bajo derecho argentino actualizado (DNU 70/2023, Ley 27.742 y Ley 27.802).
---

# Redacción de telegramas laborales y cartas documento

Esta skill es un wrapper universal (compatible con Antigravity, OpenCode, Codex y Cursor) que remite directamente a los archivos canónicos del repositorio sin duplicarlos.

## Lectura obligatoria antes de ejecutar

- `argentina/laboral/telegrama/telegramas-SKILL.md`
- `argentina/laboral/telegrama/reglas-normativas.md`
- `argentina/laboral/telegrama/tipos-de-telegrama.md`
- `argentina/laboral-CLAUDE.md`
- `argentina/santacruz/laboral-santacruz-CLAUDE.md`

Si existe `argentina/legal.local.md`, leelo también para aplicar la configuración del estudio.

## Instrucciones

Verificá fecha del acto extintivo o hecho para aplicar el régimen correcto (pre/post Ley 27.742 y Ley 27.802, incl. derogación de Ley 24.013 arts. 8–11/15, 25.323, 25.345 y art. 50 Ley 26.844). En Santa Cruz, controlá `argentina/santacruz/laboral-santacruz-CLAUDE.md` (Ley 2450, Ley 1444 y falta de adhesión a Ley 27.348).

## Expediente de la causa (si existe)

Si el usuario aporta una ruta de expediente o existe `_dossier/00_FICHA_CAUSA.md` en la carpeta del caso, leé el dossier primero (o ejecutá `ar-ingesta-expediente` / `argentina/ingesta-expediente-SKILL.md` si solo hay archivos crudos) y citá siempre fojas, archivo y fecha verificados. Nunca copies expedientes ni `_dossier/` dentro del repositorio.
