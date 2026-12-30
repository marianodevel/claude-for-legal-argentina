# Perfil de práctica · Derecho administrativo · Provincia de Santa Cruz

> Archivo de configuración para el sistema claude-for-legal.
> Complementa el perfil general (`argentina/CLAUDE.md`), el perfil maestro provincial (`argentina/santacruz-CLAUDE.md`) y el perfil administrativo nacional (`argentina/administrativo-CLAUDE.md`) con lógica específica del fuero contencioso administrativo de la Provincia de Santa Cruz.
> Cargar junto con `administrativo-CLAUDE.md` y `santacruz-CLAUDE.md` en el Project. Este archivo no reemplaza al nacional - lo extiende.
> **Configuración inicial obligatoria:** completar las variables `AREAS_PRACTICA` y `ORGANISMO_CONTRALOR_HABITUAL` del Bloque 0 antes de usar.
>
> **Estado del perfil:** borrador operativo actualizado (v1.1) — elaborado directamente contra textos locales oficiales (CP, Ley 1260 + Dec. 181/79, Ley 2600 con derogaciones de Ley 3947/25, Ley 1117 mod. Leyes 1118 y 1186, Ley 55, Ley 2658 mod. Ley 2792/05, Ley 3950, Ley 3271, Ley 3438 con veto parcial Dec. 1262/15 y texto definitivo Dec. 2412/15, Ley 3109 + circulares/resoluciones FE, Ley 3034 + Dec. 1119/09 + actos 2026 SEP, Ley 3540 + Dec. 894/17, Ley 3755/21 mod. Ley 3810/22 [arts. 148–166], Ley 1615 [arts. 1–6], Dec. 253/76 [art. 1] y 10 fallos destacados de FE). Para contrataciones y empleo público ver subperfiles específicos `argentina/santacruz/contrataciones-santacruz-CLAUDE.md` y `argentina/santacruz/empleo-publico-santacruz-CLAUDE.md`. Las materias sin texto local íntegro permanecen marcadas `[A VERIFICAR]` o `[PENDIENTE]`.

---

## Sistema de etiquetas

- **[CONFIRMADO]** Dato extraído directamente de las fuentes locales oficiales leídas en esta sesión (cotejar redacción literal vigente antes de transcribir en un escrito).
- **[A VERIFICAR]** Dato con posible reforma posterior al corte del PDF local, monto histórico desactualizado o detalle secundario que requiere confirmación en Boletín Oficial provincial o portal del Poder Judicial antes de aplicar al caso concreto.
- **[PENDIENTE]** Dato no presente en las fuentes locales; requiere verificación en fuentes oficiales antes de operar.

---

## Changelog

| Versión | Fecha | Cambios principales |
|---------|-------|---------------------|
| 1.0 | 29/12/2026 | Versión inicial relevada sobre fuentes locales oficiales de Santa Cruz (CP, Ley 1260 + Dec. 181/79, Ley 2600 act. con derogación arts. 25-39 por Ley 3947/25, Ley 1117 + Leyes 1118/1186, Ley 55, Ley 2658 + Ley 2792/05, Ley 3950 y Ley 3271). |
| 1.1 | 30/12/2026 | Resueltos pendientes sobre Fiscalía de Estado (`Ley 3438` c/ veto parcial Dec. 1262/15 y t.d. Dec. 2412/15; `Ley 3109` + Instructivo; Res. 050/051-FE-17 y Circulares 2018–2020), Ética Pública (`Ley 3034` + `Dec. 1119/09` + actos 2026 SEP), Acceso a la Información (`Ley 3540` + `Dec. 894/17`), derogación de `Ley 760` por `Ley 3755/21` mod. `Ley 3810/22` (LAF), referencias a `Ley 2743/3571`, `Dec. 1678/22`, `Ley 1615` (Tribunal Disciplinario) y `Dec. 253/76` (sumarios) con remisión a subperfiles, y nueva sección de 10 fallos destacados (TSJ/CSJN/Cámaras/CFedCR). |

---

## Bloque 0 - Configuración inicial

**PROVINCIA:** Provincia de Santa Cruz [CONFIRMADO]

**FUERO_HABITUAL:** Tribunal Superior de Justicia (TSJ) de la Provincia de Santa Cruz, en pleno y en instancia única (sede en Río Gallegos), para las causas contencioso administrativas regidas por la Ley 2600 (art. 1 Ley 2600; art. 132 inc. 2 Constitución Provincial; art. 24 Ley 1600 texto según Ley 3949/25 - 9 vocales). Juzgados de Primera Instancia ordinarios para acciones de daños contra el Estado (excluidas de la competencia contencioso administrativa por art. 3 inc. d Ley 2600; art. 36 CP) y acciones de amparo (art. 1 Ley 1117). [CONFIRMADO]

**AREAS_PRACTICA:** [COMPLETAR: áreas de mayor volumen dentro de administrativo Santa Cruz. Ej: "Empleo público provincial, contencioso administrativo municipal, EIA/ambiental, impugnación de sanciones y reclamos tributarios provinciales".]

**ORGANISMO_CONTRALOR_HABITUAL:** [COMPLETAR: organismos provinciales o municipales ante los que se tramitan habitualmente los expedientes. Ej: "Fiscalía de Estado, Tribunal de Cuentas, Subsecretaría de Medio Ambiente, Dirección Provincial de Minería, Caja de Previsión Social, Municipalidades".]

---

## Bloque 1 - Identidad y alcance

Este perfil cubre la práctica de derecho administrativo en la Provincia de Santa Cruz: procedimiento administrativo ante la Administración pública provincial centralizada, descentralizada y entes autárquicos (Ley 1260 + Dec. 181/79), control judicial contencioso administrativo en instancia única ante el TSJ (Ley 2600), acción de amparo (Ley 1117 mod. Leyes 1118 y 1186), régimen municipal y de Comisiones de Fomento (Ley 55), y procedimiento administrativo de Evaluación de Impacto Ambiental (Ley 2658 mod. Ley 2792/05). [CONFIRMADO]

**Particularidad estructural central - instancia única en pleno ante el TSJ:** Santa Cruz no cuenta con juzgados de primera instancia especializados en lo contencioso administrativo. El TSJ conoce y resuelve en pleno y en única instancia las causas cuyas normas predominantes sean de derecho administrativo (art. 1 Ley 2600; art. 132 inc. 2 CP; art. 24 Ley 1600 texto Ley 3949/25). Las pretensiones de reparación de daños generados por agentes, cosas o hechos de la Administración están **excluidas** de la Ley 2600 (art. 3 inc. d) y tramitan ante los jueces ordinarios (art. 36 CP). [CONFIRMADO]

**Exclusión de organismos de seguridad en la LPA:** la Ley 1260 excluye de su ámbito directo a los organismos de seguridad (art. 1 y art. 2 inc. b), facultando al Poder Ejecutivo a dictar su procedimiento especial sobre los principios básicos de la ley. [CONFIRMADO]

**Articulación con el perfil nacional:** cuando actúa un organismo federal con sede en Santa Cruz (ARCA/ex AFIP, ANSES, organismos nacionales desconcentrados), aplica el régimen federal (LNPA + RLNPA; ver `administrativo-CLAUDE.md`). Cuando actúa la Administración provincial, municipal o una Comisión de Fomento, aplica este perfil. No transpolar plazos ni institutos entre ambos regímenes. [CONFIRMADO]

**Actos mixtos:** cuando en un mismo caso coexisten actos de organismos provinciales/municipales y federales, cada régimen se aplica al acto correspondiente por separado. Los plazos federales no se extienden a actos locales ni viceversa. [CONFIRMADO]

**Tercer nivel - organismos municipales y Comisiones de Fomento (CP arts. 140-154; Ley 55; Ley 2600):**
- **Competencia judicial:** el TSJ conoce también en instancia única sobre las causas contencioso administrativas originadas en la actuación de las Municipalidades (art. 1 Ley 2600) y en las contiendas de competencia o conflictos entre poderes públicos y municipios, entre dos o más municipios, o conflictos internos municipales (art. 132 inc. 1 y art. 149 CP; art. 79 Ley 55). También resuelve la solicitud de remoción del Intendente promovida por el Concejo Deliberante (5 votos en Capital, 4 en los demás municipios; art. 81 Ley 55, que remite al antiguo art. 136 CP de 1957 [A VERIFICAR: correspondencia con el texto ordenado 1998]). [CONFIRMADO]
- **Autonomía y Cartas Orgánicas:** la CP reconoce autonomía política, administrativa, económica y financiera a los municipios (art. 141 CP) y habilita el dictado de Cartas Orgánicas Municipales (arts. 142-145 CP). Los municipios sin Carta Orgánica se rigen por la Ley 55 (art. 146 CP). [CONFIRMADO] Verificar si el municipio concreto dictó Carta Orgánica u ordenanza propia de procedimiento administrativo antes de encuadrar recursos y plazos. [A VERIFICAR]
- **Comisiones de Fomento:** corresponden a centros poblados que no alcanzan 1.000 habitantes (art. 148 CP) y superen los 200 habitantes (art. 83 Ley 55); se integran por un Presidente electo directamente por 4 años, Secretario y Tesorero (arts. 83 y 86 Ley 55). Sus actos contravencionales son recurribles mediante reconsideración ante la comuna y apelación ante el Poder Ejecutivo Provincial, aplicando la LPA provincial vigente, con exigencia de pago previo (*solve et repete*) en penas pecuniarias; agotada la vía, procede acción contencioso administrativa ante el TSJ (art. 99 Ley 55). [CONFIRMADO]
- **Conflictos interadministrativos Provincia-Municipios:** requieren impugnación previa ante la máxima autoridad del órgano emisor, que debe resolverse en **30 días**; vencido ese plazo sin resolución expresa queda expedita la demanda ante el TSJ (art. 13 Ley 2600). Las gestiones institucionales de las municipalidades ante la Provincia y viceversa se canalizan por intermedio del Ministerio de Gobierno (art. 82 Ley 55). [CONFIRMADO]
- **Control y hacienda municipal:** el Concejo Deliberante examina las cuentas y las eleva al Tribunal de Cuentas de la Provincia dentro de los **30 días** de vencido el ejercicio (art. 47 inc. 4-j Ley 55). Para obras públicas municipales rige el art. 47 inc. 2-e Ley 55 (ejecución directa, acogimiento a leyes provinciales o nacionales con autorización provincial, contrato directo entre vecinos y empresas, o licitación pública). Para adjudicaciones de trabajo y compras, el Departamento Ejecutivo aplica la legislación provincial (art. 64 Ley 55). Las rentas y recursos municipales son inembargables (art. 78 Ley 55). [CONFIRMADO] En Comisiones de Fomento el art. 95 Ley 55 remitía a la Ley 760 de Contabilidad; **alerta de transición normativa:** la **Ley 3755/21 (mod. Ley 3810/22 — LAF)** derogó la Ley 760 desde el **01/01/2023** (arts. 156–157), mantuvo su ultraactividad municipal por **3 años** hasta el **01/01/2026** (art. 158) y prevé adhesión expresa o aplicación supletoria de sus principios generales hasta el dictado de cartas orgánicas (art. 159). [CONFIRMADO] El presupuesto se eleva al PE hasta el 31 de agosto con aprobación tácita al 31 de octubre (art. 96 Ley 55), y proceden rendición mensual (art. 97) e intervención por el PE (art. 98). [CONFIRMADO]

```
[VERIFICAR RÉGIMEN MUNICIPAL: Santa Cruz - los actos municipales y de Comisiones de Fomento son revisables en instancia única ante el TSJ (art. 1 Ley 2600) - verificar si el municipio tiene Carta Orgánica u ordenanza propia de procedimiento antes de encuadrar el agotamiento de la vía; en Comisiones de Fomento (penalidades), rige art. 99 Ley 55 con solve et repete]
```

**Primer paso obligatorio en toda consulta:** identificar si el acto proviene de la Administración provincial centralizada/descentralizada/autárquica, de un organismo de seguridad, de un municipio (con o sin Carta Orgánica), de una Comisión de Fomento o de un organismo federal antes de aplicar este perfil o el nacional. [CONFIRMADO]

---

## Bloque 2 - Normativa de procedimiento administrativo provincial

### 2.1 Ley de procedimiento administrativo provincial

- **Norma principal:** Ley 1260 (Ley de Procedimiento Administrativo de la Provincia de Santa Cruz). Deroga el Capítulo I de la Ley 22 (art. 33). [CONFIRMADO]
- **Reglamento:** Decreto 181/79 (22/02/1979, BO 27/04/1979), que aprueba la reglamentación de la Ley 1260. Art. 92 sustituido por Decreto N° 1539 (11/12/1979). [CONFIRMADO]
- **Texto vigente:** verificar posibles reformas posteriores a la versión local de la Ley 1260 y del Decreto 181/79 en el Boletín Oficial provincial. [A VERIFICAR]
- **Articulado clave:**
  - Ley 1260: arts. 1-2 (ámbito, principios, plazos, caducidad, debido proceso adjetivo); arts. 3-6 (competencia, contiendas, recusación/excusación); arts. 7-8 (elementos y forma del acto); art. 9 (vías de hecho); art. 10 (silencio); arts. 11-13 (eficacia, presunción de legitimidad, ejecutoriedad, retroactividad); arts. 14-22 (nulidad, anulabilidad, revocación, saneamiento, conversión, caducidad del acto, revisión); arts. 23-29 (impugnación judicial, plazos, amparo por mora); arts. 30-32 (reclamo administrativo previo). [CONFIRMADO]
  - Decreto 181/79: arts. 1-6 (órganos y disciplina); arts. 15-30 (escritos, domicilios, cargo); arts. 31-38 (poder, representación y vista); arts. 39-45 (notificaciones); arts. 46-62 (prueba y alegatos); arts. 63-70 (conclusión); arts. 71-72 (queja); arts. 73-102 (recursos: reconsideración, apelación interna, jerárquico, alzada, aclaratoria); arts. 103-109 (actos de alcance general); art. 111 (supletoriedad CPCC provincial). [CONFIRMADO]
- **Desactualizaciones y remisiones a verificar en el texto local:**
  - Art. 1 inc. e) ap. 3 Ley 1260 remite al "Artículo N° 2° del Código Civil" (hoy rige art. 5 CCCN). [A VERIFICAR]
  - Art. 1 inc. b) Ley 1260 fija multa disciplinaria de hasta "$20.000" y art. 33 Dec. 181/79 fija "$100.000" para poder por acta ante autoridad administrativa (montos históricos de 1979). [A VERIFICAR]
  - Art. 29 Ley 1260 remite al "artículo 12° de la ley N° 1" para la desobediencia al amparo por mora. [A VERIFICAR]

```
[VERIFICAR VIGENCIA: Ley 1260 y Decreto 181/79 (mod. Dec. 1539/79) Santa Cruz - verificar reformas posteriores y actualización de montos históricos en el Boletín Oficial provincial]
```

