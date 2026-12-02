# 5. ¿De qué problemas nos dimos cuenta?

> **Objetivo de este bloque:** Presentar con claridad y orden **los hallazgos del proyecto**. Para defender bien este trabajo es fundamental separar dos tipos de problemas que descubrimos:
> 1. **Los problemas acústicos propios del Teatro Aula Magna**, y
> 2. **Los problemas técnicos y metodológicos** que detectamos al analizar las mediciones y construir el modelo (reconocerlos no debilita el proyecto; al contrario, demuestra rigor ingenieril).

---

## Parte A — Problemas acústicos detectados en el recinto

### 1. En la platea alta (P8 y P9) el sonido llega con menor definición y mayor peso tardío
Tanto la escucha en terreno como las mediciones objetivas confirmaron una diferencia clara entre sentarse abajo y sentarse arriba:

- **Proporción de energía tardía (> 80 ms) en bandas medias-altas (1, 2 y 4 kHz):**
  - Con **parlante:** en platea baja es **25,2 %** y bajo balcón **20,6 %**, mientras que en la **platea alta sube a 46,0 %** (casi el doble de peso relativo de cola).
  - Con **globo:** la tendencia se confirma; sube de **41,2 %** (platea baja) y **37,0 %** (bajo balcón) a **49,3 %** en la **platea alta**.
- **Caída en definición (D50) y claridad musical (C80) a 1.000 Hz:**
  - Con **parlante**, el D50 baja desde ~**68 %** en platea baja hasta ~**44 %** en platea alta, y el C80 cae desde ~**+5,4 dB** hasta ~**+0,8 dB**.
  - Con **globo**, el D50 en platea alta baja a ~**36 %** y el C80 ronda apenas **+0,2 dB** (incluso negativo en algunas bandas como 2 kHz).

**Traducción al oyente:** Arriba el sonido se siente **más lejano, menos nítido y más dominado por la reverberación** que en la platea baja.

---

### 2. Causa real del problema: NO es una "reverberación aparte", sino falta de energía temprana
Al principio podría pensarse que la platea alta tiene "demasiada reverberación atrapada solo allá arriba". El diagnóstico demostró algo mucho más interesante y útil para diseñar:

- El **T30** es muy parecido en las tres zonas (alrededor de **1,6 a 1,8 s** en frecuencias medias). Toda la sala comparte el mismo gran volumen de aire.
- Lo que realmente penaliza a la platea alta es una doble combinación:
  1. **Menor peso relativo de la llegada directa y temprana:** al estar a unos 22–25 metros del escenario y en elevación, el sonido directo llega bastante más debilitado respecto de la platea baja.
  2. **Mayor peso de rebotes intermedios y tardíos (especialmente entre 80 y 300 ms):** incluso si excluimos el sonido directo, la platea alta tiene una relación desplazada hacia la ventana de 80–300 ms respecto de los 20–80 ms.

El análisis geométrico descartó una explicación simplista ("es un eco directo del muro de atrás", ya que ese rebote de primer orden queda bloqueado por las propias gradas en el modelo) y apuntó hacia **rebotes múltiples entre muros laterales** y **recorridos por el cielo hacia el muro posterior alto**.

---

### 3. Persistencia de agudos e hipótesis de *flutter echo*
Durante las pruebas en terreno se percibió una **persistencia molesta en agudos** en la zona superior, lo que levantó la sospecha de *flutter echo* (rebotes repetitivos rápidos).

Al analizar las grabaciones en 2, 4 y 8 kHz buscando periodicidad:
- **No apareció un único eco simple ni un único periodo repetitivo común** a todos los puntos y fuentes.
- Esto **no niega** lo escuchado en terreno (porque el fenómeno puede variar de un asiento a otro o involucrar geometrías complejas como cielo escalonado y peldaños), pero **sí nos advirtió** que no podíamos prometer que "poniendo un panel en una sola pared desaparecería mágicamente un eco único".

---

