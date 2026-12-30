---
name: ar-bucles-revision
description: >-
  Revisa y audita escritos jurídicos argentinos mediante el bucle de fundamentación y verificación de marcadores y citas.
---

# Bucle de fundamentación y revisión de escritos

Esta skill es un wrapper universal (compatible con Antigravity, OpenCode, Codex y Cursor) que remite directamente a los archivos canónicos del repositorio sin duplicarlos.

## Lectura obligatoria antes de ejecutar

- `argentina/bucles-SKILL.md`
- `argentina/marcadores-GLOSARIO.md`

Si existe `argentina/legal.local.md`, leelo también para aplicar la configuración del estudio.

## Instrucciones

Revisá el borrador o escrito siguiendo las pasadas de `argentina/bucles-SKILL.md`. Controlá citas, reformas normativas vigentes (especialmente 2023–2026) y marcadores pendientes.

## Expediente de la causa (si existe)

Si el usuario aporta una ruta de expediente o existe `_dossier/00_FICHA_CAUSA.md` en la carpeta del caso, leé el dossier primero (o ejecutá `ar-ingesta-expediente` / `argentina/ingesta-expediente-SKILL.md` si solo hay archivos crudos) y citá siempre fojas, archivo y fecha verificados. Nunca copies expedientes ni `_dossier/` dentro del repositorio.
