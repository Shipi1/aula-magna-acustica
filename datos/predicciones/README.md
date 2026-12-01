# Datos acústicos comparables del Aula Magna UTFSM

CSV UTF‑8 con encabezados, separador coma y punto decimal. Todas las celdas de datos son numéricas o están vacías. Una celda vacía indica que el dato es inaplicable o no está disponible. Los CSV se pueden importar en Excel, Python o R. En Excel con configuración chilena, usar **Datos → Desde texto/CSV** y elegir coma como delimitador y una configuración con punto decimal para interpretar los números.

## Archivos

| Archivo | Contenido |
|---|---|
| [01_reflectores.csv](01_reflectores.csv) | Reflectores sin paño nuevo. Incluye cuatro ciclos de diseño a 1 kHz, sus controles, medias energéticas y semillas. |
| [02_rew.csv](02_rew.csv) | Exportes de REW de parlante y globo, promedio de tercios, y octavas calculadas desde los WAV de la campaña. |
| [03_difusion.csv](03_difusion.csv) | Fondo alto con dispersión 0,60 a 2 kHz y su base. Incluye R2 y el lateral alto Y negativo sobre la propuesta mixta a 4 y 8 kHz, con sus controles y el barrido exploratorio de 8 kHz identificado. |
| [04_absorcion.csv](04_absorcion.csv) | Solo absorción posterior a 1 kHz. Siete variantes con α = 0,80, el límite ideal α = 1 y sus controles respectivos. |
| [05_combinada.csv](05_combinada.csv) | Propuesta mixta principal de cuatro reflectores y paño posterior de 9,6 m², de 63 a 8.000 Hz. Incluye las variantes mixtas adicionales a 1 kHz y su control de cuatro reflectores. |
| [06_base_predictiva.csv](06_base_predictiva.csv) | Sala simulada sin tratamiento nuevo, de 63 a 8.000 Hz. Control `5101` de la propuesta `5102`. |
| [07_comparacion_directa.csv](07_comparacion_directa.csv) | Comparaciones ya cruzadas por fuente, receptor físico, frecuencia, método de medición y métrica. Cada fila contiene predicción, medición y diferencia. |

## Comparación directa

1. Para una comparación en octavas filtradas, usar `metodo_medicion_id = 3`. Para reproducir el contraste con el promedio de los tercios exportados de REW, usar `metodo_medicion_id = 2`. Conviene mantener fijos el método y el tipo de fuente medida al comparar casos.
2. `tipo_fuente_medida_id = 1` corresponde a barrido con parlante y `2` a globo. En la simulación, F1 y F2 son fuentes omnidireccionales. Las mediciones corresponden al estado de la sala durante la campaña. Una diferencia respecto de una simulación tratada expresa un contraste predictivo con esa referencia de campo.
3. `prediccion_menos_medicion = prediccion − medicion`. `tratamiento_menos_control` compara dos simulaciones del mismo ensayo, punto, fuente y banda. La segunda diferencia usa el `referencia_id` de cada caso. En D50 ambas diferencias se expresan en **puntos porcentuales**.

| `metrica_id` | Columna | Unidad |
|---:|---|---|
| 1 | `edt_s` | s |
| 2 | `t20_s` | s |
| 3 | `t30_s` | s |
| 4 | `c50_db` | dB |
| 5 | `c80_db` | dB |
| 6 | `d50_pct` | % |
| 7 | `ts_ms` | ms |

La tabla de comparación usa medias energéticas de simulación, excluye pilotos y usa las tomas de campo aceptadas. Los virtuales V01–V12 se conservan en las tablas de simulación. Para la comparación directa solo hay pares de campo P1–P9. Los casos de control pueden aparecer en varios estudios porque cada estudio usa su propia referencia. Para un contraste general con la sala actual usar el caso `5101`.

## Identificadores y calidad de datos

