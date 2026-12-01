# Aula Magna UTFSM — guía del repositorio

Investigación de la acústica del Teatro Aula Magna de la Universidad Técnica Federico Santa María. Reúne mediciones de campo con barridos de parlante y explosiones de globo, un modelo geométrico del recinto, predicciones con I‑Simpa/SPPS y ensayos de tratamientos para la platea alta.

Esta guía describe el contenido observado el **23 de noviembre de 2026**. Las miles de salidas repetidas de simulación se explican por carpeta, familia y tipo de archivo. Los documentos y archivos de entrada principales se identifican individualmente.

## Por dónde empezar

| Si buscas… | Abre… |
|---|---|
| Entender el estudio y sus conclusiones | [Informe comparativo principal](informes/INFORME-COMPARATIVO-SALA-SIN-TRATAMIENTO-Y-PROPUESTA-MIXTA.md) |
| Saber qué decisiones y avances hubo | [Avances y estado del estudio](informes/AVANCES-Y-ESTADO-DEL-ESTUDIO-ACUSTICO.md) |
| Analizar números en Excel, Python o R | [Datos comparables y su diccionario](datos/predicciones/README.md) |
| Comparar directamente mediciones y predicciones | [Tabla de comparación](datos/predicciones/07_comparacion_directa.csv) |
| Consultar las mediciones originales | [Carpeta de datos](datos/) |
| Entender cómo se construyó la predicción | [Base teórica y metodología](informes/BASE-TEORICA-Y-METODOLOGIA-PREDICCION.md) |
| Ver la geometría del teatro | [Visor 3D](modelo-3d/visor.html) |
| Leer el informe con sus imágenes en el navegador | [Lector web del estudio](informes/estudio-acondicionamiento.html) |
| Abrir la base de trabajo en I‑Simpa | [Proyecto de la base efectiva](prediccion/G_base_efectiva_espectral_Lw90.proj) |

## Mapa general

```text
aula-magna-acustica/
├── datos/                  Mediciones, planos, fotografías y CSV comparables
│   └── predicciones/       Tablas preparadas para análisis de datos
├── analisis/               Procesamiento de mediciones y diagnóstico de la sala
├── modelo-3d/              Geometría, exportaciones, visor y revisiones
├── prediccion/             Proyectos I‑Simpa, calibración y simulaciones
│   └── estudio-difusion/   Ensayos de difusión, absorción y reflectores
├── informes/               Metodología, resultados, planes y documentos de avance
├── descartados/            Documentación histórica de estrategias sustituidas
├── entregables/            Documentos y herramientas locales de exportación
├── web-comparacion/        Proyecto web local con repositorio Git propio
├── index.html              Informe web de las mediciones del Aula Magna
├── comparacion-prediccion.html
│                           Web de contraste entre medición y base predictiva
├── imus_captacion_acustica.html
│                           Informe adicional de la sala de captación IMUS
├── _config.yml             Exclusiones de publicación en GitHub Pages
└── .gitignore              Exclusiones del control de versiones
```

## 1. Mediciones y datos para análisis

### `datos/`

| Archivo o carpeta | Contenido y uso |
|---|---|
| `Aula magna.mdat` | Sesión original de medición con parlante para abrir en REW. |
| `Globo.mdat` | Sesión de las mediciones con explosiones de globo para abrir en REW. |
| `Parlante (Sine sweep)/` | 18 exportes TXT de REW, correspondientes a F1/F2 y P1–P9. Incluyen EDT, T20, T30, Topt, correlaciones, C50, C80, D50 y tiempo central por tercios de octava. |
| `Globo (Explosion)/` | 18 exportes TXT de parámetros de REW para las explosiones de globo. |
| `Sweep IR (WAV)/` | 18 respuestas al impulso del barrido con parlante, exportadas en WAV. |
| `Globo IR (WAV)/` | 18 grabaciones de las explosiones de globo usadas como respuestas impulsivas. |
| `Aula Magna 24-09-25_260915_112537.pdf` | Plano arquitectónico de referencia. |
| `Aula Magna Marcado.pdf` | Plano con marcas usado para ubicar mediciones. |
| `Butacas.jpeg` | Referencia visual de butacas y acabados. |
| `Fondo bajo balcon.jpeg` | Referencia visual del fondo, cortinas y área bajo el balcón. |
| `Frente escenario.jpeg` | Referencia visual del frente del escenario. |
| `predicciones/` | CSV derivados de mediciones y simulaciones para análisis conjunto. |

