# 3. ¿Qué necesitamos medir?

> **Objetivo de este bloque:** Explicar qué datos concretos hay que levantar dentro de un teatro para poder diagnosticarlo de forma objetiva, por qué no basta con "escuchar un rato" y por qué debemos medir distintas zonas y frecuencias.

---

## La pieza central: la Respuesta al Impulso (IR)

Si quieres saber cómo se comporta acústicamente una sala, no necesitas grabar una orquesta entera tocando durante una hora. Lo que necesitas medir es la **Respuesta al Impulso** (*Impulse Response* o **IR**).

### ¿Qué es una Respuesta al Impulso en palabras simples?
Imagina que estás en una butaca y alguien en el escenario emite un "chasquido" instantáneo e ideal. Lo que llega a tu oído es:
1. Primero el golpe directo,
2. Luego los primeros rebotes en muros y techo,
3. Y finalmente una cola de rebotes cada vez más densa hasta desaparecer.

Esa grabación de cómo la sala "responde" a un impulso entre una fuente y un receptor es la **huella digital acústica** de ese punto de la sala. A partir de una sola IR limpia podemos calcular **todos los parámetros objetivos**: T30, T20, EDT, D50, C80, C50 y la distribución exacta de energía en el tiempo.

---

## ¿Qué parámetros necesitamos obtener de esas mediciones?

De acuerdo con la norma internacional **ISO 3382-1** (medición de parámetros acústicos en recintos para espectáculos), necesitamos extraer cuatro familias de información:

| Qué medimos | Para qué nos sirve en el Aula Magna |
|---|---|
| **Reverberación (T30, T20 y EDT)** | Saber cuánto tarda en apagarse el sonido (globalmente y en el tramo inicial) y confirmar si el teatro mantiene un carácter adecuado para música. |
| **Definición y claridad (D50, C80 y C50)** | Medir qué tan nítida llega la energía temprana frente a la cola tardía. Es clave para diagnosticar la sensación de "lejanía" en la platea alta. |
| **Distribución temporal de energía (ventanas y ecograma)** | Ver **en qué milisegundos** (0–50 ms, 50–80 ms, 80–300 ms, >300 ms) llega la energía y detectar si existen picos fuertes o secuencias repetitivas (*flutter echo*). |
| **Comportamiento por bandas de frecuencia** | Analizar por separado graves, medios y agudos (bandas de octava desde **125 Hz hasta 4.000 Hz** como núcleo normativo, extendido a **63 Hz y 8.000 Hz** para observar extremos y agudos). |

---

## ¿Dónde necesitamos medir? Las tres zonas del Aula Magna

Un teatro grande **no suena igual en todas sus butacas**. Medir en un solo asiento al medio de la sala sería un error grave porque escondería los problemas locales.

En el Teatro Aula Magna distinguimos **tres zonas de audiencia** con comportamiento físico muy diferente:

```text
  [ ESCENARIO ] ──►  1. PLATEA BAJA (Piso abierto)
                        Visión y llegada directa limpia desde el escenario.
                        Gran volumen de aire encima.

                 ──►  2. BAJO BALCÓN
                        Cubierto por el voladizo superior; menos altura libre,
                        sombra parcial del techo principal y acústica más cerrada.

                 ──►  3. PLATEA ALTA (Nivel elevado)
                        Más lejos del escenario y en altura; recibe menos sonido
                        directo y está rodeada por el cielo alto y el muro posterior.
```

Además, la norma exige usar **al menos dos posiciones distintas de fuente en el escenario** (en nuestro caso, una más centrada y otra desplazada lateralmente). ¿Por qué? Porque en la vida real los músicos y expositores no están clavados en un único punto del escenario; medir con dos fuentes evita sacar conclusiones engañosas que dependan de una sola geometría simétrica.

---

## ¿Qué otras condiciones y datos necesitamos registrar?

Para que las mediciones sean confiables y luego permitan construir un modelo 3D y comparar escenarios, no basta con grabar audio. También hace falta levantar:

1. **Geometría y materialidad del recinto:**
   - Planos arquitectónicos (planta y corte), alturas, ubicación de pilares, balcón, cielo y escenario.
   - Qué materiales cubren cada superficie (madera/parquet, butacas tapizadas, alfombras en pasillos, cortinas, muros rígidos, paneles existentes en escenario).
2. **Condiciones de la sala durante la medición:**
   - **Ocupación:** las mediciones se realizan en **sala vacía** (sin público). Esto es fundamental registrarlo porque las personas absorben sonido, sobre todo en medios y agudos.
   - **Configuración escénica:** telón de boca abierto, paneles de fondo, puertas cerradas, butacas en posición normal.
3. **Condiciones ambientales (temperatura y humedad relativa):**
   - La velocidad del sonido cambia con la temperatura, y la **humedad relativa** afecta directamente cuánto absorbe el propio aire en frecuencias agudas (4–8 kHz, según norma ISO 9613-1).
4. **Calidad de la señal frente al ruido de fondo:**
   - Para que un cálculo de **T30** sea válido según ISO 3382, la señal medida debe sobresalir al menos **45 dB** por encima del ruido de fondo (**INR ≥ 45 dB**); para **T20**, al menos **35 dB**.
   - Asimismo, para caracterizar si la sala es suficientemente silenciosa para conciertos o conferencias, un estudio completo requiere medir el **nivel de ruido de fondo calibrado en dBA ($L_{eqA}$)** con un sonómetro integrador. *(Como veremos en el bloque 5, distinguir qué se pudo medir en terreno y qué quedó pendiente es clave para defender el proyecto con rigor).*

---

## Resumen para llevar a la exposición

1. Medimos **Respuestas al Impulso (IR)**: la huella digital del sonido entre el escenario y cada butaca.
2. De cada IR extraemos **T30/EDT** (reverberación), **D50/C80** (definición y claridad) y **energía por ventanas de tiempo**, siempre separados por **bandas de frecuencia**.
3. Medimos con **múltiples fuentes y en las tres zonas del teatro** (platea baja, bajo balcón y platea alta), porque promediar toda la sala ocultaría justamente el problema que queremos resolver.
