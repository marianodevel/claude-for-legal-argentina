---
name: ar-ingesta-expediente
description: >-
  Ingesta un expediente judicial o administrativo local (carpeta o archivos PDF/DOCX/imágenes) y genera un dossier estructurado reusable en _dossier/ fuera del repositorio.
---

# Ingesta de expedientes

Esta skill es un wrapper universal (compatible con Antigravity, OpenCode, Codex y Cursor) que remite directamente a los archivos canónicos del repositorio sin duplicarlos.

## Lectura obligatoria antes de ejecutar

- `argentina/ingesta-expediente-SKILL.md`
- `argentina/CLAUDE.md`
- `argentina/marcadores-GLOSARIO.md`

Si existe `argentina/legal.local.md`, leelo también para aplicar la configuración del estudio.

## Instrucciones

- Si el expediente tramita en la Provincia de Santa Cruz, cargá además `argentina/santacruz-CLAUDE.md` y el perfil provincial correspondiente según la materia identificada.
- **Nunca** copies ni guardes archivos del expediente ni la carpeta `_dossier/` dentro del repositorio git. Por defecto, generá `_dossier/` dentro de la carpeta externa del expediente aportada por el usuario (o en pantalla si se pasó un solo archivo o se pidió no escribir en disco).
- Recordá al usuario el resguardo de secreto profesional y datos personales (`Ley 25.326`) cuando trabaje con expedientes sin anonimizar en modelos en la nube.