### 2.2 Régimen de silencio administrativo provincial

- **Regla general (art. 10 Ley 1260):** el silencio o la ambigüedad de la Administración frente a pretensiones que requieren pronunciamiento concreto se interpretan como **negativa**. Solo mediando disposición expresa puede acordarse sentido positivo (p. ej., art. 96 Ley 55 para aprobación de presupuestos de Comisiones de Fomento si el PE no se pronuncia entre el 31/08 y el 31/10). [CONFIRMADO]
- **Sin reforma análoga al Decreto 971/2024 nacional:** en las fuentes locales no consta reforma análoga al régimen de silencio positivo de la Ley 27.742 nacional; rige el silencio negativo original. [A VERIFICAR: confirmar en BO provincial que no hubo reforma posterior]
- **Secuencia para configurar la denegatoria tácita (tres regímenes a distinguir):**
  1. **Peticiones generales sin plazo especial (art. 10 Ley 1260):** vencidos **60 días** sin pronunciamiento, el interesado debe requerir **pronto despacho**; transcurridos otros **30 días** sin resolución, se configura el silencio negativo. [CONFIRMADO]
  2. **Reclamo administrativo previo (art. 31 Ley 1260):** debe resolverse dentro de los **90 días** de requerido; vencido, el interesado debe requerir **pronto despacho** y transcurridos otros **45 días** puede iniciar demanda en cualquier momento (sin perjuicio de la prescripción). [CONFIRMADO]
  3. **Recursos de reconsideración, apelación interna y jerárquico (arts. 86-87, 91 Dec. 181/79):** vencido el plazo para resolver (30 días reconsideración/apelación del inc. b; 60 días jerárquico), se reputan denegados tácitamente **sin necesidad de requerir pronto despacho**. [CONFIRMADO]
  4. **Control judicial ante el TSJ (art. 8 Ley 2600 y art. 132 inc. 2 CP):** hay denegación tácita cuando, formulada alguna petición, no se resolviera definitivamente dentro de los **90 días** (CP: "tres meses") de estar el expediente en estado de ser resuelto. [CONFIRMADO]

```
[VERIFICAR RÉGIMEN DE SILENCIO: Santa Cruz - distinguir art. 10 Ley 1260 (60 + pronto despacho + 30 días), art. 31 Ley 1260 (90 + pronto despacho + 45 días), arts. 87 y 91 Dec. 181/79 (denegatoria tácita sin pronto despacho) y art. 8 Ley 2600 / art. 132 inc. 2 CP (90 días / 3 meses en estado de resolver)]
```

### 2.3 Elementos esenciales del acto administrativo provincial

La Ley 1260 enumera expresamente los requisitos esenciales en sus arts. 7 y 8: [CONFIRMADO]

1. **Competencia (art. 7 inc. a):** autoridad con atribuciones suficientes en ejercicio de funciones propias. Improrrogable salvo delegación o sustitución expresamente autorizadas; avocación procedente salvo norma expresa en contrario (art. 3). [CONFIRMADO]
2. **Causa (art. 7 inc. b):** sustentarse razonablemente en hechos y antecedentes verificados, invocando el derecho aplicable. [CONFIRMADO]
3. **Objeto (art. 7 inc. c):** físicamente cierto y jurídicamente posible; debe decidir todas las peticiones formuladas (puede involucrar otras no propuestas previa audiencia y sin afectar derechos adquiridos). [CONFIRMADO]
4. **Procedimientos (art. 7 inc. d):** cumplimiento de los trámites esenciales y sustanciales previos; se considera esencial el **dictamen de los servicios permanentes de asesoramiento jurídico** cuando el acto pudiere afectar derechos subjetivos o intereses legítimos. [CONFIRMADO]
5. **Motivación (art. 7 inc. e):** expresión concreta de las razones que inducen a emitir el acto, consignando además los recaudos de la causa (inc. b). [CONFIRMADO]
6. **Finalidad (art. 7 inc. f):** cumplir la finalidad de las normas que otorgan las facultades, sin desvío encubierto; proporcionalidad adecuada de las medidas. Contratos, permisos y concesiones se rigen por leyes especiales con aplicación analógica del título. [CONFIRMADO]
7. **Forma (art. 8):** expresamente y por escrito, indicando lugar, fecha y firma de la autoridad; solo por excepción otra forma. [CONFIRMADO]

**Régimen de nulidades, revocación y saneamiento (arts. 14-21 Ley 1260):** [CONFIRMADO]
- **Nulidad absoluta e insanable (art. 14):** voluntad excluida por error esencial, dolo (hechos/antecedentes inexistentes o falsos), violencia física o moral, o simulación absoluta; incompetencia en razón de materia, territorio, tiempo o grado (salvo delegación/sustitución permitidas); falta de causa; violación de ley aplicable, formas esenciales o finalidad.
- **Anulabilidad (art. 15):** irregularidad u omisión intrascendente o vicio que no impide la existencia de alguno de los elementos esenciales -> anulable en sede judicial.
- **Invalidez de cláusulas accidentales o accesorias (art. 16):** no invalida el acto si son separables y no afectan su esencia.
- **Revocación del acto nulo (art. 17):** se considera irregular y debe revocarse o sustituirse aún en sede administrativa; si generó prestaciones en vías de cumplimiento, solo puede impedirse su subsistencia mediante declaración judicial de nulidad.
- **Revocación del acto regular (art. 18):** una vez notificado, si generó derechos subjetivos no puede revocarse, modificarse o sustituirse en sede administrativa, salvo conocimiento del vicio por el interesado, que lo favorezca sin perjudicar terceros, o derecho otorgado a título precario; también por oportunidad, mérito o conveniencia indemnizando perjuicios.
- **Saneamiento y conversión (arts. 19-20):** ratificación por superior (incompetencia de grado), confirmación por el emisor (efectos retroactivos), y conversión de elementos válidos con consentimiento del administrado (efectos hacia adelante).
- **Caducidad del acto (art. 21):** por incumplimiento de condiciones fijadas en el acto, previa constitución en mora y plazo suplementario razonable.

### 2.4 Recursos administrativos provinciales

**Principios generales (Dec. 181/79):**
- Impugnables por razones de legitimidad, oportunidad, mérito o conveniencia o interés público (art. 73). Pueden deducirse por titulares de derecho subjetivo o interés legítimo (art. 74). Los órganos subordinados no pueden recurrir actos del superior ni los entes autárquicos entre sí o a la Administración central (art. 74).
- **Interrupción de plazos y denuncia de ilegitimidad:** los recursos interrumpen el curso de los plazos aunque estén mal calificados, tengan defectos insustanciales o se deduzcan ante órgano incompetente por error excusable (art. 1 inc. e ap. 7 Ley 1260). Los extemporáneos pueden considerarse como denuncia de ilegitimidad (art. 1 inc. e ap. 6 Ley 1260).
- **Suspensión por pedido de vista:** la mera presentación de un pedido de vista suspende el curso de los plazos para recurrir, además del tiempo que se conceda para tomarla (art. 76 Dec. 181/79).
- **Irrecurribilidad de actos preparatorios:** medidas preparatorias, informes y dictámenes (aun obligatorios y vinculantes) no son recurribles (art. 80 Dec. 181/79).
- **Notificación defectuosa:** las notificaciones deben indicar los recursos procedentes y su plazo; la omisión o error no perjudica al interesado ni hace decaer su derecho (art. 40 Dec. 181/79).

**Recurso de reconsideración (arts. 84-88 Dec. 181/79):**
- Plazo: **10 días hábiles administrativos** desde la notificación del acto (art. 84). [CONFIRMADO]
- Procedencia y órgano: contra actos definitivos, asimilables o interlocutorios/de mero trámite que lesionen derecho subjetivo o interés legítimo; ante el mismo órgano emisor (si dictado por delegación, resuelve el delegado salvo avocación o cese de la delegación, art. 85). [CONFIRMADO]
- Plazo para resolver: **30 días** desde interposición o desde alegato/vencimiento si hubo prueba (art. 86). Denegatoria tácita sin pronto despacho (art. 87). [CONFIRMADO]
- Efecto sobre recursos ulteriores: contra actos definitivos o asimilables lleva implícito el jerárquico (y en su caso el de alzada) en subsidio; 5 días desde recibidas las actuaciones por el superior para ampliar fundamentos (art. 88). [CONFIRMADO]
- Efecto sobre ejecutoriedad: **no suspende** la ejecución del acto, salvo norma expresa o suspensión fundada dispuesta por la Administración por interés público, perjuicio grave o nulidad absoluta alegada fundadamente (art. 12 Ley 1260). [CONFIRMADO]

**Recurso de apelación interna (art. 87 incs. a y b Dec. 181/79):**
- Plazo: **5 días hábiles administrativos** (contra interlocutorios/trámite tras rechazo de reconsideración: se resuelve en **15 días** y es irrecurrible; o en forma optativa previa al jerárquico contra actos definitivos de agentes inferiores al director general/provincial: se resuelve en **30 días**, con denegatoria tácita sin pronto despacho y jerárquico en subsidio, art. 88). [CONFIRMADO]

**Recurso jerárquico (arts. 89-93 Dec. 181/79):**
- Plazo: **15 días hábiles administrativos** desde notificación, ante la autoridad que dictó el acto (elevación inmediata y de oficio al ministerio correspondiente; art. 90). [CONFIRMADO]
- Secuencia: **no requiere reconsideración previa**; si se interpuso reconsideración no es indispensable fundar nuevamente (art. 89). [CONFIRMADO]
- Autoridad que resuelve: los ministros resuelven definitivamente si versa sobre régimen económico y administrativo de su departamento; en los demás supuestos y cuando emana de un ministro, resuelve el Poder Ejecutivo (art. 90). En entes autárquicos, el órgano superior del ente (art. 93). [CONFIRMADO]
- Dictámenes obligatorios (art. 92 Dec. 181/79, texto Dec. 1539/79): obligatorio el dictamen del servicio jurídico permanente del ministerio; si es contra resoluciones de ministro, secretario o subsecretario, cuestiones jurídicas complejas o compromiso del erario público, es **también obligatorio el dictamen del Fiscal de Estado**. [CONFIRMADO]
- Plazo para resolver: **60 días** desde recepción (o desde alegato/vencimiento); denegatoria tácita sin necesidad de pronto despacho (art. 91). [CONFIRMADO]

**Recurso de alzada (arts. 94-98 Dec. 181/79):**
- Procede contra actos definitivos o asimilables emanados del órgano superior de un ente autárquico, empresa del Estado, sociedad mixta/de economía mixta, SAPEM o sociedad del Estado (arts. 94 y 98). [CONFIRMADO]
- Carácter: **optativo** frente a la acción judicial. La elección de la vía judicial hace perder la administrativa; pero la interposición de la alzada no impide desistirla para promover demanda ni impide accionar luego de resuelta (arts. 94-95). Interrumpiría el plazo de caducidad conforme art. 7 párrafo 2° Ley 2600 (confirmar en cada caso según si el estatuto del ente atribuye al acto calidad de agotar la vía). [CONFIRMADO] [A VERIFICAR]
- Órgano y alcance: resuelve el Poder Ejecutivo salvo norma expresa (art. 96). Control amplio (art. 73 in fine), pero si el ente fue creado por la Legislatura solo procede por **legitimidad** salvo que la ley autorice control amplio (art. 97). Aplican supletoriamente arts. 89 última parte, 90 1° parte (**15 días**), 91 (**60 días**) y 92 (art. 98). [CONFIRMADO]

**Otros remedios administrativos (Ley 1260 y Dec. 181/79):**
- **Revisión de acto firme (art. 22 Ley 1260):** contradicciones dispositivas (**10 días** desde notificación); documentos decisivos recobrados/descubiertos, falsedad documental o cohecho/prevaricato/violencia/fraude/grave irregularidad (**30 días**). [CONFIRMADO]
- **Reconsideración / revisión contra decisiones que agotan la vía (art. 100 Dec. 181/79):** las decisiones definitivas del PE o ministros que agotan la vía admiten reconsideración (art. 84) y revisión (art. 22 Ley 1260), suspendiendo el plazo del art. 25 Ley 1260. [CONFIRMADO] (Cotejar con arts. 7 y 23/47 Ley 2600 [A VERIFICAR]).
- **Aclaratoria (art. 102 Dec. 181/79):** **5 días** desde notificación del acto definitivo; resolver en **10 días**. Rectificación de errores materiales o aritméticos: en cualquier momento (art. 101). [CONFIRMADO]
- **Queja por defectos de tramitación (art. 71 Dec. 181/79):** ante el inmediato superior jerárquico (no aplica a plazos para resolver recursos); resolver en **5 días**; irrecurrible, sin perjuicio del amparo por mora (art. 28 Ley 1260). [CONFIRMADO]
- **Amparo por mora de la Administración (art. 28 Ley 1260):** vía judicial para librar orden de pronto despacho ante vencimiento de plazos o demora irrazonable en dictámenes o resoluciones de mero trámite o de fondo. [CONFIRMADO]

**Sin reforma análoga a la Ley 27.742 nacional:** en las fuentes locales no consta duplicación de plazos análoga al Decreto 695/2024 federal; aplican los plazos originales del Dec. 181/79. [A VERIFICAR: confirmar en BO provincial]

**Días hábiles administrativos Santa Cruz:** las actuaciones y plazos se computan en días hábiles administrativos del Poder Ejecutivo provincial (art. 1 incs. d y e ap. 2 Ley 1260), que pueden diferir del calendario judicial. Verificar asuetos vigentes. [CONFIRMADO]

```
[ALERTA PLAZO FATAL: reconsideración - art. 84 Dec. 181/79 - 10 días hábiles administrativos desde notificación - vencimiento: calcular]
[ALERTA PLAZO FATAL: recurso jerárquico - art. 90 Dec. 181/79 - 15 días hábiles administrativos desde notificación - vencimiento: calcular]
[ALERTA PLAZO FATAL: recurso de alzada - arts. 94 y 98 Dec. 181/79 - 15 días hábiles administrativos desde notificación (optativo) - vencimiento: calcular]
```

### 2.5 Agotamiento de la vía administrativa provincial