Los nombres `Parlatnte` que aparecen en algunos archivos proceden de la exportación original. F1/F2 identifican las dos posiciones de fuente y P1–P9 las posiciones de medición. **P8 y P9 corresponden a la platea alta.** Las tomas de globo F1–P3 y F2–P6 están marcadas como descartadas por duplicación de audio. La selección se documenta en `analisis/sala.py` y en el diccionario de los CSV.

### `datos/predicciones/`

| Archivo | Qué reúne |
|---|---|
| [01_reflectores.csv](datos/predicciones/01_reflectores.csv) | Ensayos con reflectores sin nuevo paño absorbente, incluidos los ciclos de posición, cobertura e inclinación a 1 kHz. |
| [02_rew.csv](datos/predicciones/02_rew.csv) | Mediciones con parlante y globo. Incluye los exportes originales por tercios, promedios de tercios y parámetros por octava calculados desde los WAV. |
| [03_difusion.csv](datos/predicciones/03_difusion.csv) | Difusión del fondo alto a 2 kHz y dispersión de superficies sobre la propuesta mixta a 4/8 kHz, con controles y pilotos identificados. |
| [04_absorcion.csv](datos/predicciones/04_absorcion.csv) | Absorción posterior aislada a 1 kHz, con α = 0,80 y el límite ideal α = 1. |
| [05_combinada.csv](datos/predicciones/05_combinada.csv) | Reflectores y absorción localizada. Contiene la propuesta principal de 63 a 8.000 Hz y variantes adicionales a 1 kHz. |
| [06_base_predictiva.csv](datos/predicciones/06_base_predictiva.csv) | Base simulada sin nuevos tratamientos, de 63 a 8.000 Hz. |
| [07_comparacion_directa.csv](datos/predicciones/07_comparacion_directa.csv) | Predicción, medición y diferencias ya emparejadas por fuente, receptor físico, frecuencia y métrica. |
| [README.md](datos/predicciones/README.md) | Diccionario de columnas, unidades, códigos de casos, métodos de medición y referencias. |

Los CSV usan coma como separador y punto decimal. Las celdas de datos contienen números o valores ausentes. El diccionario distingue las medias energéticas de las realizaciones por semilla, los pilotos y las tomas descartadas. Los receptores virtuales V01–V12 se conservan en las tablas de simulación. Los cruces con medición usan puntos físicos P1–P9.

## 2. Procesamiento de las mediciones

### `analisis/`

| Archivo | Función |
|---|---|
| [README.md](analisis/README.md) | Instrucciones del procesamiento, dependencias y criterios de validación. |
| `analizar.py` | Entrada principal para procesar las dos campañas y generar resultados. |
| `irlib.py` | Lectura de audio, filtrado por octavas, estimación de ruido, integración de Schroeder y ajustes de decaimiento. |
| `parametros.py` | Cálculo de EDT, T20/T30, C50/C80, D50, tiempo central, relación impulso/ruido y diagnósticos de reflexiones. |
| `rew.py` | Lectura de los TXT exportados por REW. |
| `sala.py` | Posiciones de fuentes y receptores, zonas, condiciones de referencia y tomas descartadas. |
| `verificar.py` | Controles sobre mediciones, duplicados y calidad de ajustes. |
| `validar.py` | Contraste del procesamiento con valores publicados en la página principal. |
| `exportar_web.py` | Preparación de los datos para el informe web. |
| `consola.py` | Ajuste de la codificación UTF‑8 de la consola para imprimir acentos correctamente. |
| `diagnosticar_platea_alta.py` | Energía por ventanas, picos, recorridos candidatos y comparación de las zonas. |
| `diagnosticar_flutter.py` | Exploración de periodicidad de las envolventes de energía. |
| `requisitos.txt` | Dependencias del procesamiento de las mediciones. |