- `familia_id` corresponde al número inicial del CSV de simulación. `estudio_id` y `caso_id` se leen en el catálogo. `referencia_id` es el caso de control emparejado. `fuente_id` 1/2 significa F1/F2. `receptor_id` 1–9 significa P1–P9 y 101–112 significa V01–V12. `zona_id` 1/2/3 significa platea baja abierta, bajo balcón y platea alta.
- `semilla` vacía identifica el resultado agregado. `n_semillas` indica cuántas realizaciones se usaron para esa fila y `n_particulas` corresponde a una realización. `piloto = 1` identifica el barrido exploratorio de 120.000 partículas. Las medias se calculan sobre energías lineales antes de obtener los indicadores.
- En `02_rew.csv`, `metodo_id = 1` identifica el exporte original de REW, `2` el promedio de tercios y `3` el filtrado por octavas del WAV. `divisor_octava` vale 3 para tercios, 1 para octavas o agregados y 0 para banda ancha. `frecuencia_hz = 0` corresponde a banda ancha. `fase_filtro_id = 1` significa Forward. `toma_descartada = 1` identifica F1–P3 y F2–P6 de globo, conservadas para trazabilidad. Los ceros del exporte nativo de REW se conservan. En el promedio de tercios, T20 y T30 se calculan con valores positivos y \|r\| ≥ 0,98. Las columnas `n_tercios_*` indican cuántos tercios aportaron al promedio.
- Las columnas `rew_r_*` conservan la correlación del ajuste en REW. En predicción, `edt_r2`, `t20_r2` y `t30_r2` son coeficientes de determinación. `T30_revision` y `t30_sim_revision` marcan ajustes que el estudio de octavas dejó para revisión. `inr` y `inr_medicion_db` expresan la relación impulso/ruido en dB. `tc`, `tEarly`, `tLate`, `rew_topt` y `rew_t60m` están en segundos. `rew_toptStart` y `rew_toptEnd` están en dB. `dTot` es directo respecto del total en dB. `distancia_plano_m` es la estimación geométrica de campo.
- `total` y `E…` son energías lineales simuladas en ventanas relativas al directo. `E0_50`, por ejemplo, integra hasta 50 ms, incluyendo la llegada directa. Las columnas `nivel_*_dB` del ensayo de dispersión son niveles de energía simulada. Estos datos sirven para comparar ventanas dentro del modelo. Los niveles digitales de las mediciones y esas energías tienen referencias distintas. `fraccion_tardia` y `concentracion10ms` van de 0 a 1. `concentracion_3a16_pct` y `d50_pct` van de 0 a 100. Los retardos `retardo_max10ms` están en ms. Los campos de mínimos y máximos muestran el rango observado entre semillas.
- C50 de la simulación se deriva de D50. Los tiempos centrales `ts_ms` de simulación se obtienen de los ecogramas nativos disponibles, con paso de 1 ms y origen en la llegada directa geométrica. Los parámetros de las simulaciones se tomaron de sus tablas previas y se completaron cuando había ecogramas correspondientes. Los resultados de WAV proceden del procesamiento del proyecto con corrección de ruido. Promediar indicadores de tres tercios y filtrar la señal por octavas son procedimientos diferentes.

## Casos principales

| Caso | Estudio y condición |
|---:|---|
| 1303 | Cuatro reflectores con inclinación combinada, sin paño nuevo. |
| 3102 | Difusión sola en el fondo alto a 2 kHz, con tres semillas. Su control es `3101`. |
| 3203 | Difusión aplicada a R2 sobre la propuesta mixta. Su control confirmado es `3201`. El barrido piloto usa `3206`. |
| 3208 | Difusión del lateral alto Y negativo sobre la propuesta mixta. |
| 4108 | Solo absorción posterior, pared completa con α = 0,80. |
| 4202 | Solo absorción posterior, límite teórico de pared completa con α = 1. |
| 5101 | Base predictiva sin tratamiento, ocho octavas. |
| 5102 | Propuesta mixta principal, ocho octavas. |
| 5201 | Cuatro reflectores inclinados, control del ensayo mixto localizado a 1 kHz. |
| 5202 | Cuatro reflectores y paño medio central de 9,6 m², α = 0,60 a 1 kHz. Es la misma condición física de `5102` a 1 kHz. |