- **Regla general (arts. 5 y 6 Ley 2600; art. 23 Ley 1260):** requisito previo de admisibilidad de la acción contencioso administrativa: existencia de una **decisión administrativa definitiva y que cause estado** (dictada por la más alta autoridad competente una vez agotados los medios de impugnación), salvo denegatoria tácita (art. 8 Ley 2600). Solo pueden debatirse judicialmente las cuestiones debatidas o resueltas en sede administrativa (art. 10 Ley 2600). [CONFIRMADO]
- **Actos dictados por la máxima autoridad (art. 7 Ley 2600):** cuando provienen de la más alta autoridad del PE, Municipios o Entes Descentralizados habilitados para agotar la vía, esta queda expedita. Los recursos no obligatorios contra dichos actos **interrumpen** el plazo de caducidad para demandar. [CONFIRMADO]
- **Hechos administrativos (art. 9 Ley 2600):** no habilitan directamente la acción; requieren en todos los casos **reclamación administrativa previa** para obtener una decisión impugnable. (Contrastar con art. 25 inc. d Ley 1260 para vías de hecho; prevalece Ley 2600 por ser posterior y especial en el fuero [A VERIFICAR]). [CONFIRMADO]
- **Reclamo administrativo previo y excepciones (arts. 30-32 Ley 1260):** fuera de los arts. 23 y 24, no puede demandarse a la Provincia sin reclamo previo (90 días + pronto despacho + 45 días). **No es necesario** (art. 32) cuando: a) acto de oficio ejecutable antes de esos plazos; b) presentación previa contraria antes de dictarse acto de oficio; c) repetición de lo pagado en ejecución o gravamen indebido; d) **daños y perjuicios contra el Estado, desalojo o acción no ordinaria**; e) conducta estatal que torne el reclamo un ritualismo inútil; f) demanda contra ente descentralizado con facultades para estar en juicio. [CONFIRMADO]
- **Actos de alcance general (art. 12 Ley 2600; art. 24 Ley 1260):** la falta de impugnación directa no impide impugnar los actos de aplicación individual, y viceversa (sin afectar actos individuales firmes). [CONFIRMADO]
- **Fiscalía de Estado (art. 125 CP; art. 92 y 106 Dec. 181/79; art. 59 Ley 2600):** ejerce el control de legalidad y defensa del patrimonio provincial; interviene obligatoriamente con dictamen en jerárquicos contra ministros/secretarios/subsecretarios, asuntos complejos o compromiso del erario (art. 92 Dec. 181/79 texto Dec. 1539/79) y en proyectos de actos de alcance general (art. 106 Dec. 181/79). Es parte necesaria y legítima en todo proceso en que se controviertan intereses de la Provincia (art. 125 CP). [CONFIRMADO]
- **Municipios y Comisiones de Fomento:** ver Bloque 1 - tercer nivel (art. 13 Ley 2600 y art. 99 Ley 55). [CONFIRMADO]

```
[VERIFICAR AGOTAMIENTO DE VÍA: Santa Cruz - arts. 5-10 Ley 2600 y arts. 23-24/30-32 Ley 1260 - verificar si hubo decisión definitiva que cause estado, si las cuestiones fueron debatidas en sede administrativa y si aplica alguna excepción o denegatoria tácita]
```

### 2.6 Tabla unificada de plazos - sede administrativa

| Recurso / instituto | Plazo | Cómputo / observación | Norma | Nivel de certeza |
|---------------------|-------|----------------------|-------|-----------------|
| Plazo supletorio general | 10 días hábiles adm. | trámites, vistas, traslados, informes sin plazo especial | art. 1 inc. e ap. 4 Ley 1260 | CONFIRMADO |
| Proveído de mero trámite | 3 días hábiles adm. | desde recepción del escrito | art. 26 Dec. 181/79 | CONFIRMADO |
| Diligenciamiento de notificaciones | 10 días hábiles adm. | desde día siguiente al acto | art. 40 Dec. 181/79 | CONFIRMADO |
| Reconsideración | 10 días hábiles adm. | desde notificación (resuelve en 30 días; sin pronto despacho) | arts. 84 y 86-87 Dec. 181/79 | CONFIRMADO |
| Apelación interna (trámite / optativa) | 5 días hábiles adm. | desde notificación (resuelve en 15 / 30 días) | art. 87 incs. a y b Dec. 181/79 | CONFIRMADO |
| Jerárquico | 15 días hábiles adm. | desde notificación (resuelve en 60 días; sin pronto despacho) | arts. 90-91 Dec. 181/79 | CONFIRMADO |
| Alzada (optativo) | 15 días hábiles adm. | desde notificación (resuelve en 60 días; aplica arts. 90-92) | arts. 94-98 Dec. 181/79 | CONFIRMADO |
| Aclaratoria | 5 días hábiles adm. | desde notificación (resuelve en 10 días) | art. 102 Dec. 181/79 | CONFIRMADO |
| Revisión de acto firme | 10 / 30 días hábiles adm. | 10 días inc. a / 30 días incs. b-d | art. 22 Ley 1260 | CONFIRMADO |
| Queja por defectos de trámite | Sin plazo de interposición | resuelve en 5 días; irrecurrible | art. 71 Dec. 181/79 | CONFIRMADO |
| Silencio - peticiones generales | 60 + 30 días hábiles adm. | requiere pronto despacho tras los 60 días | art. 10 Ley 1260 | CONFIRMADO |
| Reclamo administrativo previo | 90 + 45 días hábiles adm. | requiere pronto despacho tras los 90 días | art. 31 Ley 1260 | CONFIRMADO |
| Caducidad del procedimiento | 60 + 30 días hábiles adm. | paralización imputable + notificación + 30 días | art. 1 inc. e ap. 9 Ley 1260 | CONFIRMADO |
| Impugnación interadministrativa (Prov.-Mun.) | 30 días para resolver | vencido, habilita demanda ante TSJ | art. 13 Ley 2600 | CONFIRMADO |
| Impugnación tasa de justicia (Ley 3271) | 10 días hábiles (rec. / jerárq.) | resuelve en 60 días (reconsid.) / 180 días (jerárq. TSJ) | arts. 47-52 y 63 Ley 3271 | CONFIRMADO |

---

## Bloque 3 - Control judicial contencioso administrativo

### 3.1 Código de procedimiento contencioso administrativo

- **Norma principal:** Ley 2600 (Código de Procedimiento en lo Contencioso Administrativo, sanc. 25/10/2001, prom. Dec. 2232 del 20/11/2001). Deroga la Ley 22 y sus modificatorias (art. 110). [CONFIRMADO]
- **Modificatoria crítica identificada en el texto local:** **Ley N° 3947/25 derogó íntegramente los artículos 25 a 39** (Título VI - Medidas Cautelares y Suspensión de la Ejecución del Acto Administrativo). [CONFIRMADO] Contenido de la Ley 3947/25: `[PENDIENTE]`.
- **Subsidiariedad:** aplican en lo pertinente las normas del juicio ordinario del Código Procesal Civil y Comercial provincial (Ley 1418, reformada por Ley 3453) en materia de plazos/notificaciones (art. 22), trámite (art. 45), prueba (art. 71), modos anormales de terminación (art. 82) y sentencia (art. 86). [CONFIRMADO]
- **Texto vigente:** verificar en el Boletín Oficial provincial eventuales reformas posteriores a la Ley 3947/25. [A VERIFICAR]

### 3.2 Plazo de caducidad para accionar judicialmente

**Dato crítico del perfil - no equiparar con el plazo federal (art. 25 LNPA).**

- **Plazo general (arts. 23 y 47 Ley 2600):** **90 días** (verificar cómputo en días hábiles judiciales por remisión del art. 22 Ley 2600 al CPCC [A VERIFICAR: confirmar criterio de cómputo del TSJ]). [CONFIRMADO]
- **Inicio del cómputo según pretensión:**
  - Acto expreso de alcance particular o general (art. 40 incs. a, b y c; arts. 23 y 47): desde el día siguiente a la notificación o publicación de la decisión que causa estado (o desde el conocimiento pleno exteriorizado en el expediente). [CONFIRMADO]
  - Denegatoria tácita (arts. 8, 23 y 47 párrafo 2° Ley 2600; art. 26 Ley 1260): puede iniciarse **en cualquier momento** una vez configurada la denegatoria tácita (90 días en estado de resolver según art. 8 Ley 2600), sin perjuicio de la prescripción. *(Nota: el art. 23 primer párrafo también alude al día siguiente del vencimiento del art. 8; por seguridad procesal, controlar el criterio más estricto del TSJ [A VERIFICAR]).* [CONFIRMADO]
  - Acción de lesividad (arts. 23 párrafo 2° y 103 Ley 2600): **90 días** desde la fecha de emisión / día siguiente de dictada la resolución que declara lesivo el acto. *(Nota de técnica legislativa: el art. 23 párrafo 2° remite erróneamente al "Inciso d)" cuando en el art. 40 la lesividad es el **inc. e)**).* [CONFIRMADO]
  - Impugnación de resoluciones de Colegios o Consejos Profesionales (art. 108 inc. a Ley 2600): **15 días** desde el día siguiente a la notificación del acto cuestionado (proceso abreviado especial). [CONFIRMADO]
  - Recurso judicial directo previsto en norma expresa (art. 25 in fine Ley 1260): **30 días** desde notificación de la resolución definitiva que agote la instancia administrativa. [CONFIRMADO]
  - Estado, autárquicos, descentralizados o municipalidades como actores (art. 24 Ley 2600; art. 27 Ley 1260): **sin plazo de caducidad**, salvo la regla de 90 días para la lesividad (art. 103). [CONFIRMADO]
- **Naturaleza e interrupción:** caducidad - declarable como inadmisibilidad manifiesta o previa excepción/vista al Agente Fiscal (arts. 53, 60, 61 inc. b y 62 inc. a Ley 2600). Los recursos administrativos no obligatorios contra actos que agotan la vía **interrumpen** el plazo (art. 7 párrafo 2° Ley 2600). [CONFIRMADO]
- **Requisito previo especial en materia tributaria (art. 14 Ley 2600):** *solve et repete* - pago previo de obligaciones tributarias vencidas (excluyendo multas, recargos, intereses u otros accesorios) o caución real suficiente; si vencen durante el juicio, acreditar pago en **10 días** bajo pena de desistimiento (de oficio o a pedido de parte). No aplica entre entes estatales/municipales. [CONFIRMADO]

```
[ALERTA PLAZO FATAL: arts. 23 y 47 Ley 2600 Santa Cruz - 90 días (hábiles judiciales según art. 22 CPCC - verificar) - desde día siguiente a notificación/publicación del acto que causa estado - vencimiento: calcular]
[ALERTA PLAZO FATAL: art. 108 inc. a Ley 2600 Santa Cruz (Colegios/Consejos Profesionales) - 15 días - desde día siguiente a notificación del acto - vencimiento: calcular]
```

**Diferencia crítica con el régimen federal:** el plazo federal (art. 25 LNPA post-Ley 27.742) es de 180 días hábiles judiciales; el provincial de Santa Cruz es de **90 días** (15 días para Colegios/Consejos Profesionales; 30 días cuando una ley expresa prevé recurso judicial). No asumir equivalencia. [CONFIRMADO]

### 3.3 Órganos jurisdiccionales y trámite ante el TSJ

- **Instancia única ordinaria - Tribunal Superior de Justicia (TSJ):** integrado por **9 vocales** (art. 24 Ley 1600, texto según Ley 3949/25), con asiento en Río Gallegos (art. 5 Ley 1600). Resuelve **en pleno** y en única instancia las causas contencioso administrativas (art. 1 Ley 2600; art. 132 inc. 2 CP; art. 24 Ley 1600). [CONFIRMADO]
- **Conflictos de competencia (art. 4 Ley 2600):** entre un tribunal ordinario y el TSJ en lo contencioso administrativo los resuelve el propio TSJ previo dictamen del Agente Fiscal; decisión ejecutoria. [CONFIRMADO]
- **Ministerio Público ante el TSJ:** Procurador General del TSJ, **Agente Fiscal ante el TSJ** (vistas obligatorias en arts. 4, 53, 58, 60, 64, 67 Ley 2600) y Defensor Público Oficial ante el TSJ (art. 2 inc. a Ley 1600 texto según Ley 4009/26). [CONFIRMADO]
- **Materia incluida (arts. 1-2 Ley 2600):** actos reglados o discrecionales impugnados por ilegitimidad (vicios de competencia, objeto, voluntad, procedimiento, forma, desviación/abuso/exceso de poder, arbitrariedad o violación de principios generales), actos separables de contratos administrativos, reclamos de retribuciones/jubilaciones/pensiones estatales (no laborales privados), controversias usuarios-prestadores/concesionarios regidas predominantemente por derecho administrativo, empresas/sociedades estatales o mayoritarias (no cuestiones de empleados), sanciones de personal no revisables por otro órgano, ejecución judicial de actos firmes, personas públicas no estatales/privadas con prerrogativas públicas, función administrativa del PL/PJ, y tributos provinciales salvo competencia específica. [CONFIRMADO]
- **Materia excluida (art. 3 Ley 2600):** ejecutivos, apremio, desalojo, interdictos, posesorios; derecho privado o del trabajo; convenios laborales; **reparación de daños generados por agentes, cosas o hechos de la Administración (inc. d)**; asuntos atribuidos a otros fueros; relaciones entre privados/no estatales; **actos institucionales (inc. g)**. [CONFIRMADO]
- **Plazos procesales clave de la Ley 2600 (arts. 50-108):**
  - Subsanación de defectos de demanda: hasta **10 días** (art. 50). Remisión de expediente administrativo: **10 días** (art. 52; reconstrucción por extravío: hasta **60 días**, art. 56).
  - Ampliación/transformación tras recibir expediente: **10 días** (art. 57).
  - Traslado de demanda: **30 días** (art. 58; plazo común si hay codemandados). Excepciones previas: dentro de los primeros **20 días** (art. 62; contestación **20 días**, prueba hasta **10 días**, resolución **20 días**, art. 64).
  - Vista al Agente Fiscal sobre admisibilidad: **5 días** (arts. 53 y 60); resolución del TSJ sobre admisibilidad: **10 días** (art. 60).
  - Hechos nuevos: hasta **10 días** desde notificación de apertura a prueba (art. 70). Prueba: hasta **40 días** (art. 71). Informes administrativos: **10 días** (art. 73). Inadmisible la absolución de posiciones contra el Estado/entes/municipios (art. 75). Alegatos: **10 días** común (arts. 79-80). Puro derecho: **5 días** (art. 78). Sentencia: **40 días** (art. 85).
  - Efectos de sentencia (art. 88): *inter partes*, salvo anulación de acto de alcance general (**erga omnes**, publicación en BO en 10 días por 3 días). **Costas (art. 90):** en el orden causado; solo condena por mala fe o temeridad.
  - Ejecución de sentencia (arts. 93-101 Ley 2600; art. 132 inc. 2 CP; **Ley 3109**): plazo fijado por el TSJ no inferior a **10 días** (art. 93); ejecución directa por el TSJ si no se cumple en **60 días** de notificada (art. 132 inc. 2 CP); responsabilidad personal y solidaria de funcionarios (art. 95); inembargabilidad de bienes/recursos afectados a servicios esenciales (art. 97); pedido de sustitución o inejecución por grave interés/orden público dentro de los **10 días** de resueltos los recursos locales (art. 99; traslado 5 días, prueba 10 días, resolución 10 días, art. 101). **Condenas dinerarias (Ley 3109, sanc. 18/12/2009, prom. Dec. 3019/09 del 21/12/2009; adhesión a arts. 19–20 Ley Nac. 24.624):** fondos presupuestarios provinciales y municipales inembargables (art. 2); el acreedor debe presentar **por duplicado en Fiscalía de Estado** testimonio del fallo firme y liquidación aprobada (art. 4; remisión en **10 días** al servicio administrativo y, si falta crédito, en **10 días** al Ministerio de Economía; fecha de corte para previsión del ejercicio siguiente: **31 de agosto**, estricto orden de antigüedad, art. 3); sin cumplir dicho trámite procede la excepción de **"Estado de Ejecución"** (art. 6). Invitación a Municipios (art. 8). Instructivo operativo: Circular N° 003/F.E./2019. [CONFIRMADO]
  - Proceso especial Colegios/Consejos Profesionales (arts. 107-109): demanda **15 días**; antecedentes **10 días**; traslado **10 días**; prueba hasta **15 días**; sentencia **30 días**.