En `salida/`, `ir_parlante.json` y `ir_globo.json` contienen el análisis de cada WAV; `rew_*.json` organiza los exportes de REW y `resumen_*.json` reúne estadísticas de campaña. `fuentes.js` sirve de salida para la web. Esta carpeta se regenera y está excluida de Git.

En `diagnostico_platea_alta/` están el [informe de diagnóstico](analisis/diagnostico_platea_alta/INFORME.md), el inventario de WAV, tablas de energía por ventanas, picos, recorridos geométricos, sensibilidad de retardos y periodicidad. Los PNG de la misma carpeta representan esos resultados.

## 3. Modelo geométrico

### `modelo-3d/`

| Archivo o grupo | Función |
|---|---|
| [LEEME.md](modelo-3d/LEEME.md) | Descripción geométrica, coordenadas, exportaciones e instrucciones originales. |
| `aula-magna.3ds`, `aula-magna-v2_2.3ds` | Exportaciones geométricas para intercambio e importación en I‑Simpa. |
| `aula-magna.obj` y `aula-magna.mtl` | Geometría OBJ y colores asociados. |
| `aula-magna.ply`, `aula-magna.dxf` | Formatos alternativos de intercambio geométrico. |
| `aula-magna-modelo-3d.zip` | Paquete de entrega del modelo. |
| `geometria.json` | Representación de la geometría usada por las herramientas del proyecto. |
| `grupos-isimpa.json` | Relación de grupos geométricos para I‑Simpa. |
| `mediciones-originales.csv` | Coordenadas de las posiciones de medición usadas como referencia. |
| `validacion.json` | Comprobaciones geométricas del generador. |
| `generar.py` | Generación y exportación del modelo. |
| `comparar_plano.py` | Comparación visual de la geometría con el plano. |
| `verificar_geometria.py`, `verificar_tetgen.py` | Comprobaciones de exportación, cierre y mallado. |
| `visor.html`, `visor.template.html` | Visor 3D y plantilla que lo genera. |
| `verificar-visor.cjs` | Comprobación del visor. |
| `vista-previa.png`, `vista-corte.png`, `vista-movil.png` | Imágenes de consulta del modelo y del visor. |
| `vendor/` | Biblioteca Three.js del visor y licencia. |

`revision/` conserva la comparación con planos, plantas, corte, escenario y filas; `COMPARACION.md` y `CAMBIOS-v2_2.md` explican las revisiones. Incluye `verificacion-exportaciones.json` y el respaldo `modelo-anterior-v2_1.zip`.

Las variantes de tratamientos tienen sus propias mallas dentro de `prediccion/estudio-difusion/`. Las propiedades acústicas por frecuencia se consultan en los proyectos y configuraciones de simulación.

## 4. Predicción y ensayos acústicos

### `prediccion/`

| Ubicación | Contenido |
|---|---|
| [G_base_efectiva_espectral_Lw90.proj](prediccion/G_base_efectiva_espectral_Lw90.proj) | Proyecto de trabajo de la base efectiva compatible con I‑Simpa. |
| `ajuste-absorcion-muros/` | Búsquedas iniciales de absorción equivalente de muros, proyecto D, comparaciones con REW y controles espectrales. |
| `prueba-nivel-90dB/` | Ensayo de potencia global de fuente a 80/90 dB y sus efectos en los resultados. Incluye proyecto E, comparaciones y fragmentos de código de referencia. |
| `convergencia-base-D/` | Ensayos de número de partículas y semillas, ajuste espectral de la base, proyectos F/G y pruebas límite del escenario. |
| `estudio-difusion/` | Investigación de intervenciones acústicas y comparación con la base. |

