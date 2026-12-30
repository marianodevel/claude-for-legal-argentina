# ingesta-expediente · Skill transversal de ingesta de expedientes

> Skill reutilizable. Opera junto con `argentina/CLAUDE.md`, `argentina/marcadores-GLOSARIO.md` y el perfil de materia/provincia correspondiente.
> Compatible con **Antigravity, OpenCode, Claude Code, Codex CLI, Cursor, Gemini CLI** y (sin filesystem local) **Claude.ai Projects**.

---

## Función

Convertir una carpeta de expediente real (descargas de **SNE/SIPED Santa Cruz**, **PJN**, **MEV PBA**, **GDE** administrativo o carpeta de estudio) o un conjunto de archivos sueltos (`.pdf`, `.docx`, `.txt`, `.md`, imágenes) en un **dossier estructurado reusable** (`_dossier/`), para que las demás skills (`ar-diagnostico`, `ar-plazos`, `ar-plazos-santacruz`, `ar-escritos-*`, `ar-telegramas-laborales`, `ar-descargos-transito`, `ar-bucles-revision`) trabajen sobre hechos, fojas y fechas verificadas sin releer cientos de páginas en cada consulta.

Esta skill **no opina sobre el fondo ni redacta el escrito definitivo**: organiza la evidencia, detecta plazos/notificaciones y señala vacíos probatorios.

---

## Guardrails obligatorios de privacidad y git

1. **PROHIBIDO copiar, mover o guardar archivos del expediente ni `_dossier/` dentro del repositorio git.**
2. **Ubicación por defecto:** escribir los 5 archivos del dossier en `<carpeta_expediente>/_dossier/` (fuera del repositorio).
   - Si el usuario aporta **un solo archivo** o pide expresamente **no escribir en disco**, entregar el dossier directamente en la respuesta (o pedir una ruta externa).
   - Confirmar siempre con la ruta absoluta que `_dossier/` quede fuera de `claude-for-legal-argentina/`.
3. **Secreto profesional y protección de datos personales (`Ley 25.326`):**
   - Los expedientes suelen contener DNI, datos de niños/niñas/adolescentes, historias clínicas, domicilios, cuentas bancarias o causas penales.
   - Antes de procesar un expediente sin anonimizar en un **modelo en la nube**, recordar al abogado que evalúe anonimizar datos identificatorios o utilizar un **modelo local** (por ejemplo, vía OpenCode).
4. **Cero invención:** nunca asumir el contenido de fojas, actos, cédulas, contratos o pericias no leídos. Usar los marcadores canónicos de `argentina/marcadores-GLOSARIO.md` (`[CONFIRMADO]`, `[A VERIFICAR]`, `[PENDIENTE]`, `[ALERTA PLAZO FATAL: ...]`, `[VACÍO PROBATORIO: ...]`).

---

## Estructura estándar de `_dossier/` (5 archivos Markdown concisos)

Generar siempre estos 5 archivos en `<carpeta_expediente>/_dossier/` (en Claude.ai Projects, emitir las mismas 5 secciones en el chat):

### 1. `00_FICHA_CAUSA.md`
- **Bloque superior de alertas críticas:** `[ALERTA PLAZO FATAL: ...]` (si surgen vencimientos o notificaciones recientes sin escrito posterior).
- **Carátula** exacta y **n.º de expediente**.
- **Jurisdicción, fuero, circunscripción, juzgado/secretaría u organismo** (y perfil normativo del repositorio que corresponde cargar, p. ej. `argentina/santacruz/laboral-santacruz-CLAUDE.md` o `argentina/administrativo/administrativo-SANTACRUZ-CLAUDE.md`).
- **Partes, rol del cliente y letrados** (patrocinante/apoderado, domicilios electrónicos/procesales verificados).
- **Objeto, pretensiones y cuantía/base regulatoria** (si surge de las actuaciones).
- **Etapa procesal actual** y **próximo acto pendiente**.

### 2. `01_CRONOLOGIA_ACTUACIONES.md`
Tabla cronológica estricta:

| Fecha | Fojas / Archivo | Actuación | Emisor | Estado / Notificación |
|---|---|---|---|---|

- Separar con claridad las **actuaciones firmes** de los **traslados, vistas o recursos pendientes**.
- Si una fecha no es legible o falta el cargo, marcar `[A VERIFICAR]` o `[PENDIENTE]`.

### 3. `02_HECHOS_Y_PRUEBA.md`
- **Hechos admitidos / no controvertidos** (con cita de dónde surge cada admisión).
- **Hechos controvertidos** (distinguiendo siempre lo **probado** de lo **meramente alegado** por cada parte).
- **Mapa de prueba** (`Ofrecida | Producida | Pendiente | Desestimada / Caduca`), indicando documental, informativa, testimonial, pericial, confesional u otras.
- **Lista consolidada de `[VACÍO PROBATORIO: ...]`** cruzada contra todo el expediente real.