Las dos candidatas de difusión corresponden a objetivos distintos. El fondo alto a 2 kHz se estudió para reducir energía tardía. R2 se estudió para bajar un pico temprano a 4 y 8 kHz. Los informes respaldan efectos parciales y dependientes de la posición.

## Catálogo completo y fuentes

Los nombres de la última columna coinciden con los identificadores de las tablas de origen. Los informes describen las geometrías, los parámetros y los criterios de cada etapa. [Reflectores e inclinación](../../informes/RESULTADOS-INCLINACION-Y-SEGMENTACION-REFLECTORES.md) · [Difusión inicial](../../descartados/informes/RESULTADOS-INICIALES-DISPERSION-PLATEA-ALTA.md) · [Difusión en agudos](../../informes/RESULTADOS-DISPERSION-AGUDOS-PLATEA-ALTA.md) · [Absorción posterior](../../informes/RESULTADOS-ABSORCION-POSTERIOR-080.md) · [Informe comparativo](../../informes/INFORME-COMPARATIVO-SALA-SIN-TRATAMIENTO-Y-PROPUESTA-MIXTA.md) · [Resultados por octava](../../informes/RESULTADOS-COMPARACION-POR-OCTAVAS.md).

| Estudio | Caso | Variante de origen |
|---:|---:|---|
| 11 | 1101 | base |
| 11 | 1102 | adelantado |
| 11 | 1103 | combinado |
| 11 | 1104 | intermedio |
| 11 | 1105 | selectivo |
| 12 | 1201 | base |
| 12 | 1202 | central5 |
| 12 | 1203 | cobertura4 |
| 12 | 1204 | cobertura6 |
| 12 | 1205 | combinado |
| 12 | 1206 | equilibrio4 |
| 12 | 1207 | mixta6 |
| 12 | 1208 | retornos2 |
| 12 | 1209 | retornos_compactos2 |
| 13 | 1301 | base |
| 13 | 1302 | cobertura6 |
| 13 | 1303 | combinada |
| 13 | 1304 | combinado |
| 13 | 1305 | horizontal |
| 13 | 1306 | segmentada |
| 13 | 1307 | vertical |
| 14 | 1401 | base |
| 14 | 1402 | cobertura6 |
| 14 | 1403 | lateral8 |
| 14 | 1404 | lateral8_adel |
| 14 | 1405 | lateral8_equiv |
| 14 | 1406 | lateral8_inter |
| 14 | 1407 | lateral9 |
| 14 | 1408 | retornos2 |
| 31 | 3101 | base |
| 31 | 3102 | fondo_alto |
| 32 | 3201 | propuesta |
| 32 | 3202 | R1 |
| 32 | 3203 | R2 |
| 32 | 3204 | R3 |
| 32 | 3205 | R4 |
| 32 | 3206 | control |
| 32 | 3207 | fondo |
| 32 | 3208 | lateral_neg |
| 32 | 3209 | lateral_pos |
| 41 | 4101 | base |
| 41 | 4102 | med_centro_a080 |
| 41 | 4103 | med_completa_a080 |
| 41 | 4104 | med_exterior_a080 |
| 41 | 4105 | sup_centro_a080 |
| 41 | 4106 | sup_completa_a080 |
| 41 | 4107 | sup_exterior_a080 |
| 41 | 4108 | total_a080 |
| 42 | 4201 | base |
| 42 | 4202 | total_a100 |
| 51 | 5101 | sin_tratamiento |
| 51 | 5102 | propuesta |
| 52 | 5201 | referencia |
| 52 | 5202 | media_centro_a060 |
| 52 | 5203 | superior_centro_a060 |
| 52 | 5204 | superior_completa_a060 |
| 52 | 5205 | superior_completa_a080 |
