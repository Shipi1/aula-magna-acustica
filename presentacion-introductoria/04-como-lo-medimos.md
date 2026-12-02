# 4. ¿Cómo lo medimos? (Metodología en terreno y salto a la simulación)

> **Objetivo de este bloque:** Explicar de forma clara y concreta cómo se ejecutó la campaña de medición en el Teatro Aula Magna, qué equipos se usaron, por qué se aplicaron **dos métodos distintos** (parlante y globos), cómo se procesaron los datos y cómo todo eso nos permitió construir un laboratorio virtual en 3D.

---

## 1. Cadena de equipamiento utilizada en terreno

Para capturar las respuestas al impulso del teatro se armó una cadena de medición portátil y controlada:

```text
  Computador (REW 5.31.3)
      │  genera señal de prueba (USB / ASIO)
      ▼
  Interfaz de audio (SSL 2+ MKII)
      │  salida de línea              ▲ entrada XLR con alimentación
      ▼                               │
  Fuente sonora en escenario          Micrófono de medición omnidireccional
  • Parlante activo (Behringer B115W) • Behringer ECM8000 en trípode
  • o Globo (fuente impulsiva)        • capta la respuesta en cada asiento
```

- **Software de medición:** **Room EQ Wizard (REW 5.31.3)**, estándar muy usado en acústica para emitir barridos, obtener la respuesta al impulso y calcular parámetros por bandas.
- **Interfaz de audio:** **SSL 2+ MKII** con controlador ASIO, para sincronizar con precisión la reproducción y la grabación.
- **Micrófono receptor:** **Behringer ECM8000**, micrófono de medición **omnidireccional** (capta el sonido de forma pareja desde todas las direcciones, tal como pide la norma ISO 3382-1).

---

## 2. ¿Por qué medimos con DOS fuentes distintas? (Parlante y Globos)

Esta es una de las decisiones más inteligentes de la campaña y un punto muy bueno para destacar en una defensa.

La norma ISO 3382-1 idealmente pide una **fuente dodecaédrica** (un parlante con forma de esfera de 12 caras que irradia sonido igual hacia todos lados). Como en terreno se contaba con un **parlante convencional de escenario (Behringer B115W)** —que proyecta el sonido más enfocado hacia adelante, sobre todo en medios y agudos—, el equipo decidió realizar **dos campañas paralelas en los mismos puntos**:

### Método A: Barrido senoidal logarítmico (*Sine Sweep*) con parlante
- **Cómo funciona:** El parlante emite un tono continuo que recorre suavemente desde los graves profundos hasta los agudos extremos. Luego el software (REW) aplica un proceso matemático (*deconvolución*) que transforma esa grabación en una Respuesta al Impulso súper limpia.
- **Ventaja:** Entrega **mucha energía en todas las frecuencias** (incluidos los graves), tiene una excelente relación señal/ruido (INR alto) y es **totalmente repetible**.
- **Limitación:** Al ser un parlante direccional, apunta más energía directa hacia el público que hacia el techo o los lados, lo cual tiende a **subir artificialmente** los indicadores de claridad (D50 y C80).

### Método B: Explosión de globos (fuente impulsiva de contraste)
- **Cómo funciona:** Se revienta un globo inflado en la misma posición del escenario y se graba directamente el estallido y su decaimiento en la sala.
- **Ventaja:** Irradia sonido de forma **cuasi-omnidireccional** (mucho más parecida a la fuente ideal de la norma), lo que permitió **cuantificar exactamente cuánto sesgaba la directividad del parlante** a nuestros resultados.
- **Limitación:** Entrega menos energía (sobre todo en bajas frecuencias), no es perfectamente repetible de un globo a otro y requiere controles estrictos para que el ruido de fondo no distorsione los cálculos.

> **Cómo resumirlo al público:** *"Usamos el parlante por su limpieza y energía en todas las bandas, y los globos como control omnidireccional para no engañarnos con la direccionalidad del parlante. Mantuvimos ambas campañas separadas para compararlas con honestidad."*

---

## 3. Mapa de posiciones medidas (Fuentes y Receptores)

Se midió la sala **vacía**, con el telón de boca abierto y las butacas en su posición habitual.