En `convergencia-base-D/`, `N1200000-*`, `N2400000-*` y `N4800000-*` son corridas de convergencia a 1 kHz. `curva-espectral/` contiene el primer ajuste por frecuencia; `limite-escenario/` guarda el ensayo extremo del piso del escenario. `respuesta-media-semillas.json` y `resumen-convergencia.json` reúnen resultados. Los Markdown de esa carpeta explican esos ensayos históricos. El [fundamento metodológico consolidado](informes/BASE-TEORICA-Y-METODOLOGIA-PREDICCION.md) los integra en el estudio posterior.

### `prediccion/estudio-difusion/`

| Subcarpeta | Ensayo o resultado |
|---|---|
| `calculos/`, `resultados/` | Primer ensayo de dispersión en fondo y laterales altos, con confirmación del fondo alto a 2 kHz. |
| `localizado/` | Ensayos de paños delimitados sobre superficies candidatas. |
| `d50-laterales/` | Difusión de fondo y laterales evaluada mediante D50 y C80. |
| `laterales-adelantados/` | Ensayos en sectores laterales más bajos y adelantados. |
| `sensibilidad-absorcion/` | Sensibilidad a pérdidas por absorción. |
| `absorcion-posterior/` | Paños de distintas áreas y alturas en la pared trasera alta. `resultados/` incluye el límite α = 1; `resultados-a080/` contiene la continuación con α = 0,80. |
| `reflectores/` | Primeros paneles reflectores, candidatos, posiciones y controles. |
| `reflectores-cobertura/` | Variantes para distribuir la energía hacia más receptores, incluidos retornos y distintas áreas. |
| `reflectores-frente-media/` | Variantes centradas en el frente y la franja media de la platea alta. |
| `reflectores-inclinacion/` | Cambios de inclinación vertical, horizontal y combinada, además de segmentación de paneles. |
| `reflectores-absorcion-localizada/` | Cuatro reflectores inclinados combinados con paños posteriores. `media_centro_a060/` es la propuesta principal con paño de 9,6 m². |
| `comparacion-sala-propuesta/` | Comparación principal a 1 kHz, tablas por punto, imágenes 3D y figuras para el informe. |
| `comparacion-octavas/` | Base y propuesta mixta de 63 a 8.000 Hz, coeficientes espectrales, tablas y gráficos. `fuentes/` documenta la referencia del absorbente; `modelos/` conserva las mallas utilizadas. |
| `dispersion-agudos/` | Variantes de dispersión en paneles y muros a 4/8 kHz, ecogramas, cambios por butaca y control a 1 kHz. |
| `proyectos/` | Proyectos exportados para abrir en I‑Simpa. |

Cada carpeta de experimento agrupa resultados relacionados. Sus archivos `README.md`, `objetivo.json`, `perfiles.json`, `variantes.json`, `criterios*.json`, `paneles*.json` o `panos*.json`, cuando existen, registran la configuración y las superficies ensayadas. Los archivos `matriz-*.json` enumeran las combinaciones de cálculo. Los nombres de caso son locales a cada ensayo.

Los scripts de la raíz de `estudio-difusion/` se reconocen por su función. El sufijo identifica el ensayo al que pertenecen.