### 4. Comportamiento muy distinto en la zona "bajo balcón"
El voladizo del balcón crea una zona acústicamente diferente al resto de la sala:
- Tiene menor altura libre y recibe menos reflejos del techo principal, por lo que en las mediciones muestra valores de claridad (C80/D50) más altos que la platea alta, pero está físicamente en "sombra" respecto de parte de la proyección superior.
- **Conclusión clave:** bajo balcón **no necesita el mismo tratamiento acústico** que la platea alta (no tiene sentido llenarlo de absorbente); su principal desafío en eventos amplificados es de **cobertura y refuerzo sonoro dedicado**, no de acondicionamiento pasivo.

---

### 5. El dilema central: mejorar claridad SIN secar la música
El problema de diseño más delicado que detectamos es la **tensión entre D50, C80 y T30**:
- Si alguien intentara arreglar el teatro simplemente agregando mucha absorción, bajaría la cola reverberante y **arruinaría el carácter musical/orquestal** del Aula Magna.
- Además, en el modelo observamos que en ciertas butacas de la franja media de la platea alta hay bastante energía concentrada entre **50 y 80 ms** (lo que no suma a D50 pero sí suma a C80), haciendo difícil mejorar todas las butacas por igual con un solo recurso.

---

## Parte B — Problemas técnicos y metodológicos que descubrimos en el proceso

Descubrir estos detalles a tiempo evitó cometer errores graves de interpretación:

| Problema detectado | Qué pasó realmente | Cómo se resolvió / manejó |
|---|---|---|
| **Sesgo por directividad del parlante** | El parlante B115W casi no cambia el T30 (+3,7 %), pero hace que **C80 suba ~3 dB** y **D50 ~20 puntos** en promedio respecto al globo cuasi-omnidireccional. | Se mantuvieron **ambas campañas separadas** como referencias distintas; nunca se mezclaron en un mismo promedio. |
| **Falta de energía del globo en graves** | En 63–250 Hz el globo no genera suficiente señal sobre el ruido de fondo (INR < 45 dB). Sin filtro de calidad, daba valores falsos (hasta 15 s en 63 Hz). | Se implementaron **compuertas automáticas de calidad** (INR y correlación según ISO 3382) para rechazar ajustes dominados por ruido. |
| **Dos grabaciones duplicadas en globos** | El análisis de audio detectó que las tomas `F1-P3` y `F2-P6` tenían audio idéntico a otras posiciones (`F1-P2` y `F2-P4`). | Se **excluyeron de los promedios** (trabajando con 16 tomas válidas de globo) y se dejó documentado con total transparencia. |
| **Solo 2 puntos medidos arriba y confusión de etiquetas** | P8 y P9 cubren solo el primer bloque de la platea alta (no las filas de más atrás) y en notas antiguas aparecían con el nombre erróneo de "gradería inferior". | Se corrigió la nomenclatura a **platea alta** y en el modelo 3D se agregaron **12 receptores virtuales** para evaluar toda la zona y no guiarse solo por dos puntos. |
| **Error conceptual corregido en el RT** | En etapas tempranas existía la duda sobre si T20 y T30 de REW debían multiplicarse por 3 o por 2. | Se verificó y documentó que **REW ya los entrega extrapolados a 60 dB**; nunca se vuelven a multiplicar. |
| **Vacíos de medición en terreno y límites del modelo** | Faltó un registro calibrado de **ruido de fondo ($L_{eqA}$ en dBA)** con sonómetro, medición en sitio de temperatura/humedad, y todas las mediciones son en **sala vacía**. Además, en 250 Hz el modelo simulado no logró calibrar bien el C80 (posiblemente por estructuras complejas como el escenario hueco). | Todo quedó **declarado explícitamente** como limitación y pendiente, sin inventar datos ni ocultar las bandas menos calibradas. |

---

## Resumen para llevar a la exposición

1. **El problema acústico principal está en la platea alta:** no porque tenga una reverberación separada, sino porque recibe **menos energía temprana** en comparación con el peso de la cola reverberante (>80 ms), generando sensación de lejanía y menor definición.
2. **Las tres zonas no se tratan igual:** la platea baja funciona bien como referencia musical, bajo balcón es un tema de cobertura/refuerzo, y la platea alta es donde tiene sentido estudiar acondicionamiento localizado.
3. **El rigor metodológico fue clave:** detectar a tiempo el sesgo direccional del parlante, los duplicados de globo y la falta de muestreo espacial arriba permitió evitar diagnósticos equivocados.
