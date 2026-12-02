# 6. Soluciones probadas en el estudio

> **Objetivo de este bloque:** Mostrar el camino lógico de investigación que siguió el proyecto. En ingeniería acústica no se elige una solución "por intuición": se formulan hipótesis, se prueban familias de tratamientos en el modelo 3D y se analiza **por qué funcionaron o por qué no bastaron**.

Para evaluar cada alternativa de manera justa, todas las familias de soluciones se compararon en el simulador (**I-Simpa / SPPS**) contra exactamente la misma sala base sin tratamiento, observando **D50, C80, T30/EDT, energía por ventanas temporales** y los efectos secundarios sobre la platea baja y bajo balcón.

---

## Resumen del recorrido de pruebas

```text
  Intento 1: DIFUSIÓN / DISPERSIÓN
  "Repartir los rebotes sin absorber energía"
       └──► Resultado: mejora casi nula o incluso negativa en D50.
            Aprendizaje: dispersar no hace que el sonido llegue antes de 50 ms.
                                      │
                                      ▼
  Intento 2: ABSORCIÓN POSTERIOR AISLADA
  "Quitar los rebotes que vienen del muro trasero"
       └──► Resultado: sí sube D50, pero dispara C80 demasiado alto si es grande,
            o queda corta si es pequeña.
            Aprendizaje: solo recorta cola (>80 ms); sirve como apoyo, no sola.
                                      │
                                      ▼
  Intento 3: REFLECTORES ACÚSTICOS ORIENTADOS
  "Redirigir energía temprana (0–50 ms) hacia la platea alta"
       └──► Resultado: gran avance en D50 manteniendo C80 y T30 equilibrados,
            pero con cobertura desigual entre unas butacas y otras.
            Aprendizaje: es el mecanismo correcto para sumar energía temprana.
                                      │
                                      ▼
  Intento 4: ENFOQUE MIXTO (REFLECTORES + ABSORCIÓN LOCALIZADA)
  "Combinar aportes tempranos con un control moderado de retornos tardíos"
       └──► Resultado: logra el mejor equilibrio entre definición, claridad
            musical y conservación de la reverberación (ver Bloque 7).
```

---

## 1. Primera familia probada: Difusión / dispersión en muros

### Qué se probó
Se partió de una intuición muy común en acústica de teatros: aplicar superficies difusoras (antecedentes tipo QRD y ensayos de aumento de coeficiente de dispersión) en sectores de la platea alta —primero en el **muro posterior alto** y los **laterales altos**, y luego en **laterales más bajos y adelantados**— manteniendo fija la absorción para no secar la sala.

### Qué resultados dio
- **En el muro posterior alto:** el aumento de D50 a 1.000 Hz fue mínimo (del orden de **+0,5 puntos porcentuales**), muy por debajo del mínimo audible por el oído humano (5 puntos).
- **En los muros laterales más bajos y adelantados:** el efecto fue **negativo**; el D50 medio en los puntos de control de platea alta **cayó más de 3 puntos porcentuales**.

### Qué aprendimos
1. **Dispersar energía no la hace llegar más temprano.** Si un rebote llega tarde (cerca o después de 80 ms), dispersarlo en muchos ángulos no lo convierte mágicamente en sonido temprano (<50 ms).
2. **Dispersar en el lugar equivocado puede perjudicar:** si una pared lateral estaba enviando reflexiones tempranas útiles hacia la platea alta, volverla difusora "rompe" ese aporte útil y reduce la definición.
3. **Dónde sí conserva valor la difusión:** en pruebas complementarias en **frecuencias agudas (4 y 8 kHz)** se vio que aplicar dispersión selectiva sobre una superficie específica puede ayudar a suavizar picos muy concentrados, pero **no** como estrategia principal para resolver el déficit general de definición.

---

## 2. Segunda familia probada: Absorción posterior aislada

### Qué se probó
Se ensayó colocar material absorbente en el **muro posterior alto** (detrás de la platea alta), empezando por un **límite teórico extremo** (absorción total $\alpha = 1,0$ en toda la pared trasera para ver cuál era el techo máximo posible) y luego bajando a valores físicamente más realistas ($\alpha = 0,80$) en toda la pared y en distintas franjas parciales (superiores, medias, centrales o laterales).

### Qué resultados dio
- **Pared completa muy absorbente:** efectivamente **logró elevar el D50** por encima del 50 % en promedio, **pero empujó el C80 por encima de +2 dB** (alrededor de +2,4 a +3,0 dB), alejándose del balance musical deseado.
- **Paños parciales más pequeños:** conservaron mejor el C80, pero el aumento de D50 fue insuficiente por sí solo para corregir el déficit de la platea alta.

### Qué aprendimos
1. Se comprobó geométricamente que **el muro trasero está demasiado lejos para aportar sonido antes de 50 ms** a los asientos prioritarios. Por eso, absorber allí solo mejora D50 **quitando energía tardía (>80 ms)**.
2. **Usada sola, la absorción obliga a elegir un mal compromiso:** o pones demasiada y secas el balance musical (C80 demasiado alto), o pones poca y la mejora no alcanza.
3. Sin embargo, mostró que una **absorción localizada y moderada** podía funcionar muy bien **como complemento** de otro mecanismo que sí agregue sonido temprano.