| Familia de archivos | Función |
|---|---|
| `preparar_*.py` | Crear variantes de geometría, paños, materiales y proyectos. |
| `ejecutar.py`, `ejecutar_*.py`, `probar_dispersion_agudos.py` | Configurar y ejecutar corridas con el motor instalado de I‑Simpa. |
| `analizar.py`, `analizar_*.py`, `claridad_localizada.py`, `confirmar.py` | Obtener indicadores, comparar variantes y evaluar repeticiones. |
| `visualizar_*.py`, `informar_*.py`, `entregables_*.py`, `localizado_entregables.py` | Crear figuras y documentos de resultados. |
| `verificar_*.py` | Comprobar geometrías, referencias y configuración de ensayos. |
| `compactar_*.py` | Agrupar salidas nativas en ZIP conservando los resultados. |
| `nativo.py`, `localizado_nativo.py` | Acceso a los formatos nativos mediante las bibliotecas instaladas de I‑Simpa. |
| `recorridos.py`, `rutas_estudio_mixto.py` | Estudiar recorridos geométricos candidatos de reflexión. |
| `espectros_octavas.py`, `estado_octavas.py` | Documentar materiales espectrales y estado del barrido de frecuencias. |
| `mapa_receptores_virtuales.py`, `repriorizar_frente_media.py` | Ubicar receptores y aplicar la prioridad espacial del estudio. |
| `tanda_*.py`, `sensibilidad_absorcion.py` | Organizar barridos y ensayos de sensibilidad. |
| `*.cbin`, `*-caras.json`, `malla-base.json`, `panos.json` | Mallas y selección de caras de las primeras variantes. |

### Cómo leer una carpeta de cálculo

Nombres como `propuesta-F1-8000Hz-N600000-seed20261019` indican variante, fuente, frecuencia, partículas y semilla. Algunos incluyen además absorción (`a…`) y dispersión (`s…`). La configuración XML permite comprobar las condiciones efectivas.

| Archivo o carpeta repetido | Qué contiene |
|---|---|
| `config.xml` | Entrada completa del motor para esa corrida. |
| `ejecucion.json` | Metadatos, parámetros, duración de ejecución y huellas de archivos. |
| `motor.log` | Mensajes y progreso del cálculo. |
| `resultados-lineales.json` | Ecogramas energéticos por receptor y estadísticas de partículas. |
| `Punctual receivers/` | Salidas nativas de los receptores puntuales. |
| `Surface receiver/`, `Intensity animation/` | Salidas de superficies e intensidad cuando están presentes. |
| `*.recp`, `*.gabe` | Archivos de resultados nativos de I‑Simpa. |
| `salidas-nativas.zip` | Archivo que conserva salidas nativas compactadas. |
| `mesh.cbin`, `tetramesh.mbin` | Malla de superficies y malla tetraédrica referenciadas por la corrida. |

En `resultados/`, `medias.*` y `respuestas-medias.*` contienen indicadores obtenidos de respuestas medias; `semillas.*`, `por-semilla.*` e `indicadores-por-semilla.*` conservan realizaciones individuales. `diferencias.*`, `comparaciones.*` y `resumen-*` reúnen cambios y agrupaciones. Los `verificacion*.json` registran controles y los PNG representan las tablas. Los NPZ almacenan series numéricas comprimidas, como los ecogramas medios del primer ensayo a 2 kHz.

## 5. Informes y documentos de trabajo

### `informes/`