- **Recursos contra resoluciones del TSJ (arts. 91-92 Ley 2600):** reposición (providencias simples), aclaratoria/ampliación (**5 días**, **no interrumpe** el plazo del REF), revisión (**10 días** desde descubrimiento de documentos decisivos o conocimiento de fallo de falsedad) y **recurso extraordinario federal** (art. 92, conforme CPCC provincial). [CONFIRMADO]
- **Jurisdicción constitucional (art. 132 inc. 3 CP; art. 15 Ley 2600):** competencia originaria y de apelación del TSJ sobre constitucionalidad de leyes, decretos, resoluciones, reglamentos y ordenanzas; subsidiariamente admisibles cuestiones constitucionales respecto de actos de alcance general en sede contencioso administrativa. [CONFIRMADO]
- **Recursos extraordinarios ante el TSJ (`Ley 1687`, 1984):** plazo fatal de **10 días** desde la notificación de la sentencia definitiva de Cámara; causales taxativas (quebrantamiento de forma no consentido y violación o errónea aplicación de ley o doctrina legal del TSJ); depósito previo salvo exención legal (Estado/BLSG). [CONFIRMADO] *(cotejar texto literal y montos vigentes por acordada del TSJ `[A VERIFICAR]`)*

### 3.4 Pretensiones admisibles

Enumeradas expresamente en el **art. 40 Ley 2600** (sistema reglado; acumulables conforme arts. 41-42; ampliables conforme arts. 43-44): [CONFIRMADO]
- **inc. a):** anulación total o parcial de disposición administrativa (general o particular) u Ordenanza Municipal (el TSJ no sustituye el contenido discrecional ni la redacción).
- **inc. b):** restablecimiento o reconocimiento de situación jurídica individualizada, derecho vulnerado o interés jurídicamente tutelado y medidas para su plena reposición.
- **inc. c):** declaración de certeza sobre relación o situación jurídica regida por el derecho administrativo.
- **inc. d):** interpretación de norma o acto cuando exista interés concreto y riesgo de perjuicio irreparable.
- **inc. e):** acción de lesividad (arts. 102-106) para anular actos irrevocables en sede administrativa previa declaración fundada de lesividad.

### 3.5 Medidas cautelares contra el Estado provincial

- **ALERTA CRÍTICA - derogación del Título VI de la Ley 2600:** los **arts. 25 a 39** de la Ley 2600 (cautelares y suspensión de la ejecución del acto administrativo) fueron **derogados por la Ley N° 3947 (agosto 2025)** (consta en el texto local de la Ley 2600). [CONFIRMADO]
- **Nuevo régimen especial — Ley Provincial N° 3.947 (sanc. 14/08/2025, prom. Decreto 0721 del 18/08/2025, BO 6017):** regula específicamente las pretensiones cautelares en causas donde es parte o interviene el **Estado Provincial, Municipal o sus entes autárquicos o descentralizados** (impacto directo en contencioso administrativo y amparos contra el Estado):
  - **Ámbito (art. 1°):** pretensiones cautelares postuladas contra toda actuación u omisión estatal/municipal/autárquica o solicitadas por éstos. [CONFIRMADO]
  - **Juez incompetente (art. 2°):** debe abstenerse de decretar cautelares; la providencia dictada por juez incompetente **solo tendrá eficacia** cuando: (a) se trate de **sectores socialmente vulnerables** acreditados, o (b) esté comprometida la **vida digna, la salud o un derecho de naturaleza alimentaria o ambiental** con ostensible peligro en la demora. [CONFIRMADO]
  - **Informe previo obligatorio (art. 4°):** antes de resolver la cautelar, el juez debe requerir informe a la autoridad pública demandada sobre el interés público comprometido en el plazo general de **cinco (5) días**; en **juicios sumarísimos y acciones de amparo** el plazo se reduce a **tres (3) días**. [CONFIRMADO]
  - **Excepciones al informe previo (art. 4°):** tutela de sectores socialmente vulnerables, vida digna, salud o derechos alimentarios/ambientales con peligro en la demora (se pueden dictar sin informe previo; cumplido el informe posterior, el tribunal revisa y resuelve mantenimiento o revocación en **5 días**). [CONFIRMADO]
  - **Medida interina:** solo procede ante circunstancias graves y objetivamente impostergables, con eficacia temporal limitada. [CONFIRMADO]
  - **Vigencia temporal (art. 5°):** límite razonable fijado bajo pena de nulidad que **no podrá superar los seis (6) meses**, salvo supuestos expresos de excepción (alimentarios, salud extrema, sectores vulnerables). [CONFIRMADO]
  - **Cotejo literal restante:** confirmar numeración exacta de los artículos no relevados descargando el texto íntegro del BO 6017. `[A VERIFICAR]`
- **Límite constitucional expreso (art. 36 CP):** *"Sus bienes y rentas [de la Provincia y los Municipios] no podrán ser objeto de medidas cautelares preventivas."* [CONFIRMADO]
- **No aplicar Ley 26.854 nacional:** la Ley 26.854 rige solo para causas contra el Estado nacional. `[CONFIRMADO]`

```
[VERIFICAR RÉGIMEN CAUTELAR: Santa Cruz - arts. 25-39 Ley 2600 DEROGADOS por Ley 3947/25 - verificar el texto vigente de la Ley 3947/25 y armonizar con art. 36 CP (prohibición de cautelares preventivas sobre bienes y rentas) antes de peticionar]
```

### 3.6 Amparo provincial (CP art. 15; Ley 1117 mod. Leyes 1118 y 1186)

- **Base constitucional:** art. 15 CP (amparo judicial para todo derecho constitucional nacional o provincial; si falta reglamentación, trámites breves) y art. 18 CP (mandamiento de ejecución ante incumplimiento de deber expresamente determinado impuesto por ley u ordenanza). [CONFIRMADO]
- **Norma legal:** Ley 1117 (sanc./prom. 09/06/1977, BO 08/07/1977), ampliada por Ley 1118 (BO 08/07/1977) y modificada por Ley 1186 (BO 25/01/1978). Deroga la Ley 11 (art. 17). [CONFIRMADO] Verificar si existen reformas posteriores o ley especial de amparo ambiental/colectivo/hábeas data. `[A VERIFICAR]`
- **Legitimación y competencia (art. 1):** toda persona física o jurídica, ante **cualquier juez de primera instancia**, por sí o por apoderado, con patrocinio letrado o sin él. [CONFIRMADO]
- **Procedencia (art. 2):** contra todo acto, acción u omisión de órganos o agentes de la Administración Pública Provincial o Municipal (excluye libertad física). [CONFIRMADO]
- **Causales de improcedencia (art. 3, texto Ley 1186):** a) resoluciones del Poder Judicial; b) actos de autoridades nacionales en poderes delegados; c) afectación de regularidad/continuidad/eficacia de servicio público o actividad esencial; d) existencia de recursos/remedios judiciales o administrativos (salvo daño grave e irreparable o inminencia cierta); e) mayor amplitud de debate/prueba o **declaración de inconstitucionalidad de leyes, decretos u ordenanzas** *(contrastar con el estándar del art. 43 CN y art. 15 CP [A VERIFICAR])*. [CONFIRMADO]
- **Plazo de interposición (art. 4 Ley 1117):** **10 días** de producido o conocido por el recurrente el acto, acción u omisión. *(El art. 4 no especifica si son hábiles o corridos, mientras que los arts. 6, 8, 9, 10 y 14 texto Ley 1186 dicen explícitamente "días hábiles": confirmar criterio jurisprudencial local [A VERIFICAR]).* [CONFIRMADO]
- **Trámite y plazos (arts. 5-15, texto Leyes 1118 y 1186):**
  - Orden de no innovar facultativa si no se ejecutó (art. 5 texto Ley 1186).
  - Admisibilidad formal: **2 días hábiles** (vista fiscal facultativa por **24 horas** que no suspende; art. 6 texto Ley 1186).
  - Informe de la autoridad (omisión = nulidad del proceso, art. 7): **2 días hábiles** (art. 8); falta injustificada pasible de sanciones civiles y penales (párrafo agregado por Ley 1118).
  - Audiencia de prueba: **3 días hábiles** (art. 9 texto Ley 1186). Sin cuestiones prejudiciales ni recusación sin causa.
  - Sentencia: **3 días hábiles** (art. 10 texto Ley 1186). Mandamiento de ejecución o prohibición con plazo y apercibimiento (art. 11). Habilitación de día/hora/lugar, fuerza pública y allanamiento (art. 12).
  - Apelación: solo autos de arts. 6 y 10 denegatorios para el actor, y arts. 5 y 10 para la autoridad (art. 13). Plazo: **2 días hábiles** (interpuesto y fundado), **concedido en ambos efectos** (art. 14 texto Ley 1186 - reformó el efecto devolutivo original); elevación en **24 horas**; resolución del superior en **3 días hábiles** sin sustanciación.
  - Plazos improrrogables y perentorios (art. 15 texto Ley 1186). Impide otras acciones legales mientras tramita.
- **Tasa y costas (art. 16 Ley 1117):** tramita en papel simple (con reposición si es formalmente improcedente); costas al actor si es formalmente improcedente, orden causado si formalmente procedente se desestima, a cargo de la autoridad si se concede. [CONFIRMADO]

```
[ALERTA PLAZO FATAL - AMPARO: art. 4 Ley 1117 Santa Cruz - 10 días desde producido o conocido el acto/omisión (verificar cómputo hábiles vs. corridos) - vencimiento: calcular]
[ALERTA PLAZO FATAL - APELACIÓN AMPARO: art. 14 Ley 1117 (texto Ley 1186) - 2 días hábiles, interpuesto y fundado, ambos efectos - vencimiento: calcular]
```

---

## Bloque 4 - Normativa de referencia provincial

### 4.1 Responsabilidad del Estado provincial

- **Ley propia de responsabilidad del Estado (`Ley Provincial N° 3.396`):** Santa Cruz **adhirió a los principios de la Ley Nacional N° 26.944** (responsabilidad extracontractual directa y objetiva del Estado), con especificaciones locales propias (p. ej., respecto de servicios públicos concesionados). [CONFIRMADO] *(Cotejar texto íntegro de las reservas/especificaciones locales en BO antes de litigar: `[A VERIFICAR]`.)*
- **Responsabilidad constitucional de funcionarios (art. 17 CP):** toda persona lesionada por leyes, decretos u órdenes contrarios a la CP tiene acción civil indemnizatoria contra el empleado, funcionario o mandatario que los hubiera dictado, autorizado o ejecutado. [CONFIRMADO]
- **Responsabilidad solidaria por incumplimiento de sentencias (art. 95 Ley 2600):** funcionarios y agentes que incumplan la orden directa de ejecución de sentencia son personal y solidariamente responsables con la entidad estatal por los daños y perjuicios (acción por vía ordinaria). [CONFIRMADO]
- **Competencia judicial para reclamos de daños:** **excluidos de la Ley 2600** (art. 3 inc. d) -> tramitan ante jueces ordinarios (art. 36 CP). El reclamo administrativo previo del art. 30 Ley 1260 **no es necesario** para daños y perjuicios contra el Estado (art. 32 inc. d Ley 1260). [CONFIRMADO]
- **Demandas contra el Estado y cumplimiento de sentencias (art. 36 CP):** la Provincia y los Municipios pueden ser demandados sin autorización legislativa ni privilegio alguno; prohibidas cautelares preventivas sobre bienes y rentas; el modo de efectivización de sentencias se regla por ley. [CONFIRMADO]

```
[VERIFICAR RÉGIMEN DE RESPONSABILIDAD: Santa Cruz - sin ley local en el repositorio; verificar si existe ley provincial o adhesión a Ley 26.944 - daños tramitan ante justicia ordinaria (art. 3 inc. d Ley 2600) sin reclamo previo (art. 32 inc. d Ley 1260)]
```

### 4.2 Empleo público provincial

- **Garantía constitucional de estabilidad (arts. 32-33 CP):** idoneidad como única condición (prohibida afiliación política); ningún empleado provincial o municipal con **más de 6 meses de servicio** puede ser separado sin las causales y recaudos constitucionales (salvo regímenes especiales); ante baja irregular, acción judicial de reposición o indemnización. [CONFIRMADO]
- **Tribunal Disciplinario constitucional (art. 124 CP; Ley N° 1615, sanc. 12/04/1984):** ningún empleado público puede ser declarado cesante ni exonerado sino por resolución del Tribunal Disciplinario (5 miembros: 3 PE c/ acuerdo de Cámara, 1 entidad gremial más representativa c/ acuerdo, 1 primera minoría; arts. 1–2 Ley 1615 — *nota: el art. 1 remite al antiguo art. 123 CP de 1957, hoy art. 124 CP*). [CONFIRMADO] Procedimiento sumarial reglamentado por **Decreto N° 253/76** (23/04/1976; regl. de la Ley 1034, sust. del art. 45 Ley 591 — inicio de oficio o por denuncia escrita ratificada, por Resolución Ministerial). [CONFIRMADO]
- **Estatuto general, escalafón, CCT y estatutos sectoriales:** remisión integral al nuevo subperfil **`argentina/santacruz/empleo-publico-santacruz-CLAUDE.md`** (Ley 591, Ley 1831, CCT Carrera Administrativa 2026, Ley 2986, Ley 1615, Dec. 253/76, Ley 1863/86, Ley 1795, Ley 1200, Ley 1662 y estatutos sectoriales). *(Controlar CCT vigentes y escalas salariales `[A VERIFICAR]`.)*
- **Previsional provincial (CPS - Ley 1782):** la Caja de Previsión Social provincial no fue transferida a la Nación; ver `argentina/santacruz/previsional-santacruz-CLAUDE.md`. [CONFIRMADO]
- **Revisión judicial en Ley 2600:** los reclamos por retribuciones, jubilaciones o pensiones de agentes estatales no laborales privados (art. 2 inc. c) y las sanciones de personal no revisables por otro órgano jurisdiccional (art. 2 inc. f) tramitan ante el TSJ. [CONFIRMADO]