---

## 3. Tercera familia probada: Superficies reflectoras orientadas

### Qué se probó
Ante el aprendizaje anterior, se cambió completamente el enfoque: en lugar de quitar sonido tardío, se modelaron **paneles reflectores rígidos elevados** para interceptar parte de la energía que sale del escenario y dirigirla directamente hacia la platea alta en los primeros milisegundos.

Se hicieron varios ciclos de pruebas variando:
- **Ubicación** (zonas adelantadas, intermedias, laterales y posteriores),
- **Cantidad y distribución de superficie** (distintos números y proporciones de paneles),
- **Inclinación y orientación** (giro vertical, horizontal y combinado), y
- **Segmentación** (dividir paneles grandes en módulos más pequeños).

### Qué resultados dio
- **El gran avance del proyecto:** por primera vez, los puntos medidos prioritarios de la platea alta se acercaron a **D50 ≈ 50 %** mientras el **C80 se mantuvo por debajo de +2 dB** y el **T30 prácticamente no cambió**.
- **El desafío que apareció:** al evaluar toda la platea alta con los 12 receptores virtuales (y no solo en P8 y P9), se vio que el beneficio **no era parejo en todas las butacas**. El frente respondía bien, pero ciertas posiciones de la franja media seguían con déficit e incluso algunas geometrías podían quitar energía a otros asientos si no estaban bien orientadas.

### Qué aprendimos
1. **Sumar energía temprana (0–50 ms) es el mecanismo físico correcto** para mejorar definición sin destruir la reverberación musical.
2. **La geometría y la orientación importan más que "poner más metros cuadrados":** paneles grandes mal ubicados o mal inclinados rinden peor que superficies mejor orientadas.
3. Además, en algunas butacas críticas hay bastante energía cayendo justo entre **50 y 80 ms**, por lo que sumar energía temprana por sí solo tiene límites si no se acompaña con un manejo fino del resto de la respuesta.

---

## 4. Cuarta familia probada: Enfoque combinado (reflectores + absorción localizada) y revisión multibanda

### Qué se probó
Tomando lo mejor de los pasos anteriores, se probaron **combinaciones** que juntaban reflectores orientados con distintos paños de absorción moderada en el fondo posterior, y luego se amplió la simulación desde 1.000 Hz hacia **ocho bandas de octava (63 Hz a 8.000 Hz)**, además de ensayos exploratorios de dispersión en frecuencias agudas (4 y 8 kHz).

### Qué aprendimos
- Combinar **aportes tempranos dirigidos** con **pérdidas tardías localizadas y suaves** permite un equilibrio mucho más controlable entre D50, C80 y T30 que cualquier estrategia aislada.
- **Ampliar a todas las frecuencias fue indispensable:** demostró que una solución no se comporta igual en graves, medios y agudos (por ejemplo, el mayor beneficio se concentra en frecuencias medias-altas, donde vive la definición, mientras que en graves las ondas largas casi no "ven" paneles pequeños y en alguna banda como 500 Hz conviene vigilar que el C80 no suba más de la cuenta).

---

## 5. Línea de trabajo separada: Refuerzo electroacústico por zonas

Desde las primeras etapas se analizó también el rol del sistema de amplificación (**line array** existente y posibles **altavoces de apoyo** bajo el balcón y en platea alta).

### Qué aprendimos y por qué se separó
- Para **eventos hablados o amplificados**, los altavoces de apoyo bajo balcón (y una buena cobertura hacia arriba) son esenciales y mucho más eficaces que intentar resolver todo con paneles pasivos.
- Pero para **conciertos orquestales acústicos** (sin amplificación), los parlantes están apagados. Por eso el proyecto mantiene estrictamente separadas ambas líneas: el **acondicionamiento físico** debe funcionar por sí mismo sin depender del refuerzo sonoro.

---

## Tabla comparativa rápida para la presentación

| Estrategia probada | Qué hace físicamente | Efecto en D50 | Efecto en C80 / T30 | Veredicto en el estudio |
|---|---|---|---|---|
| **Difusión sola** | Reparte rebotes en varios ángulos | Muy bajo o incluso negativo | Casi sin cambio | Descartada como solución principal para D50 (útil solo como apoyo puntual en agudos). |
| **Absorción posterior sola** | Quita energía tardía (>80 ms) | Sube D50 si el área es grande | Sube demasiado C80 y tiende a secar | Descartada sola; útil únicamente en escala moderada como complemento. |
| **Reflectores solos** | Suma energía temprana (0–50 ms) | Sube bien en puntos objetivo | Conserva bien C80 y T30 | Mecanismo principal validado en modelo, pero requiere afinar cobertura espacial. |
| **Enfoque mixto (reflectores + absorción localizada)** | Suma energía temprana + recorta suavemente retornos tardíos | Mejora repartida y controlada | Mantiene balance musical y T30 casi intacto | **Tipo de solución más equilibrada** para la platea alta. |
| **Refuerzo sonoro por zonas** | Proyecta sonido amplificado directo | Muy alto en usos amplificados | No aplica a música acústica sin PA | Línea complementaria separada (clave para bajo balcón y palabra). |