- **2 posiciones de fuente en el escenario:**
  - **F1:** zona central del escenario.
  - **F2:** desplazada lateralmente sobre el escenario (para ver cómo responde la sala ante fuentes asimétricas, como distintas secciones de una orquesta).
- **9 posiciones de micrófono (receptores P1 a P9)** distribuidas en las tres zonas:
  - **Platea baja (piso abierto):** `P1`, `P2`, `P4` y `P7` (4 puntos).
  - **Bajo balcón:** `P3`, `P5` y `P6` (3 puntos).
  - **Platea alta (nivel elevado):** `P8` y `P9` (2 puntos, ubicados en el primer bloque de filas elevadas, uno a cada lado).

En total se registraron **18 combinaciones con parlante** (2 fuentes × 9 receptores) y **18 grabaciones con globo** (de las cuales **16 resultaron válidas** tras detectar y descartar 2 archivos duplicados en la revisión de calidad).

---

## 4. Procesamiento y control de calidad de los datos

Además de los reportes directos de REW, el proyecto desarrolló un **procesamiento propio reproducible en Python** sobre los archivos de audio originales (WAV) para:
- Aplicar exactamente el mismo filtrado por bandas de octava a parlante y globo (así las diferencias reflejan las fuentes y no métodos distintos).
- Compensar automáticamente el piso de ruido de fondo (método de Lundeby) e integrar la curva de decaimiento (curva de Schroeder).
- Aplicar **compuertas estrictas de calidad** (exigir INR ≥ 45 dB para aceptar un T30 y buena linealidad de la curva) para evitar aceptar números falsos en bandas con poca señal.
- Separar la energía por ventanas temporales (0–50 ms, 50–80 ms, 80–300 ms, >300 ms) y explorar si había patrones periódicos repetitivos (*flutter echo*).

---

## 5. ¿Cómo pasamos de medir la sala a probar soluciones? (Modelo 3D y Simulación)

Medir nos permite **diagnosticar el presente**, pero no podemos colgar toneladas de paneles en el Teatro Aula Magna solo "para probar si funciona". Por eso el flujo completo del proyecto conectó el terreno con una simulación computacional:

```text
  1. MEDICIONES EN TERRENO          2. MODELO 3D DEL TEATRO
  (Parlante + Globo en F1/F2        (Construido desde planos ARQ-01
   y P1–P9; 34 tomas válidas)        y fotos; volumen ≈ 9.544 m³)
               │                                 │
               └──────────────┬──────────────────┘
                              ▼
             3. BASE PREDICTIVA EN I-SIMPA / SPPS
             (Simulación de partículas sonoras ajustada para
              aproximar los tiempos y tendencias medidas)
                              │
                              ▼
             4. LABORATORIO VIRTUAL DE PRUEBAS
             (Se añaden 12 receptores virtuales en platea alta
              para evaluar cobertura y se comparan alternativas
              de tratamiento bajo exactamente las mismas reglas)
```

- **Software de simulación:** **I-Simpa** con el motor **SPPS** (trazado energético de partículas sonoras en 3D).
- **Qué hace SPPS en palabras simples:** lanza cientos de miles (o millones) de "partículas" de energía sonora desde el escenario en todas direcciones, calcula cómo rebotan, se absorben o se dispersan contra las superficies del modelo 3D, y registra en qué milisegundo llega cada partícula a cada receptor.
- **Control estadístico:** como el trazado usa aleatoriedad, cada prueba importante se repite con **tres semillas aleatorias distintas** y se promedia su energía lineal para asegurarse de que una mejora sea real y no "ruido del simulador".

---

## Resumen para llevar a la exposición

1. Se midieron **18 puntos fuente-receptor** en las 3 zonas del teatro usando equipamiento calibrado en cadena con **REW**.
2. Se combinaron **barridos con parlante** (limpios y energéticos) y **explosiones de globo** (cuasi-omnidireccionales de contraste) para controlar el sesgo de directividad.
3. Los datos medidos pasaron por filtros estrictos de calidad y sirvieron de base para construir y calibrar un **modelo 3D en I-Simpa/SPPS**, donde pudimos ensayar soluciones de forma controlada antes de proponer cualquier intervención física.