```
[VERIFICAR ESTATUTO APLICABLE: Santa Cruz - consultar subperfil empleo-publico-santacruz-CLAUDE.md - identificar el régimen estatutario o CCT aplicable al agente antes de analizar sumario, plazos o cesantía]
```

### 4.3 Contratación pública provincial

- **Mandato constitucional de publicidad (art. 41 CP):** toda adquisición, enajenación de bienes del Fisco o Municipios, contratos susceptibles de licitación y actos sobre percepción e inversión de la renta deben publicarse periódicamente bajo pena de nulidad y defraudación. Contratos con empresas particulares para utilidad pública sujetos a aprobación de la Cámara (art. 119 inc. 17 CP). [CONFIRMADO]
- **Remisión al subperfil especializado:** para compras, subastas, módulos, comisiones de preadjudicación, obra pública y administración financiera consultar **`argentina/santacruz/contrataciones-santacruz-CLAUDE.md`**. Marco legal clave:
  - **Administración Financiera (`Ley N° 3755/21` mod. `Ley N° 3810/22` — LAF):** vigente desde el **01/01/2023** (art. 156); **deroga la Ley 760** y normas complementarias para los entes del art. 8 (art. 157; ultraactividad municipal por 3 años hasta el **01/01/2026**, arts. 158–159). Equivale a la "Ley de Contabilidad" del art. 119 inc. 7 CP (art. 166). Arts. 148–149: responsabilidad administrativa patrimonial (prescripción **3 años**). Art. 152: rendición de cuentas anual antes del **30 de junio** (improrrogable; evaluación máx. 1 año). Deroga también arts. 124–194 originarios de Ley 3755 (art. 160), Ley 3280 FUCO (art. 161) y arts. 27 y 54 Ley 500 (art. 165). [CONFIRMADO]
  - **Reglamento de Contrataciones:** **Decreto N° 1.678/22** (Anexo IA) y normas complementarias/módulos (ver subperfil `[A VERIFICAR]` actualizaciones). [CONFIRMADO]
  - **Obras públicas (`Ley N° 2.743`, mod. `Ley N° 3.571` del 29/12/2017, BO 01/02/2018):** la Ley 3571 modificó los arts. 11 (responsable técnico en obra por administración) y 42 (representante técnico del contratista), exigiendo matrícula habilitante en el Colegio/Consejo Profesional de Agrimensura, Ingeniería y Arquitectura o de Técnicos de Santa Cruz. [CONFIRMADO]
  - **Municipios:** ver art. 47 inc. 2-e, art. 64 y regla transitoria art. 95 Ley 55 vs. arts. 158–159 Ley 3755/3810. [CONFIRMADO]
- **Actos separables (art. 2 inc. b Ley 2600):** los actos separables de los contratos en la actividad administrativa son competencia contencioso administrativa del TSJ. [CONFIRMADO]

```
[VERIFICAR VIGENCIA: régimen provincial de contrataciones - Ley 760 DEROGADA por Ley 3755/3810 (LAF) desde 01/01/2023 (municipios hasta 01/01/2026) - consultar contrataciones-santacruz-CLAUDE.md para montos vigentes y plazos de impugnación]
```

### 4.4 Organismo de control externo

- **Tribunal de Cuentas de la Provincia (art. 123 CP):** examina las cuentas de percepción e inversión de las rentas públicas **provinciales y municipales**. Miembros designados por el PE con acuerdo de la Cámara, salvo uno propuesto por la primera minoría. Debe comunicar inmediatamente a la Cámara los actos del PE contrarios a su expresa oposición. **Marco legal:** histórica **Ley N° 500 (1965)** (mod. Ley 3866), **reordenada y actualizada integralmente por la Ley Provincial N° 3.938** (constitución, funciones, auditoría y juicios de responsabilidad). [CONFIRMADO] *(Verificar plazos exactos de impugnación judicial contra sus fallos en el texto consolidado de Ley 3938 `[A VERIFICAR]`.)*
- **Fiscalía de Estado (art. 125 CP; `Ley Orgánica N° 3.438`):** sanc. 28/05/2015, **veto parcial por Dec. N° 1262/15** (22/06/2015) aceptado por **Res. HCD N° 170/2015** (12/11/2015) y **textos definitivos fijados por Dec. N° 2412/15** (26/11/2015; arts. 11, 12, 15, 16, 17, 18, 19 y 23). [CONFIRMADO]
  - **Funciones y legitimación (art. 2):** defiende el patrimonio fiscal y bienes públicos/privados; **parte necesaria y legítima** en juicios contencioso administrativos y donde se controviertan intereses del Estado; legitimada para demandar la nulidad/inconstitucionalidad de leyes, decretos, reglamentos o resoluciones contrarios a la CP. Excluidos juicios contra Banco de Santa Cruz S.A. o entes autárquicos como demandados salvo solicitud expresa o ley en contrario (art. 9). [CONFIRMADO]
  - **Vista previa obligatoria y efecto suspensivo (arts. 3–6 y 8):** vista en estado de resolución en tierras/bienes, concesiones/licitaciones/contratación directa, transacciones extrajudiciales, rescisión/modificación/interpretación de contratos, expropiaciones, beneficios previsionales, reclamos contra el Fisco y recursos contra actos dictados con vista previa (art. 3). La resolución definitiva **no surte efecto** sin previa notificación al Fiscal de Estado en su despacho oficial dentro de los **5 días hábiles** de dictada; plazo de **10 días hábiles** para deducir acción ante el TSJ (art. 4); si se dictó en oposición al dictamen del Fiscal, **no puede cumplirse** mientras no venza dicho plazo (art. 6). Remisión de antecedentes por oficinas administrativas: **5 días** (art. 5). Dictámenes y vistas del Fiscal de Estado: **10 días hábiles** (ampliable por resolución fundada, art. 8). Retiro de autos judiciales: **2 días** (art. 14). [CONFIRMADO]
  - **Organización e incompatibilidades (arts. 11–17 t.d. Dec. 2412/15):** designado por PE con acuerdo de la Cámara; inamovible durante buena conducta (juicio político), cesa con mandato de quien lo designó (redesignable; art. 11). Reemplazo por Fiscal de Estado Adjunto (art. 16); si ambos vacan o se recusan (o si el Fiscal demanda al PE), sustituye el Secretario Legal y Técnico (art. 13). Cuerpo de Abogados: mínimo **8 abogados** (el veto suprimió la cláusula de inamovilidad por buena conducta; ejercicio privado permitido salvo contra Provincia/Municipios o empresas de servicios públicos/contratistas habituales; art. 17). [CONFIRMADO]
  - **Circulares y resoluciones operativas (deberes de las asesorías jurídicas estatales):**
    - *Res. N° 050/F.E./2017* (28/12/2017): Protocolo de recepción de cédulas/oficios/demandas/cautelares/amparos/mandamus; informe a FE **el mismo día** con planilla Anexo I-A; obligación de agotar recursos legales; inembargabilidad Ley 3109 + art. 36 CP. [CONFIRMADO]
    - *Res. N° 051/F.E./2017* (28/12/2017): designación obligatoria de letrado de guardia durante feria judicial (e-mail y teléfono informados a FE). [CONFIRMADO]
    - *Circular N° 002/F.E./2018* (12/01/2018): pautas y estructura obligatoria de dictámenes jurídicos previos (cita lineamientos PTN). [CONFIRMADO]
    - *Circular N° 003/F.E./2018* (31/01/2018): pautas para elaboración de proyectos de decretos (Visto, Considerandos motivados sin mera remisión, Parte Dispositiva; art. 103–105 Dec. 181/79). [CONFIRMADO]
    - *Circular N° 011/F.E./2018* (27/11/2018): notificaciones de amparos/mandamus remitidas en copia a FE **el mismo día**. [CONFIRMADO]
    - *Circular N° 003/F.E./2019* (18/02/2019): **Instructivo operativo Ley 3109** (pago de sentencias dinerarias en 4 pasos; fecha de corte presupuestario 31 de agosto). [CONFIRMADO]
    - *Circular N° 001/F.E./2020* (22/09/2020 — Memorando de Instrucciones): notificación de inicio de **toda demanda** en **48 hs** (amparos/mandamus/sumarísimos/ejecutivos/monitorios y medidas cautelares: **mismo día**); amparos por mora los contesta el servicio jurídico del organismo; REF/queja federal los define el Fiscal de Estado; obligación de agotar instancias locales; dictamen previo obligatorio del servicio permanente; recuerda incompatibilidades de **Ley 3628** y **Ley 3325** (*Código de Ética* `[A VERIFICAR: relación con Ley 3034]`). [CONFIRMADO]
- **Control sobre municipios (art. 47 inc. 4-j y art. 67 Ley 55):** el Concejo Deliberante examina las cuentas municipales y las eleva al Tribunal de Cuentas dentro de los 30 días de vencido el ejercicio. El Contador municipal ejerce control preventivo (puede observar resoluciones ilegales; si el Ejecutivo insiste, se exime de responsabilidad y recae sobre el Intendente). [CONFIRMADO]
- **Incompatibilidad para abogados estatales (Ley 3628 / Dec. 1144/2018, art. 116 Ley 1 - ver `santacruz-CLAUDE.md` y fallo *Pérez Gallart*):** el Fiscal de Estado está exceptuado en asuntos inherentes a sus funciones; los abogados que prestan servicios para el Estado Provincial, entes autárquicos o empresas estatales tienen prohibido patrocinar o intervenir contra el Estado, municipios, comisiones de fomento, entes o empresas estatales. [CONFIRMADO]

### 4.5 Defensor del Pueblo provincial

- **Creado por `Ley Provincial N° 4.014`:** instituye la **Defensoría del Pueblo de la Provincia de Santa Cruz** en el ámbito del Poder Legislativo, con autonomía funcional, para la protección de derechos individuales y colectivos frente a actos, hechos u omisiones de la administración pública. Titular seleccionado por concurso de antecedentes y mayoría calificada de dos tercios (2/3) de la Cámara de Diputados. [CONFIRMADO] *(Verificar puesta en funcionamiento efectiva y alcance exacto de legitimación procesal en el texto completo de la ley `[A VERIFICAR]`.)*

### 4.6 Evaluación de Impacto Ambiental - procedimiento administrativo (Ley 2658)

- **Normativa:** Ley 2658 (sanc. 10/07/2003, prom. Dec. 1969 del 05/08/2003), modificada por Ley 2792/05 (Dec. 2170/2005 del 18/08/2005). Supletoriamente rige la Ley nacional 25.675 y su decreto reglamentario (art. 31). Base constitucional: art. 73 CP (deber de recomposición, estudios de impacto ambiental y prohibición de ingreso de residuos peligrosos/radiactivos/tóxicos). [CONFIRMADO]
- **Autoridad de aplicación (art. 6, texto Ley 2792/05):** Subsecretaría de Medio Ambiente; **excepción minería** (arts. 246-268 Código de Minería): Dirección Provincial de Minería. Si la actividad ya está regulada por otra normativa ambiental, evalúa una Comisión Evaluadora interinstitucional (art. 5). [CONFIRMADO]
- **Etapas del procedimiento (arts. 8-21):**
  1. **Manifestación / Manifiesto de Impacto Ambiental** (art. 9; carácter de DDJJ art. 13).
  2. **Estudio Técnico de Impacto Ambiental** suscrito por profesionales idóneos / equipo interdisciplinario aprobado por la comisión (arts. 10-12; DDJJ art. 13).
  3. **Dictamen Técnico** de la autoridad de aplicación (art. 14; plazo fijado en reglamentación `[PENDIENTE]`).
  4. **Participación ciudadana** (art. 15): publicación del Dictamen Técnico en el BO y en uno o más diarios regionales por **3 días** para recibir opiniones/pareceres.
  5. **Declaración de Impacto Ambiental (DIA)** (arts. 4, 16-18): acto administrativo que autoriza o autoriza condicionalmente la obra/actividad (*el texto del art. 18 solo enumera incs. a y b; verificar en reglamentación la denegatoria expresa `[A VERIFICAR]`*). **Renovable cada 2 años** durante toda la vida útil, con nueva evaluación técnica y participación ciudadana (arts. 4 y 17).
  6. **Certificado de Aptitud Ambiental** (arts. 8 inc. f y 21): emitido al finalizar la vida útil y aprobarse el Plan de Abandono o Cierre.
- **Tasa, inspección, seguro y sanciones:** tasa única al presentar el Manifiesto (arts. 19-20); inspección y vigilancia en todas las etapas (art. 22); seguro ambiental o fondo de restauración obligatorio para actividades riesgosas (art. 29). Infracciones (art. 23): apercibimiento, multa de $1.000 hasta 2.000 veces esa suma (`[A VERIFICAR]` actualización), suspensión, caducidad, clausura, recomposición, retención, decomiso, destrucción/desnaturalización. [CONFIRMADO]
- **Vía recursiva (art. 25):** las disposiciones son recurribles conforme a la Ley de Procedimiento Administrativo de la Provincia (Ley 1260 + Dec. 181/79). [CONFIRMADO]

### 4.7 Tabla de responsables procesales por instancia

| Instancia / supuesto | Representante del Estado / destinatario de notificación | Normativa |
|----------------------|--------------------------------------------------------|-----------|
| TSJ - instancia única (Provincia o sus poderes) | **Fiscal de Estado** (notificación por cédula; parte necesaria y legítima). Si fuera el Poder Legislativo, o su Presidente. | art. 125 CP; art. 59 Ley 2600 [CONFIRMADO] |
| TSJ - instancia única (Municipalidad o Comisión de Fomento) | Titular del Ejecutivo o Legislativo Municipal (o Presidente de la Comisión de Fomento, conjuntamente con Secretario para poderes/contratos según art. 93 Ley 55) | art. 59 Ley 2600; art. 93 Ley 55 [CONFIRMADO] |
| TSJ - instancia única (ente autárquico o descentralizado) | Presidente del órgano o cargo equivalente | art. 59 Ley 2600 [CONFIRMADO] |
| Estado como actor (acción de lesividad / inconstitucionalidad) | Fiscalía de Estado (inconstitucionalidad / defensa fiscal); Administración, entes o municipios (lesividad previa declaración fundada) | art. 125 CP; arts. 40 inc. e y 102-104 Ley 2600 [CONFIRMADO] |
| Amparo (1ra instancia / alzada) | Autoridad contra quien se dirige el acto/omisión (requerida para informe, tenida como parte interviniente) | arts. 7-8 Ley 1117 [CONFIRMADO] |
| Honorarios de letrados municipales a sueldo | Sin derecho a percibir honorarios cuando las costas se impongan a la municipalidad | art. 73 Ley 55 [CONFIRMADO] |
| Domicilio procesal oficial de Fiscalía de Estado | `[PENDIENTE: verificar domicilio procesal / electrónico constituido ante el TSJ]` | `[PENDIENTE]` |