| Documento | Contenido |
|---|---|
| [README.md](informes/README.md) | Índice de la documentación del estudio. |
| [AVANCES-Y-ESTADO-DEL-ESTUDIO-ACUSTICO.md](informes/AVANCES-Y-ESTADO-DEL-ESTUDIO-ACUSTICO.md) | Hitos, decisiones y estado de la investigación. |
| [BASE-TEORICA-Y-METODOLOGIA-PREDICCION.md](informes/BASE-TEORICA-Y-METODOLOGIA-PREDICCION.md) | Supuestos de la base, calibración, convergencia y metodología. |
| [INFORME-COMPARATIVO-SALA-SIN-TRATAMIENTO-Y-PROPUESTA-MIXTA.md](informes/INFORME-COMPARATIVO-SALA-SIN-TRATAMIENTO-Y-PROPUESTA-MIXTA.md) | Informe principal con motivación, metodología, geometrías, resultados y conclusiones, incluida la continuación de dispersión en agudos. |
| [MAPA-DE-RECEPTORES-VIRTUALES-PLATEA-ALTA.md](informes/MAPA-DE-RECEPTORES-VIRTUALES-PLATEA-ALTA.md) | Ubicación y significado de los doce receptores virtuales. |
| `PLAN-DE-ESTUDIO-D50-C80-Y-TRATAMIENTOS-POR-ZONA.md` | Organización del estudio de definición y claridad por zonas. |
| `PRIORIDAD-FRENTE-Y-ZONA-MEDIA-PLATEA-ALTA.md` | Selección de posiciones objetivo y controles posteriores. |
| `PLAN-PROPUESTO-ABSORCION-POSTERIOR-PLATEA-ALTA.md` | Plan de ensayos de absorción posterior. |
| `PLAN-DE-ESTUDIO-DE-REFLECTORES-PLATEA-ALTA.md` | Plan de geometrías reflectoras y criterios de evaluación. |
| `ESTUDIO-MIXTO-REFLECTORES-Y-ABSORCION-LOCALIZADA.md` | Protocolo de la combinación de reflectores con absorción. |
| `PROTOCOLO-COMPARACION-POR-OCTAVAS.md` | Condiciones y espectros de la comparación de 63 a 8.000 Hz. |
| `RESULTADOS-LATERALES-BAJOS-Y-ADELANTADOS.md` | Ensayos de dispersión en sectores laterales más bajos. |
| `RESULTADOS-LIMITE-ABSORCION-POSTERIOR.md` | Primer límite de absorción posterior ideal. |
| `RESULTADOS-ABSORCION-POSTERIOR-080.md` | Pared completa y paños posteriores con α = 0,80. |
| `RESULTADOS-INICIALES-REFLECTORES-PLATEA-ALTA.md` | Primer ciclo de geometrías reflectoras. |
| `RESULTADOS-GEOMETRIAS-COBERTURA-PLATEA-ALTA.md` | Distribución de área y cobertura de los reflectores. |
| `RESULTADOS-REFLECTORES-LATERALES-FRENTE-MEDIA.md` | Paneles laterales dirigidos al frente y la franja media. |
| `RESULTADOS-INCLINACION-Y-SEGMENTACION-REFLECTORES.md` | Comparación de orientaciones y segmentación. |
| `RESULTADOS-ESTUDIO-MIXTO-REFLECTORES-ABSORCION.md` | Resultados de los cuatro reflectores más paños absorbentes. |
| `RESULTADOS-COMPARACION-POR-OCTAVAS.md` | Resultados de la base y la propuesta mixta en ocho octavas. |
| `RESULTADOS-DISPERSION-AGUDOS-PLATEA-ALTA.md` | Estudio de picos, concentración temporal y dispersión a 4/8 kHz. |
| `Avance_2_PT_Aula_Magna_formato_original.docx`, `Avance_2_PT_Aula_Magna_para_completar.docx` | Versiones del documento de avance académico en Word. |
| `estudio-acondicionamiento.html` | Lector del Markdown del informe principal, con tablas e imágenes estáticas. |
| `vendor/` | Biblioteca Markdown del lector web y licencias. |

Los planes y ensayos tienen alcances distintos. Las cifras se interpretan con la banda, las fuentes, los receptores y los supuestos que declara cada documento. Algunas notas tempranas conservan menciones a archivos eliminados durante la limpieza del proyecto. El proyecto `.proj` de la raíz de `prediccion/` y los informes comparativos posteriores permiten ubicar la base de trabajo actual.

## 6. Webs, entregables y documentación histórica

