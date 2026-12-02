# 2. ¿Qué son el T30, el D50 y el C80?

> **Objetivo de este bloque:** Explicar en lenguaje claro los tres indicadores acústicos que aparecen en todo el proyecto, qué escucha realmente una persona cuando estos suben o bajan, cómo se conectan entre sí y qué rangos tienen sentido para el Aula Magna.

Para no depender únicamente de impresiones subjetivas ("me suena lejano", "retumba mucho"), la norma internacional **ISO 3382-1** define indicadores objetivos que se calculan a partir de una medición del recinto. En nuestro proyecto nos concentramos en tres protagonistas principales: **T30**, **D50** y **C80** (acompañados de un parámetro auxiliar llamado **EDT**).

---

## 1. T30 — ¿Cuánto tarda en apagarse el sonido? (Reverberación)

### Qué es
El tiempo de reverberación estándar (**RT60** o **$T_{60}$**) es el tiempo, en **segundos**, que tarda el sonido en decaer **60 decibeles** después de que la fuente se detiene (en la práctica, el tiempo hasta volverse prácticamente inaudible).

En una sala real casi nunca se puede medir directamente una caída limpia de 60 dB porque el ruido de fondo aparece antes. Por eso se mide un tramo más corto y limpio de la caída, y **se proyecta matemáticamente a 60 dB**:

- **T30:** mide la pendiente de caída entre **−5 dB y −35 dB** (un rango de 30 dB) y la extrapola a 60 dB.
- **T20:** hace lo mismo entre **−5 dB y −25 dB** (útil cuando hay menos margen respecto al ruido de fondo).
- **EDT (*Early Decay Time*):** mide los **primeros 10 dB** de caída (0 a −10 dB) extrapolados a 60 dB. Refleja mejor la sensación *inmediata* de reverberación que percibe el oído en cada asiento.

> **Aclaración importantísima (¡típica confusión!):** El T30 que entregan programas como REW **ya viene extrapolado a 60 dB**. **No** se multiplica por 2 ni por 3. Si el T30 dice `1,7 s`, significa que el tiempo de reverberación equivalente a 60 dB es `1,7 segundos`.

### Cómo se escucha
- **T30 bajo (ej. 0,6 – 1,0 s):** sala seca, muy controlada. Ideal para voz hablada o cine; suena "fría" o "chica" para música sinfónica.
- **T30 medio-alto (ej. 1,5 – 2,0 s):** sala viva y envolvente. Muy propio de teatros musicales y salas de concierto.
- **T30 muy alto (ej. > 2,5 – 3,0 s):** tipo iglesia o gimnasio; gran majestuosidad en coros u órgano, pero muy difícil para entender discursos o pasajes musicales rápidos.

### En el Aula Magna
El T30 medido en frecuencias medias (500–2.000 Hz) con la sala vacía está alrededor de **1,6 a 1,8 segundos**. Es un valor coherente con un teatro grande de vocación musical. Por eso el proyecto **no busca desplomar el T30**, sino conservar ese carácter reverberante.

---

## 2. D50 — ¿Cuánto del sonido llega "a tiempo" para entender con nitidez? (Definición)

### Qué es
**D50** significa *Deutlichkeit* (del alemán, "definición" o "nitidez"). Se expresa en **porcentaje (%)**.

Mide **qué porcentaje de toda la energía sonora que recibe tu oído llega durante los primeros 50 milisegundos (0,05 segundos)** desde que arriba el sonido directo:

$$D_{50} = \frac{\text{Energía entre } 0 \text{ y } 50\text{ ms}}{\text{Energía total recibida}} \times 100\%$$

### Por qué exactamente 50 milisegundos
El oído y el cerebro humano funcionan como un integrador temporal: todo reflejo que llega dentro de los primeros **~50 ms** después del sonido directo se **fusiona** con él y refuerza la nitidez (especialmente de las sílabas de la voz y los ataques de los instrumentos). Lo que llega después ya no suma definición inmediata; pasa a ser cuerpo o cola reverberante.