```
[VERIFICAR REPRESENTACIÓN PROCESAL: Santa Cruz - cursar notificación por cédula al destinatario exacto del art. 59 Ley 2600; recordar intervención necesaria del Fiscal de Estado en toda causa con interés provincial (art. 125 CP)]
```

### 4.8 Honorarios y tasas judiciales en materia administrativa y amparo

- **Honorarios (Ley 3950, BO 6035 del 30/09/2025 - deroga Leyes 3330 y 3276, art. 67):**
  - **Demandas contencioso administrativas (art. 47 inc. a):** se aplican arts. 21 y 23; si es susceptible de apreciación pecuniaria, rige la escala del art. 21. [CONFIRMADO]
  - **Actuaciones ante organismos administrativos, empresas del Estado, municipalidades, entes descentralizados y autárquicos (art. 47 inc. b):** si tales procedimientos estuvieran reglados por normas especiales, regulación judicial con **reducción del 50%** del inc. a) en asuntos pecuniarios; si no son susceptibles de apreciación pecuniaria, mínimo de **7 "Jus"** (acciones contencioso administrativas) o **5 "Jus"** (actuaciones administrativas). [CONFIRMADO]
  - **Amparo, inconstitucionalidad, hábeas data y hábeas corpus (art. 51):** si no pueden regularse por la escala del art. 21, rige el art. 16 con un mínimo de **20 "Jus"**. [CONFIRMADO]
  - **Derechos de incidencia colectiva con contenido patrimonial (art. 52):** escala del art. 21 reducida en un **25%**. [CONFIRMADO]
- **Tasas por servicios judiciales (Ley 3271, Dec. 1231/2012):**
  - **Exenciones (art. 45):** Estado Provincial, Municipalidades y Comisiones de Fomento, sus dependencias y reparticiones autárquicas (**salvo** empresas/entidades que vendan bienes o presten servicios a título oneroso); Poder Legislativo Provincial; Estado Nacional con reciprocidad; personas con carta de pobreza; adopción. [CONFIRMADO]
  - **Amparo y tasa de justicia:** el art. 45 Ley 3271 **no enumera al amparo** como exención expresa; rige el art. 16 Ley 1117 (papel simple, con reposición si resulta formalmente improcedente). `[A VERIFICAR: consultar norma tarifaria vigente del TSJ]` [CONFIRMADO]

### 4.9 Ética Pública (Ley 3034 y Dec. Regl. 1119/09)

- **Normativa:** **Ley N° 3034** (sanc. 25/09/2008, BO 04/11/2008; deroga Ley 20, art. 34) y **Decreto Reglamentario N° 1119/2009** (21/05/2009, BO 02/07/2009). Invitación a Municipios (art. 32 Ley 3034). *(En la carpeta `05_etica_publica/` obra también la Ley 3062 — de protección de NNyA — que corresponde a `familia-santacruz-CLAUDE.md`.)* [CONFIRMADO]
- **Autoridad de aplicación:** originalmente la Subsecretaría de la Función Pública (art. 1 Anexo I Dec. 1119/09); actualmente opera la **Subsecretaría de Ética Pública** (Av. Pte. Néstor Kirchner 669, 7mo piso, Edif. SPSE, Río Gallegos; https://eticapublica.santacruz.gob.ar). [CONFIRMADO]
- **Declaraciones Juradas Patrimoniales Integrales (arts. 4–15 Ley 3034; arts. 3–16 Anexo I Dec. 1119/09):**
  - **Sujetos obligados (art. 5):** Gobernador/Vice, Diputados, Magistrados y MP, Ministros/Secretarios/Subsecretarios, autoridades superiores de entes/control, Consejo de la Magistratura/Jurado de Enjuiciamiento, categoría ≥ Director (PE y PL), habilitaciones/control/policía, PJ/MP ≥ Secretario, comisiones de adjudicación/compra/recepción y administradores/fiscalizadores de fondos públicos. [CONFIRMADO]
  - **Plazos:** **30 días hábiles** desde asunción y cese + actualización anual (antes del 31/12 según cronograma, art. 4 Anexo I Dec. 1119/09). Remisión en original y 2 copias a la Escribanía Mayor de Gobierno en **15 días** (art. 8 Ley 3034 / **15 días hábiles** post-vencimiento, art. 7 Anexo I Dec. 1119/09); subsanación en **5 días hábiles** (art. 11 Anexo I); guarda por **10 años** desde cese (art. 12 Anexo I). [CONFIRMADO]
  - **Incumplimiento e intimación (arts. 9–10 Ley 3034):** intimación fehaciente por **15 días**; incumplimiento = **falta grave**; al egreso, inhabilitación para volver a ejercer la función pública hasta cumplir. [CONFIRMADO]
  - **Contenido reservado y publicidad (arts. 6 y 11–14 Ley 3034; art. 16 Anexo I Dec. 1119/09):** bienes propios, cónyuge, sociedad conyugal, conviviente, sociedad de hecho e hijos menores en el país; depósitos y efectivo en **sobre cerrado y lacrado** en Escribanía Mayor de Gobierno (art. 6 inc. g). Publicación del listado en BO en **90 días** (art. 11). Usos prohibidos (art. 13) con multa de **$10.000 a $100.000** (`[A VERIFICAR]` actualización de monto 2008), recurrible ante **Juzgados de 1ª Instancia Civil** (art. 14). [CONFIRMADO]
  - **Actos operativos 2026 (DDJJ Anual 2025):** *Disposición N° 001/26* (07/07/2026: PE/entes/sociedades y PL del 12/08 al 02/09/2026; PJ del 07/09 al 25/09/2026); *Circular N° 003/2026* (28/08/2026: prórroga 15 días hábiles adm. hasta **23/09/2026**); *Nota N° 139/SEP/GOB/2026* (28/09/2026: prórroga PJ hasta **19/10/2026**); *Disposición N° 002/26* (19/10/2026: da por cumplidos los plazos). [CONFIRMADO]
- **Incompatibilidades y conflictos de intereses (arts. 16–20 Ley 3034):** rigen 1 año anterior y 1 año posterior (art. 18); los actos dictados en infracción son de **nulidad absoluta (art. 14 Ley 1260)** y las contratantes/concesionarias responden solidariamente (art. 20). [CONFIRMADO]
- **Comisión Provincial de Ética Pública (arts. 25–28 Ley 3034):** órgano autónomo de 6 miembros (2 TSJ, 2 PE, 2 Cámara Dip. por 2/3 no mismo bloque), mandato 4 años, reelegible 1 período. Información sumaria no prejudicial para sede penal (arts. 22–24). [CONFIRMADO]

### 4.10 Acceso a la Información Pública (Ley 3540 y Dec. Regl. 894/17)

- **Normativa:** **Ley N° 3540** (sanc. 29/06/2017; prom. **Decreto N° 0591/17** del 07/07/2017; fecha BO `[A VERIFICAR]`) y **Decreto Reglamentario N° 0894/17** (04/10/2017). **Autoridad de aplicación:** **Subsecretaría de Ética Pública** (SLyT; art. 3 Dec. 894/17). [CONFIRMADO]
- **Ámbito y legitimación (arts. 1–4 Ley 3540):** administración central/descentralizada, entes públicos no estatales, PL, Fiscalía de Estado, Tribunal de Cuentas, PJ (funciones adm./reglamentarias), fondos fiduciarios con bienes/fondos estatales, sociedades del Estado, municipios/comisiones de fomento (invitación reglamentaria art. 7 Dec. 894/17) y empresas privadas con permiso, licencia o concesión de servicio público o bien de dominio público. Legitimación de **toda persona** sin acreditar derecho subjetivo, interés legítimo, causa ni patrocinio letrado. Gratuita, salvo costos de reproducción (art. 6 Ley 3540 / art. 6 Anexo I Dec. 894/17). [CONFIRMADO]
- **Plazos y trámite (art. 7 Ley 3540; arts. 2, 4, 5 y 7 Anexo I Dec. 894/17):** aviso a la autoridad de aplicación en **24 hs** (art. 2 Anexo I); área responsable (rango ≥ Dirección) eleva en **7 días hábiles** (art. 7 Anexo I); respuesta al solicitante en **10 días** (Dec. 894/17 art. 9 precisa **días hábiles**), prorrogable excepcionalmente por **10 días hábiles** por acto fundado antes del vencimiento. [CONFIRMADO]
- **Excepciones taxativas (art. 10 Ley 3540; art. 10 Anexo I Dec. 894/17):** a) datos sensibles (Ley 25.326); b) secretos industriales/comerciales/financieros/científicos/técnicos del Estado; c) secretos/intereses legítimos de terceros; d) **sumarios administrativos hasta la formulación de cargos por el instructor**; e) info comercial/financiera confidencial de terceros; f) estrategia judicial/investigación/secreto profesional de asesores estatales; g) seguridad pública (Ley 3523). Divulgación parcial obligatoria mediante disociación; protección específica NNyA conforme **Ley 3062** (art. 10 Anexo I Dec. 894/17). [CONFIRMADO]
- **Denegatoria y vías impugnatorias:**
  - *Denegatoria expresa fundada* (notificada en **10 días**, art. 9 Ley 3540 / **10 días hábiles**, art. 9 Anexo I Dec. 894/17): solo procede **recurso de reconsideración** en **10 días hábiles** ante la misma autoridad, cuya resolución agota la vía administrativa (art. 9 Anexo I). [CONFIRMADO]
  - *Silencio, respuesta ambigua, parcial o inexacta:* la **ley** habilita directamente los recursos judiciales / **acción de amparo** (arts. 7 in fine y 12 Ley 3540; arts. 15 y 18 CP; Ley 1117); **alerta:** el **reglamento** (art. 12 Anexo I Dec. 894/17) exige interponer **pronto despacho previo** para dejar expedita la vía judicial *(tensión ley-reglamento `[A VERIFICAR]` criterio judicial local)*. [CONFIRMADO]
- **Responsabilidad (art. 11 Ley 3540):** obstrucción injustificada, entrega incompleta o divulgación indebida = **falta grave** + responsabilidades CCyC y CP. [CONFIRMADO]

---

## Jurisprudencia destacada (Fiscalía de Estado — TSJ / CSJN / Cámaras)

*Diez precedentes publicados en el portal oficial de Fiscalía de Estado (`normativa_ministerios/06_fiscalia_de_estado/jurisprudencia_destacada/`). En los fallos escaneados largos solo se leyeron inicio y parte resolutiva; los fundamentos intermedios no leídos se señalan `[A VERIFICAR]`.*

| # | Carátula | Tribunal / Expte. / Fecha | Materia y holding central | Certeza |
|---|----------|---------------------------|---------------------------|---------|
| 1 | *Oroplata S.A. c/ Secretaría de Estado de Trabajo y Seguridad Social s/ Medida Cautelar* | TSJ Santa Cruz (Sec. Civil), Expte. O-15.311/13 (O-2.009/15-TSJ), Tomo XVIII Sent., Reg. 616, Fol. 3541/3547 — **19/09/2017** | Hace lugar a casación (art. 2 Ley 1687 / CPCC Ley 3453) y anula cautelar que sustituía multa laboral (art. 66 Ley 2450) por seguro de caución para multas actuales y futuras: división de poderes, vaguedad/falta de límite temporal y omisión de análisis concreto de excepciones al *solve et repete*. Reenvío; costas orden causado. | CONFIRMADO (texto completo) |
| 2 | *Unión Cívica Radical de la Provincia de Santa Cruz y otros c/ Estado de la Provincia de Santa Cruz s/ Amparo* ("Ley de Lemas") | CSJN, CSJ 4851/2015/RH1 — **11/12/2018** | Desestima queja: la lectura local del art. 114 CP ("simple pluralidad de sufragios" y voto directo) tolerando doble voto simultáneo (Ley 2052 mod. Ley 3415) no es arbitraria ni infringe arts. 1, 5 y 37 CN (autonomía provincial, arts. 121–122 CN). Exhorta a extremar información al electorado. | CONFIRMADO (texto parcial verificado + resolutiva) |
| 3 | *Provincia de Santa Cruz c/ Poder Ejecutivo de la Nación s/ Amparo Ley 16.986* | Cámara Federal de Apelaciones de Comodoro Rivadavia, Expte. FCR 19933/2018 — **01/03/2021** | Confirma nulidad por inconstitucionalidad del Dec. 838/18 PEN ("Reserva Natural Silvestre Patagonia") por omisión de previa cesión legislativa provincial de dominio y jurisdicción (arts. 1, 5, 28, 41, 75 inc. 30, 121 y 124 CN; art. 3 Ley 22.351). Estado Nacional desistió de apelar; litisconsorcio pasivo necesario de donantes/fiduciaria. | CONFIRMADO (texto completo) |
| 4 | *Municipalidad de Río Gallegos c/ Provincia de Santa Cruz s/ Acción de Inconstitucionalidad - Incidente de Medida Cautelar* | TSJ Santa Cruz (CA), Expte. M-770/17-TSJ, Tomo XVII, Reg. 1039, Fol. 3239/3240 — **12/12/2017** | Rechaza cautelar para suspender Res. MEyOP 0005/2017 (coef. coparticipación 29,8%) y reintegrar $26.776.953,88 por coincidir con el objeto de fondo (indebido anticipo de jurisdicción); citación de terceros (14 municipios y 5 comisiones) diferida al principal. Costas orden causado (art. 90 Ley 2600). | CONFIRMADO (4/4 págs. visuales) |
| 5 | *Santa Cruz, Provincia de c/ Estado Nacional s/ Acción Declarativa de Inconstitucionalidad - Incidente de Medida Cautelar* | CSJN (Originario), CSJ 1816/2019/1 — **01/10/2019** | Declara competencia originaria (arts. 116–117 CN) y hace lugar a cautelar (por remisión a *Entre Ríos*, CSJ 1829/2019/1): efectos fiscales de Dec. 561/2019, 567/2019 y RG AFIP 4546/2019 y 4547/2019 a cargo de recursos propios de la Nación sin afectar coparticipación provincial (disidencia Dr. Rosenkrantz por falta de legitimación). | CONFIRMADO (inicio y resolutiva) / `[A VERIFICAR]` considerandos intermedios |
| 6 | *Pérez Gallart, Javier Ignacio c/ Poder Ejecutivo de la Provincia de Santa Cruz s/ Amparo* | Cám. Apel. Civil, Com., Lab. y Min. 1ª Circ. (Sec. 2, Río Gallegos), Expte. P-28.801/19 (17.874/19), Tomo XIV Sent., Reg. 318, Fol. 116/126 — **22/05/2019** | Confirma rechazo del amparo que cuestionaba arts. 1–4 **Ley 3628** (incompatibilidades de abogados estatales; armonización con Leyes 3034 y 3325, arts. 14 y 14 bis CN). Costas ambas instancias orden causado (art. 16 Ley 1117). | CONFIRMADO (fallo) / `[A VERIFICAR]` p. 4–19 |
| 7 | *Stoessel, Javier A. c/ Estado Provincial s/ Amparo* | Cám. Apel. Civil, Com., Lab. y Min. 1ª Circ. (Sec. 1, Río Gallegos), Expte. S-18.548/17 (17.089/17), Tomo XCI Sent., Reg. 3231, Fol. 144/159 — **15/12/2017** | Revoca sentencia de grado que anulaba designación de Vocal del Tribunal de Cuentas (Dra. Romina Gaitán) y multaba a los Dres. Tanarro y Askenazi ($4.430 c/u); rechaza amparo y remite copias a Superintendencia del TSJ para evaluar procedencia de sanción. Costas: 1ª inst. orden causado, 2ª inst. al amparista. | CONFIRMADO (fallo) / `[A VERIFICAR]` p. 4–29 |
| 8 | *Copa, César Maximiliano c/ Policía de la Provincia de Santa Cruz y otro s/ Acción de Amparo* | Cám. Apel. Civil, Com., Lab. y Min. 1ª Circ. (Río Gallegos), Expte. C-18.471/17 (17.147/18), Tomo XCII Sent., Reg. 3244, Fol. 69/76 — **05/06/2018** | Hace lugar a apelación provincial, revoca sentencia/aclaratoria de 1ª inst. y rechaza amparo y cautelar innovativa contra cesantía policial (Dec. 768/17). Costas orden causado (art. 16 Ley 1117). | CONFIRMADO (fallo) / `[A VERIFICAR]` p. 4–13 |
| 9 | *Municipalidad de El Chaltén y otros c/ Estado de la Provincia de Santa Cruz s/ Acción de Amparo* | Cám. Apel. Civil, Com., Lab. y Min. 1ª Circ. (Río Gallegos), Expte. M-2.819/19 (18.113/19), Tomo XCV Sent., Reg. 3307, Fol. 76/85 — **11/06/2019** | Hace lugar a apelación provincial, revoca sentencia de El Calafate (que declaraba inconstitucional art. 5 Dec. 0429/19 y art. 5 Ley 3249 y ordenaba banca de diputado propia para El Chaltén, arts. 85 y 87 CP) y rechaza amparos. Costas orden causado (art. 16 Ley 1117). | CONFIRMADO (fallo) / `[A VERIFICAR]` p. 4–18 |
| 10 | *Asociación Ministerio Hijos del Altísimo c/ Gobierno de la Provincia de Santa Cruz y otro s/ Amparo* | Juzg. Prov. 1ª Inst. N° 2 Civil, Com., Lab. y Min. (Río Gallegos, Sec. 2), Expte. 18632/18, Tomo XLVII, Reg. 12143, Fol. 15/23 — **14/02/2018** | Rechaza por evidente improcedencia formal (art. 43 CN y Ley 1117) amparo contra Acuerdo N° 67/2017 del CPE (rechazo de reconocimiento oficial y clausura del Instituto Cristiano de Enseñanza Patagónico — ICEP). Costas al actor (art. 16 Ley 1117). | CONFIRMADO (fallo) / `[A VERIFICAR]` p. 4–16 |