| Ubicación | Función |
|---|---|
| [index.html](index.html) | Informe web de las mediciones del Aula Magna, con navegación hacia modelo 3D, comparación y estudio de tratamientos. |
| [comparacion-prediccion.html](comparacion-prediccion.html) | Página de contraste entre mediciones y base predictiva, con datos y gráficos incorporados. |
| [imus_captacion_acustica.html](imus_captacion_acustica.html) | Informe adicional de la sala de captación IMUS. |
| `web-comparacion/src/` | Plantilla HTML, estilos, aplicación JavaScript y datos de la página comparativa. |
| `web-comparacion/dist/` | Página construida, `datos-comparacion.json` y copia de `metodologia.md`. |
| `web-comparacion/build.mjs` | Reconstrucción de la página comparativa desde su fuente. |
| `web-comparacion/.openai/` | Configuración de alojamiento de esa web. |
| `web-comparacion/.git/` | Historial Git propio del proyecto web local. |
| `entregables/Avance_2_PT_completado.docx` | Documento de avance generado para entrega. |
| `entregables/completar.py`, `planta_referencia.jpg`, `qa/` | Herramientas, imagen de apoyo y espacio de revisión de esa entrega. |
| `entregables/exportar_datos_comparables.py` | Generador de los CSV de `datos/predicciones/`. |
| [descartados/README.md](descartados/README.md) | Índice de documentos históricos, con motivos de archivo. |
| `descartados/informes/` | Propuesta preliminar, estudio QRD, criterios previos de C80/D50 y primeras pruebas y planes de difusión. |
| `descartados/prediccion/` | Plan inicial de investigación archivado. |
| `descartados/inventario.json`, `verificacion-enlaces.json` | Registro del traslado y comprobación de referencias. |

El lector `informes/estudio-acondicionamiento.html` carga su Markdown automáticamente cuando se sirve por HTTP. Al abrirlo directamente desde una carpeta, permite seleccionar ese Markdown. Para consultarlo localmente por HTTP se puede ejecutar `py -m http.server 8765 --bind 127.0.0.1` desde la raíz y abrir `http://127.0.0.1:8765/informes/estudio-acondicionamiento.html`.

## 7. Configuración y archivos locales auxiliares

| Ruta | Uso |
|---|---|
| `.git/` | Historial y metadatos del repositorio principal. |
| `.gitignore` | Excluye `analisis/salida/`, cachés de Python, `entregables/` y `web-comparacion/` del repositorio principal. |
| `_config.yml` | Excluye las carpetas voluminosas de corridas `calculos/` indicadas en su lista al publicar con GitHub Pages. Los informes y resultados enlazados siguen formando parte del sitio. |
| `.claude/launch.json` | Configuración local para servir la web con Python en el puerto 8765. |
| `.codex-attachments/` | Adjuntos locales de trabajo; actualmente contiene una imagen. |
| `.codex-avance2/` | Material auxiliar de elaboración del avance, con scripts, cálculos, imágenes, referencias y carpetas de revisión. |
| `__pycache__/`, `*.pyc` | Caché de Python generada al ejecutar scripts. |

`entregables/` y `web-comparacion/` existen en este equipo y están excluidas del repositorio principal. Otras carpetas auxiliares y documentos Word pueden estar pendientes de incorporación a Git. Por eso, una clonación contiene los archivos efectivamente publicados en el historial y puede requerir regenerar salidas o recibir los entregables locales. El diccionario de `datos/predicciones/` documenta las tablas distribuidas para análisis.

## 8. Relación entre datos, modelos e informes

Las sesiones REW y los WAV de `datos/` sustentan las mediciones. `analisis/` los procesa para extraer parámetros y diagnósticos. La geometría de `modelo-3d/` y las hipótesis de materiales alimentan los proyectos de `prediccion/`. Las corridas guardan las respuestas simuladas y sus indicadores. `datos/predicciones/` reúne las tablas comparables de ambas procedencias. `informes/` interpreta esas comparaciones y las páginas HTML facilitan su lectura.

La propuesta principal combina cuatro reflectores inclinados con un paño posterior localizado. Los ensayos de difusión posteriores estudian posibles mejoras de los rebotes en agudos. El alcance de demostración de concepto, las diferencias entre fuentes y las limitaciones de la base se explican en el informe principal y en la metodología.