> **Ojo en la defensa:** D50 **no** es "el porcentaje de sonido directo". Incluye el **sonido directo MÁS todas las reflexiones tempranas que lleguen antes de 50 ms**. Por eso, si logramos que un panel refleje sonido hacia un asiento y ese rebote llegue a los 10 o 20 ms del directo, **sube el D50** sin necesidad de subir el volumen del escenario.

### Cómo se escucha
- **D50 bajo (ej. < 40 %):** el sonido se siente lejano, difuso o "envuelto en cola". Las palabras y ataques rápidos pierden filo.
- **D50 alrededor de 50 %:** buen punto intermedio entre nitidez y ambiente en un teatro musical.
- **D50 alto (ej. > 60–70 %):** gran claridad e inteligibilidad para la palabra; si es demasiado alto en toda la sala, la música sinfónica puede sentirse seca.

---

## 3. C80 — ¿Cuál es el balance entre claridad y reverberación musical? (Claridad Musical)

### Qué es
**C80** es el índice de **Claridad Musical** y se expresa en **decibeles (dB)**.

Compara la energía que llega en los **primeros 80 milisegundos** (sonido directo + reflexiones tempranas) contra toda la energía que llega **después de los 80 milisegundos** (la cola reverberante):

$$C_{80} = 10 \log_{10} \left( \frac{\text{Energía entre } 0 \text{ y } 80\text{ ms}}{\text{Energía posterior a } 80\text{ ms}} \right)$$

### Por qué 80 milisegundos en música (y 50 ms en palabra)
La música tolera una ventana temporal un poco más larga que el habla (80 ms en vez de 50 ms) antes de que las reflexiones empiecen a entorpecer la claridad; de hecho, las reflexiones entre 50 y 80 ms ayudan a dar cuerpo y cohesión a los instrumentos.

*(Nota: también existe **C50**, que usa el mismo cálculo en dB pero con corte en 50 ms, muy usado para evaluar palabra y directamente ligado matemáticamente a D50).*

### Cómo se lee el signo del C80 (en dB)
- **C80 = 0 dB:** llega exactamente la **misma cantidad de energía** antes de los 80 ms (50 %) que después de los 80 ms (50 %).
- **C80 positivo (+1, +2, +4 dB...):** domina la energía temprana (0–80 ms). El sonido es más claro y definido; si sube mucho (ej. > +3 o +4 dB), puede sentirse seco para música orquestal.
- **C80 negativo (−1, −2, −4 dB...):** domina la cola tardía (>80 ms). El sonido es más reverberante y fundido; si baja demasiado, se vuelve confuso o embarrado.

### Referencia de trabajo en este proyecto
Para música orquestal en salas de concierto se suele citar un balance cómodo alrededor de **−2 dB a +2 dB** (dependiendo del repertorio). En este proyecto adoptamos **C80 entre −2 y +2 dB** como marco de equilibrio musical para la platea alta, evitando empujarlo por encima de +2 dB solo por intentar subir el D50.

---

## ¿Cómo se conectan T30, D50 y C80? (La pieza clave del proyecto)

Imagina toda la energía sonora que llega a una butaca repartida en **tres cajas de tiempo**:

```text
  Llegada del sonido al oyente (tiempo desde el sonido directo = 0 ms)

  │◄──── 0 a 50 ms ────►│◄── 50 a 80 ms ──►│◄───────── > 80 ms ──────────►│
  │  CAJA 1: Temprana   │ CAJA 2: Interm.  │       CAJA 3: Tardía         │
  │  (directo + rebotes │  (cuerpo medio)  │     (cola reverberante)      │
  │   muy rápidos)      │                  │                              │
  └─────────────────────┴──────────────────┴──────────────────────────────┘
  │◄────── D50 ────────►│
  │◄─────────────── C80 (numerador) ──────►│◄──── C80 (denominador) ─────►│
```