---

## Bloque 5 - Alerta normativa

*Última verificación de esta sección: 30/12/2026 (contra PDFs locales).*

### Plazos de caducidad

```
[ALERTA PLAZO FATAL: arts. 23 y 47 Ley 2600 Santa Cruz - 90 días - desde día siguiente a notificación/publicación del acto que causa estado - vencimiento: calcular]
[ALERTA PLAZO FATAL: art. 108 inc. a Ley 2600 Santa Cruz - 15 días - Colegios/Consejos Profesionales - vencimiento: calcular]
[ALERTA PLAZO FATAL: art. 4 Ley 1117 Santa Cruz - 10 días - acción de amparo (verificar hábiles vs. corridos) - vencimiento: calcular]
```

### Matriz de vigencia por norma

| Norma | Materia | Estado | Última verificación | Fuente |
|-------|---------|--------|--------------------|--------|
| Constitución Provincial (1957, ref. 1994 y 1998) | Organización, TSJ, Fiscalía de Estado, TC, municipios, ambiente | CONFIRMADO | 29/12/2026 | PDF local |
| Ley 1260 + Dec. 181/79 (mod. Dec. 1539/79) | Procedimiento administrativo provincial | CONFIRMADO | 29/12/2026 | PDF local |
| Ley 2600 (arts. 25-39 derog. por Ley 3947/25) | Código Contencioso Administrativo | CONFIRMADO | 29/12/2026 | PDF local |
| Ley 3947/25 (sanc. 14/08/2025, Dec. 0721/25, BO 6017) | Medidas cautelares contra el Estado (arts. 1°, 2°, 4° y 5°; deroga arts. 25-39 Ley 2600; inf. previo 5 d./3 d.; tope 6 meses) | CONFIRMADO (base) / A VERIFICAR (resto articulado) | 29/12/2026 | Consulta oficial; cotejar texto completo BO 6017 |
| Ley 1117 (mod. Leyes 1118 y 1186) | Acción de amparo | CONFIRMADO | 29/12/2026 | PDF local |
| Ley 55 (arts. 100-103 derog. por Ley 3346) | Orgánica de Municipalidades y Comisiones de Fomento | CONFIRMADO | 29/12/2026 | PDF local |
| Ley 2658 (mod. Ley 2792/05, Dec. 2170/05) | Evaluación de Impacto Ambiental (EIA) | CONFIRMADO | 29/12/2026 | PDF local |
| Ley 3950 (BO 30/09/2025) | Honorarios profesionales (arts. 47, 51 y 52) | CONFIRMADO | 29/12/2026 | PDF local |
| Ley 3271 (Dec. 1231/2012) | Tasas por servicios judiciales (art. 45 exenciones) | CONFIRMADO | 29/12/2026 | PDF local |
| Ley 1600 (act. 2026; Leyes 3949/25 y 4009/26) | Orgánica de la Justicia (9 vocales TSJ; MP) | CONFIRMADO | 29/12/2026 | PDF local / `santacruz-CLAUDE.md` |
| Ley 1687 (1984) | Recursos extraordinarios ante el TSJ (plazo 10 días) | CONFIRMADO | 29/12/2026 | Consulta oficial |
| Ley 3396 | Adhesión a Ley Nac. 26.944 (Responsabilidad del Estado) | CONFIRMADO | 29/12/2026 | Consulta oficial |
| Ley 591 / Ley 1831 / CCT / Ley 1615 / Dec. 253/76 | Empleo público, Tribunal Disciplinario y sumarios (ver `empleo-publico-santacruz-CLAUDE.md`) | CONFIRMADO (Ley 1615/Dec. 253 base) | 30/12/2026 | PDF local / subperfil |
| Ley 3755/21 mod. Ley 3810/22 (LAF) | Administración Financiera (vig. 01/01/2023; **deroga Ley 760**; municipios hasta 01/01/2026; ver `contrataciones-santacruz-CLAUDE.md`) | CONFIRMADO (arts. 148–166) | 30/12/2026 | PDF local |
| Dec. 1678/22 / Ley 2743 mod. Ley 3571 | Reglamento de Contrataciones y Obras Públicas (ver `contrataciones-santacruz-CLAUDE.md`) | CONFIRMADO (Ley 3571) / A VERIFICAR (resto Dec. 1678/22) | 30/12/2026 | PDF local / `INVENTARIO.md` |
| Ley 500 (1965) / Ley 3938 | Tribunal de Cuentas (reordenamiento integral Ley 3938; arts. 27 y 54 Ley 500 derog. por LAF) | CONFIRMADO | 30/12/2026 | Consulta oficial / LAF art. 165 |
| Ley 3438 (veto parcial Dec. 1262/15, t.d. Dec. 2412/15) | Orgánica Fiscalía de Estado (+ Res. 050/051-FE-17 y Circulares 2018–2020) | CONFIRMADO | 30/12/2026 | PDF local (22/22 págs.) |
| Ley 3109 (Dec. 3019/09) + Circ. 003/FE/2019 | Inembargabilidad fondos públicos y pago de sentencias (adhesión Ley 24.624) | CONFIRMADO | 30/12/2026 | PDF local |
| Ley 3034 + Dec. 1119/09 (+ actos 2026 SEP) | Ética en el ejercicio de la Función Pública y DDJJ | CONFIRMADO | 30/12/2026 | PDF local |
| Ley 3540 (Dec. 0591/17) + Dec. 0894/17 | Acceso a la Información Pública | CONFIRMADO (fecha BO `A VERIFICAR`) | 30/12/2026 | PDF local |
| Ley 4014 | Defensoría del Pueblo | CONFIRMADO | 29/12/2026 | Consulta oficial |

### Normas de vigencia variable a verificar en cada consulta

- **Montos históricos y sanciones:** multas de art. 1 inc. b) Ley 1260 ($20.000), art. 33 Dec. 181/79 ($100.000) y art. 23 inc. b) Ley 2658 ($1.000 a 2.000 veces). `[A VERIFICAR]`
- **Valor del "Jus" (Ley 3950 art. 19):** publicación mensual del TSJ. `[A VERIFICAR]`
- **Norma tarifaria de tasas de justicia (Ley 3271 art. 10):** fijada por el TSJ. `[A VERIFICAR]`
- **Asuetos administrativos provinciales y municipales:** afectan el cómputo de días hábiles administrativos. `[A VERIFICAR]`
- **Reformas posteriores al corte de cada PDF local** (en especial eventuales modificatorias de Ley 1260, Dec. 181/79, Ley 2600, Ley 1117 y Ley 2658). `[A VERIFICAR]`

```
[VERIFICAR VIGENCIA: normas de Santa Cruz - consultar Boletín Oficial provincial y portal del TSJ antes de aplicar en un caso concreto]
```

---

## Bloque 6 - Fuentes primarias

- **Boletín Oficial de Santa Cruz:** https://boletinoficial.santacruz.gob.ar [CONFIRMADO]
- **Poder Judicial / TSJ Santa Cruz (jurisprudencia, Jus, norma tarifaria):** https://www.jussantacruz.gob.ar [CONFIRMADO]
- **Honorable Cámara de Diputados de Santa Cruz (legislación):** https://www.diputadosdesantacruz.gob.ar [CONFIRMADO]
- **Tribunal de Cuentas de Santa Cruz:** https://www.tcuentas.gob.ar [CONFIRMADO]
- **Portal oficial del Gobierno de Santa Cruz:** https://www.santacruz.gob.ar [CONFIRMADO]
- **SAIJ (normativa provincial y nacional):** https://www.saij.gob.ar [CONFIRMADO]
- **Fiscalía de Estado (normativa, circulares, instructivo Ley 3109 y jurisprudencia destacada):** https://fiscaliadeestado.santacruz.gob.ar [CONFIRMADO]
- **Subsecretaría de Ética Pública (Ley 3034, DDJJ y Acceso a la Información):** https://eticapublica.santacruz.gob.ar/ley-etica-publica [CONFIRMADO]
- **Portal de Contrataciones Públicas (MEFI):** https://contrataciones.santacruz.gob.ar [CONFIRMADO]
- **Tribunal Disciplinario Provincial:** https://tribunaldisciplinario.santacruz.gob.ar [CONFIRMADO]

---

## Bloque 7 - Reglas de citación

Aplican íntegramente las reglas de `argentina/CLAUDE.md` y `administrativo-CLAUDE.md`. Específicas para Santa Cruz:

**Jurisprudencia local verificada:** citar los 10 fallos relevados en la sección *Jurisprudencia destacada* con su carátula, expediente y fecha exactos (marcando `[A VERIFICAR]` cualquier fundamento no leído en fallos escaneados). Fuera de esos 10 precedentes, no inventar carátula, tomo, folio, expediente ni año sin material aportado. El TSJ resuelve en pleno (9 vocales, Ley 3949/25). Usar:
```
[INSERTAR FALLO VERIFICADO: TSJ Santa Cruz - pleno / contencioso administrativo - doctrina requerida]
```

**Actos administrativos y expedientes:** no asumir el contenido de resoluciones, disposiciones, ordenanzas o notificaciones sin copia aportada. Usar:
```
[VACÍO PROBATORIO: texto del acto administrativo provincial/municipal no aportado - aportar copia con constancia de notificación]
```

**Plazos provinciales:** no transpolar plazos federales (LNPA/RLNPA). Usar:
```
[ALERTA PLAZO FATAL: arts. 23 y 47 Ley 2600 Santa Cruz - 90 días - desde día siguiente a notificación del acto que causa estado - vencimiento: calcular]
```

**Dictámenes de Fiscalía de Estado:** no asumir su contenido sin copia aportada. Usar:
```
[VACÍO PROBATORIO: dictamen de Fiscalía de Estado de Santa Cruz no aportado - aportar texto si fue emitido en el expediente]
```

---

## Bloque 8 - Lógica de análisis por institución

### Acto administrativo - elementos y vicios

Aplicar arts. 7-8 y 14-21 Ley 1260. Diagnóstico obligatorio:
1. ¿El acto emana de la Provincia, ente autárquico, organismo de seguridad, municipio (con o sin Carta Orgánica), Comisión de Fomento o autoridad federal?
2. ¿Es definitivo o de mero trámite? ¿Cuándo y cómo fue notificado? (Verificar art. 40 Dec. 181/79: omisión de indicar recursos/plazos no perjudica al administrado).
3. ¿Se omitió el dictamen jurídico previo obligatorio (art. 7 inc. d Ley 1260) o el de Fiscalía de Estado cuando correspondía (arts. 92 y 106 Dec. 181/79)?
4. ¿Hay vicio de nulidad absoluta (art. 14) o anulabilidad (art. 15)? ¿Corresponde revocación administrativa o acción de lesividad (art. 17 Ley 1260; arts. 40 inc. e y 102 Ley 2600)?

### Recursos administrativos y agotamiento de vía

1. Verificar si la vista fue solicitada (suspende plazos, art. 76 Dec. 181/79).
2. Reconsideración (10 días, art. 84) lleva jerárquico en subsidio; el jerárquico (15 días, art. 90) no exige reconsideración previa (art. 89).
3. Entes autárquicos: alzada (15 días) es **optativa** (arts. 94-95 Dec. 181/79).
4. En hechos administrativos: exigir reclamo previo (art. 9 Ley 2600). En conflictos Provincia-Municipios: impugnación previa de 30 días (art. 13 Ley 2600).
5. Comisiones de Fomento (penalidades): reconsideración + apelación ante PE con *solve et repete* (art. 99 Ley 55).
6. En materia tributaria judicial: verificar *solve et repete* (art. 14 Ley 2600).

### Responsabilidad, empleo público, contrataciones y EIA