### 4. `03_RESOLUCIONES_Y_PLAZOS.md`
- Listado de **providencias, interlocutorias, sentencias, dictámenes y actos administrativos** con su parte dispositiva resumida y cita exacta `[fs. X / archivo.pdf, fecha]`.
- **Constancias de notificación** (SNE/SIPED, cédula electrónica o papel, notificación personal, telegrama/carta documento, edictos) con fecha literal de emisión/disponibilidad/recepción.
- **Regla de oro:** *sin fecha de notificación verificada, no calcular ningún vencimiento.* Dejar los datos listos para pasarlos directamente a `ar-plazos-santacruz` (Santa Cruz, receso 21/12–31/01) o `ar-plazos` (federal/CABA/PBA).

### 5. `04_INVENTARIO_ARCHIVOS.md`
- Tabla con **todos** los archivos detectados en la carpeta del expediente:
  `Archivo | Formato | Páginas | Tipo (Texto digital / Escaneado) | Estado de lectura | Observaciones`
- Estados permitidos: `Leído completo`, `Lectura visual prioritaria (págs. X–Y)`, `[ESCANEO NO LEÍDO / A VERIFICAR]`, `[ILEGIBLE / A VERIFICAR]`.
- Sección aparte de **piezas faltantes mencionadas en autos** marcadas `[PENDIENTE]` (p. ej. "contestación citada en proveído de fs. 45 pero ausente en la carpeta").

---

## Estrategia operativa según tamaño y formato

1. **Expediente chico (≤ 30 páginas de texto digital):**
   - Lectura directa de todos los archivos y generación del dossier en una sola pasada.
2. **Expediente mediano o grande (> 30 páginas o mixto con PDFs escaneados):**
   - **Paso 1 — Inventario:** listar archivos, tamaños y cantidad de páginas; detectar cuáles tienen capa de texto y cuáles son escaneados (p. ej. con `pdftotext` o `pypdf`).
   - **Paso 2 — Extracción de texto:** extraer los PDFs digitales a un directorio temporal **fuera del repo** (p. ej. `/tmp/expediente_txt/`) preservando marcadores `--- PAGE N ---` para no perder trazabilidad.
   - **Paso 3 — Lectura visual selectiva (escaneados):** leer con herramienta visual (`page_image`) **solo las piezas críticas**: demanda o reclamo inicial, contestación, última providencia/resolución, cédulas/notificaciones, sentencia y conclusiones de pericias. Anexos voluminosos o prueba documental repetitiva no prioritaria se registran como `[ESCANEO NO LEÍDO / A VERIFICAR]` en `04_INVENTARIO_ARCHIVOS.md`.
   - **Paso 4 — Expediente muy grande (> 150 páginas o > 20 archivos):** dividir la lectura por tramos o subagentes independientes (en paralelo si la herramienta lo permite) y consolidar luego los 5 archivos de `_dossier/`.
3. **Actualización incremental:**
   - Si `<carpeta_expediente>/_dossier/04_INVENTARIO_ARCHIVOS.md` ya existe y se agregan nuevas actuaciones, procesar **únicamente** los archivos nuevos/modificados y actualizar `00_FICHA_CAUSA.md`, `01_CRONOLOGIA_ACTUACIONES.md`, `02_HECHOS_Y_PRUEBA.md` (si corresponde), `03_RESOLUCIONES_Y_PLAZOS.md` y `04_INVENTARIO_ARCHIVOS.md`.
4. **Uso en Claude.ai Projects (sin acceso a filesystem local):**
   - Aplicar exactamente la misma estructura de 5 secciones en una respuesta única sobre los archivos subidos al Project, indicando al usuario que puede guardar ese texto para reutilizarlo en chats posteriores del mismo expediente.

---

## Reglas de citación interna (para todas las skills posteriores)

- Toda afirmación fáctica o procesal redactada a partir del expediente debe llevar referencia trazable: **`[fs. X / nombre_archivo.pdf, DD/MM/AAAA]`**.
- Si el archivo no muestra foliatura visible, citar página del PDF: **`[pág. Y de nombre_archivo.pdf, DD/MM/AAAA]`**.
- Nunca inventar fojas, fechas, montos, firmas ni constancias de notificación.
- Si existe contradicción entre dos piezas del expediente, señalarla expresamente con ambos respaldos y `[A VERIFICAR]`.

---

## Checklist final de salida

- [ ] `_dossier/` está **fuera** del repositorio git (o se entregó en pantalla si el usuario lo pidió).
- [ ] Los 5 archivos (`00` a `04`) están generados y coherentes entre sí.
- [ ] Se indicó qué perfil normativo del repo cargar para la siguiente consulta (materia + jurisdicción).
- [ ] Se informó si hay archivos escaneados no leídos o piezas faltantes (`[ESCANEO NO LEÍDO / A VERIFICAR]`, `[PENDIENTE]`).
- [ ] Se recordó la precaución de secreto profesional (`Ley 25.326`) si el usuario procesó datos sensibles en la nube.