Mirando esas tres cajas se entiende inmediatamente **la tensión central de todo el proyecto**:

1. **T30** depende principalmente de qué tan rápido se apaga la **Caja 3** (comportamiento global de la sala).
2. **D50** quiere que la **Caja 1 (0–50 ms)** pese más respecto del total.
3. **C80** compara **(Caja 1 + Caja 2)** contra la **Caja 3**.

### ¡Consecuencia fundamental!
Hay **dos caminos muy distintos** para subir el D50 en un asiento:
- **Camino A (recortar la Caja 3 con mucha absorción):** al achicar el total, el porcentaje de la Caja 1 sube... pero la Caja 3 se desploma, el **C80 se dispara hacia arriba** (la sala se seca) y el **T30 cae**.
- **Camino B (alimentar la Caja 1 con reflexiones tempranas bien dirigidas):** aumenta la energía útil que llega antes de 50 ms, sube el D50, **se conserva la cola reverberante (T30)** y el C80 sube de forma mucho más moderada y controlada.

Además, existe un **límite matemático** entre D50 y C80: si la Caja 2 (50–80 ms) tiene mucha energía, intentar empujar D50 muy alto puede hacer que C80 supere inevitablemente los +2 dB. Por eso en el proyecto **nunca miramos D50 solo**: siempre miramos **D50, C80 y T30 juntos**.

---

## ¿Cuándo un cambio realmente se nota al oído? (El concepto de JND)

En acústica no sirve celebrar un cambio de `0,01 segundos` o `0,1 dB` porque ningún ser humano puede oírlo. La norma ISO 3382-1 define la **JND (*Just Noticeable Difference* o Diferencia Apenas Perceptible)**, que es el cambio mínimo que un oyente promedio puede notar:

| Parámetro | Qué mide | Unidad | Cambio mínimo audible (JND según ISO 3382-1) |
|---|---|---|---|
| **T30** (y EDT) | Tiempo de reverberación | segundos (s) | **5 %** (en una sala de 1,7 s equivale a ~0,085 s) |
| **D50** | Definición (energía 0–50 ms / total) | porcentaje (%) | **5 puntos porcentuales** (ej. pasar de 43 % a 48 %) |
| **C80** | Claridad musical (0–80 ms vs. >80 ms) | decibeles (dB) | **1 dB** |

> **Consejo para la defensa:** Citar los valores JND demuestra dominio inmediato del tema. Te permite explicar con propiedad por qué una variación pequeña de T30 (por ejemplo, menor a 0,05 s) **prácticamente conserva igual la reverberación percibida**, mientras que subir 4 o 5 puntos de D50 en la platea alta **sí empieza a ser relevante para el oyente**.

---

## Tabla resumen de consulta rápida

| Indicador | Pregunta que responde | Si es muy bajo... | Si es muy alto... | Meta de trabajo en platea alta (1 kHz) |
|---|---|---|---|---|
| **T30** | ¿Cuánto dura la estela sonora de la sala? | Sala seca, sin cuerpo musical | Sala excesivamente reverberante, todo se mezcla | **Conservar** carácter musical (~1,6–1,8 s) |
| **D50** | ¿Qué % de energía llega en los primeros 50 ms? | Sonido lejano, poco definido, difícil para palabra | Gran nitidez, pero puede restar envolvimiento musical | Acercar al entorno de **~50 %** (rango exploratorio 45–55 %) |
| **C80** | ¿Cómo se equilibra lo temprano (0–80 ms) frente a lo tardío (>80 ms)? | Sonido borroso/embarrado | Sonido seco, poca mezcla orquestal | Mantener en balance musical **−2 a +2 dB** |

*(Nota: los rangos de D50 y C80 arriba son **metas exploratorias de este proyecto** para equilibrar claridad y carácter musical en la platea alta, no una ley rígida universal para cualquier teatro o frecuencia).*