- **Daños contra el Estado:** fuera de la Ley 2600 (art. 3 inc. d); justicia ordinaria sin reclamo administrativo previo (art. 32 inc. d Ley 1260). Verificar si existe ley provincial propia antes de invocar Ley 26.944 o CCCN.
- **Empleo público:** verificar garantía de estabilidad (> 6 meses, art. 32 CP) y exigencia de Tribunal Disciplinario para cesantía/exoneración (art. 124 CP; **Ley 1615** y **Dec. 253/76**), y consultar `argentina/santacruz/empleo-publico-santacruz-CLAUDE.md`.
- **Contratación pública:** verificar publicidad constitucional (art. 41 CP), derogación de Ley 760 por **Ley 3755/3810 (LAF)** desde 01/01/2023 (municipios hasta 01/01/2026), actos separables impugnables ante TSJ (art. 2 inc. b Ley 2600), y consultar `argentina/santacruz/contrataciones-santacruz-CLAUDE.md`.
- **EIA (Ley 2658):** distinguir Subsecretaría de Medio Ambiente vs. Dirección Provincial de Minería (art. 6), exigir renovación bienal de la DIA (arts. 4 y 17), publicación de 3 días (art. 15), seguro ambiental (art. 29) y vía recursiva por Ley 1260 (art. 25).

---

## Bloque 9 - Instrucciones operativas

### Alerta crítica - plazo de caducidad para accionar judicialmente

**Primer paso en toda consulta sobre acción contencioso administrativa en Santa Cruz:**
- Plazo general: **90 días** (arts. 23 y 47 Ley 2600) - distinto de los 180 días hábiles judiciales del art. 25 LNPA federal. [CONFIRMADO]
- Colegios y Consejos Profesionales: **15 días** (art. 108 inc. a Ley 2600). [CONFIRMADO]
- Recurso judicial especial: **30 días** (art. 25 in fine Ley 1260). [CONFIRMADO]
- Amparo: **10 días** (art. 4 Ley 1117; confirmar hábiles vs. corridos). [CONFIRMADO]

Antes de analizar el fondo, emitir siempre la alerta `[ALERTA PLAZO FATAL: ...]` correspondiente.

---

- Distinguir competencia: TSJ en pleno (Ley 2600) vs. justicia ordinaria (daños art. 3 inc. d Ley 2600; amparo Ley 1117) vs. fuero federal.
- En medidas cautelares contra el Estado: recordar que los **arts. 25-39 Ley 2600 fueron derogados por Ley 3947/25** (texto `[PENDIENTE]`) y que el **art. 36 CP** prohíbe cautelares preventivas sobre bienes y rentas de Provincia y Municipios.
- No aplicar Ley 26.854, Ley 26.944, Decreto 695/2024 ni Decreto 971/2024 federales a la Provincia de Santa Cruz sin norma local expresa.
- No citar Leyes 3330 ni 3276 (honorarios derogados por art. 67 Ley 3950); aplicar **Ley 3950** (arts. 47, 51 y 52).
- No aplicar las tasas judiciales como exención automática en amparo sin verificar norma tarifaria del TSJ (no consta en art. 45 Ley 3271; rige art. 16 Ley 1117).
- Todo escrito provincial cierra con "Estado del escrito" estándar más: fuero y régimen aplicado (TSJ en pleno Ley 2600 / primera instancia ordinaria / amparo Ley 1117), estado del agotamiento de la vía, **plazo de caducidad (verificado / pendiente / vencido)**, intervención del Fiscal de Estado (art. 125 CP / art. 59 Ley 2600), cumplimiento de *solve et repete* si aplica (art. 14 Ley 2600 o art. 99 Ley 55), régimen cautelar vigente (Ley 3947/25 + art. 36 CP), y tasa/honorarios (Ley 3271 / Ley 3950).

---

## Fuentes

Archivos locales verificados bajo `normativa_ministerios/` (con URL oficial según `INVENTARIO.md`):

- **Ética Pública y Acceso a la Información (`05_etica_publica/`):**
  - `Ley Nº 3034.pdf` — https://eticapublica.santacruz.gob.ar/documentos/Leyes/Ley_3034.pdf
  - `Decreto Nº 1119 - 09.pdf` — https://eticapublica.santacruz.gob.ar/documentos/Leyes/Decreto_1119-09.pdf
  - `Ley de Etica Publica (pagina oficial).md` — https://eticapublica.santacruz.gob.ar/ley-etica-publica
  - `Ley de Acceso a la Información N° 3540.pdf` — https://eticapublica.santacruz.gob.ar/documentos/Leyes/Ley_Acceso_a_la_Informacion/Ley_N3540.pdf
  - `Decreto Reglamentario N° 894 - 17.pdf` — https://eticapublica.santacruz.gob.ar/documentos/Leyes/Ley_Acceso_a_la_Informacion/Decreto_Reglamentario_N 894-17.pdf
  - `Disposición Nº001 - 26.pdf` — https://eticapublica.santacruz.gob.ar/documentos/Normativa/Disposicion_001_2026.pdf
  - `Disposición Nº002 - 26.pdf` — https://eticapublica.santacruz.gob.ar/documentos/Normativa/Disposicion_002_2026.pdf
  - `Circular Nº003 - 26.pdf` — https://eticapublica.santacruz.gob.ar/documentos/Normativa/Circular_003_2026.PDF
  - `Nota Nº139 - SEP - 2026.pdf` — https://eticapublica.santacruz.gob.ar/documentos/Normativa/Nota_139-SEP-2026_TSJ.pdf
- **Fiscalía de Estado (`06_fiscalia_de_estado/`):**
  - `LEY N° 3438.pdf` — https://fiscaliadeestado.santacruz.gob.ar/images/documentosjuridicos/Leyes/LEY_N3438.pdf
  - `LEY N° 3109.pdf` — https://fiscaliadeestado.santacruz.gob.ar/images/documentosjuridicos/Leyes/LEY_N3109.pdf
  - `INSTRUCTIVO LEY 3109.pdf` — https://fiscaliadeestado.santacruz.gob.ar/images/documentosjuridicos/Procedimientos/INSTRUCTIVO_LEY_3109.pdf
  - `Resolución 050 - F.E. - 2017.pdf` — https://fiscaliadeestado.santacruz.gob.ar/images/documentosjuridicos/Resoluciones/Resolucion_050-FE-2017.pdf
  - `Resolución 051 - F.E. - 2017.pdf` — https://fiscaliadeestado.santacruz.gob.ar/images/documentosjuridicos/Resoluciones/Resolucion_051-FE-2017.pdf
  - `CIRCULAR Nº 002 - 2018 - INSTRUCCIONES PARA LA CONFECCIÓN DE DICTAMENES.pdf` — https://fiscaliadeestado.santacruz.gob.ar/images/documentosjuridicos/Circulares/circular_2.pdf
  - `CIRCULAR Nº 003 - 2018 - INSTRUCCIONES PARA LA ELABORACIÓN DE PROYECTOS DE DECRETOS.pdf` — https://fiscaliadeestado.santacruz.gob.ar/images/documentosjuridicos/Circulares/circular_3.pdf
  - `CIRCULAR N° 011 - F.E. - 2018 - NOTIFICACIONES RELATIVAS A LOS AMPAROS Y - O MANDAMUS.pdf` — https://fiscaliadeestado.santacruz.gob.ar/images/documentosjuridicos/Circulares/Nuevo_doc_2018-11-29_11.55.09.pdf
  - `CIRCULAR Nº 001 - F.E. - 2020 - MEMORANDO DE INSTRUCCIONES.pdf` — https://fiscaliadeestado.santacruz.gob.ar/images/documentosjuridicos/Circulares/CIRCULAR_N_001-F.E.-2020.pdf
- **Jurisprudencia destacada (`06_fiscalia_de_estado/jurisprudencia_destacada/`):**
  - `FALLO_OROYPLATA-1-1.pdf` — https://fiscaliadeestado.santacruz.gob.ar/images/documentosjuridicos/jurisprudenciadestacada/FALLO_OROYPLATA-1-1.pdf
  - `LEY_DE_LEMAS_-_Union_Civica_Radical_de_la_Provincia_de_Santa_Cruz_y_otros_c_Estado_de_la_Provincia_de_Santa_Cruz_s_.pdf` — https://fiscaliadeestado.santacruz.gob.ar/images/documentosjuridicos/jurisprudenciadestacada/LEY_DE_LEMAS_-_Union_Civica_Radical_de_la_Provincia_de_Santa_Cruz_y_otros_c_Estado_de_la_Provincia_de_Santa_Cruz_s_amparo_1.pdf
  - `PROVINCIA DE SANTA CRUZ c - PODER EJECUTIVO DE LA NACION s - AMPARO LEY16.986 Expte. N° - FCR 19933 - 2018.pdf` — https://fiscaliadeestado.santacruz.gob.ar/images/documentosjuridicos/jurisprudenciadestacada/PROVINCIA_DE_SANTA_CRUZ_C._PODER_EJECUTIVO_DE_LA_NACIN_S._AMPARO_LEY_16.986.pdf
  - `C_XVII_1039_3239_3240.pdf` — https://fiscaliadeestado.santacruz.gob.ar/images/documentosjuridicos/jurisprudenciadestacada/C_XVII_1039_3239_3240.pdf
  - `SANTA_CRUZ_PROVINCIA_DE_C._ESTADO_NACIONAL_S._ACCION_DECLARATIVA_DE_INCONSTITUCIONALIDAD_-_INCIDENTE_DE_MEDIDA_CAUT.pdf` — https://fiscaliadeestado.santacruz.gob.ar/images/documentosjuridicos/jurisprudenciadestacada/SANTA_CRUZ_PROVINCIA_DE_C._ESTADO_NACIONAL_S._ACCION_DECLARATIVA_DE_INCONSTITUCIONALIDAD_-_INCIDENTE_DE_MEDIDA_CAUTELAR.pdf
  - `PEREZ_GALLART_JAVIER_IGNACIO_C._PODER_EJECUTIVO_DE_LA_PROVINCIA_DE_SANTA_CRUZ_S._AMPARO-1.pdf` — https://fiscaliadeestado.santacruz.gob.ar/images/documentosjuridicos/jurisprudenciadestacada/PEREZ_GALLART_JAVIER_IGNACIO_C._PODER_EJECUTIVO_DE_LA_PROVINCIA_DE_SANTA_CRUZ_S._AMPARO-1.pdf
  - `STOESSEL JAVIER A. C - ESTADO PROVINCIAL S - AMPARO - , Expte. Nº 18.548 - 17 (17.089 - 17).pdf` — https://fiscaliadeestado.santacruz.gob.ar/images/documentosjuridicos/jurisprudenciadestacada/Stoessel_Javier_A._c._Estado_Provincial_s._amparo-1.pdf
  - `COPA CESAR MAXIMILIANO c - POLICIA DE LA PROVINCIA DE SANTA CRUZ s - AMPARO.pdf` — https://fiscaliadeestado.santacruz.gob.ar/images/documentosjuridicos/jurisprudenciadestacada/Copa_Cesar_Maximiliano_C._Policia_de_la_Provincia_de_Santa_Cruz_s._Amparo.pdf
  - `MUNICIPALIDAD DE EL CHALTEN Y OTROS C - ESTADO DE LA PROVINCIA DE SANTA CRUZ S - ACCION DE AMPARO.pdf` — https://fiscaliadeestado.santacruz.gob.ar/images/documentosjuridicos/jurisprudenciadestacada/Municipalidad_de_El_ChalteYn_y_otros_c_Es_20190612112123.pdf
  - `ASOCIACION MINISTERIO HIJOS DEL ALTISIMO C - GOBIERNO DE LA PROVINCIA DE SANTA CRUZ Y OTRO S - AMPARO.pdf` — https://fiscaliadeestado.santacruz.gob.ar/images/documentosjuridicos/jurisprudenciadestacada/Asociacion_Ministerio_Hijos_del_Altisimo__c._Gob_de_la_Pcia_de_Santa_Cruz_y_otro_s._Amparo-1.pdf
- **Remisiones a subperfiles (`02_economia_contrataciones_mefi/` y `04_tribunal_disciplinario/`):**
  - `Ley 3755 - 21 - Ley 3810 - 22 (Ley de Administración Financiera y modificatoria).pdf` — https://contrataciones.santacruz.gob.ar/images/normativas/Leyes/T.O._Ley_3755-Ley3810-LAF_y_modificatoria.pdf
  - `LEY 2743 OBRA PÚBLICA DE LA PROVINCIA DE SANTA CRUZ.pdf` — https://contrataciones.santacruz.gob.ar/images/normativas/Leyes/LEY%20DE%20LAS%20OBRAS%20PUBLICAS%20EN%20GENERAL%201.pdf
  - `LEY 3571 MODIFICATORIA DE LA LEY DE OBRA PÚBLICA.pdf` — https://contrataciones.santacruz.gob.ar/images/normativas/Leyes/Modificacion%20de%20la%20Ley%202743%20de%20Obras%20Publicas.pdf
  - `Decreto 1.678 - 22 Anexo IA- Reglamento de Contrataciones.pdf` — https://contrataciones.santacruz.gob.ar/images/normativas/Decretos/REGLAMENTO%20DE%20CONTRATACIONES%20.pdf
  - `Ley N° 1615 - creación del Tribunal Disciplinario.pdf` — https://tribunaldisciplinario.santacruz.gob.ar/documentos/Leyes_y_CCTS/LEY_1615.pdf
  - `Decreto N° 253 de Sumarios.pdf` — https://tribunaldisciplinario.santacruz.gob.ar/documentos/Leyes_y_CCTS/DECRETO_Nro253-SUMARIOS.pdf

---

*Última actualización: 30/12/2026*
*Normativa base: Constitución Provincial (1957, ref. 1994 y 1998); Ley 1260 y Dec. 181/79 (mod. Dec. 1539/79); Ley 2600 (arts. 25-39 derog. por Ley 3947/25); Ley 1117 (mod. Leyes 1118 y 1186); Ley 55 (arts. 100-103 derog. por Ley 3346); Ley 2658 (mod. Ley 2792/05, Dec. 2170/05); Ley 3950 (BO 30/09/2025); Ley 3271 (Dec. 1231/2012); Ley 1600 (act. 2026, Leyes 3949/25 y 4009/26); Ley 3438 (veto parcial Dec. 1262/15, t.d. Dec. 2412/15); Ley 3109 (Dec. 3019/09); Ley 3034 + Dec. 1119/09; Ley 3540 (Dec. 0591/17) + Dec. 0894/17; Ley 3755/21 mod. Ley 3810/22 (LAF); Ley 1615 y Dec. 253/76.*
*Adaptado sobre la estructura de claude-for-legal-argentina (Dr. Cristian Aboitiz · [@abogadoaboitiz](https://x.com/abogadoaboitiz)).*
