# 1. Introducción a la Acústica de Recintos

> **Objetivo de este bloque:** Que cualquier persona —sin conocimientos previos de ingeniería en sonido o física— entienda cómo viaja el sonido dentro de un teatro y por qué una sala grande puede sonar "clara", "cálida" o "confusa" dependiendo de su forma y sus materiales.

---

## ¿Qué es el sonido en palabras simples?

El sonido es una **onda de presión que viaja por el aire** a unos **342 metros por segundo** (aproximadamente 1.230 km/h, variando levemente según temperatura y humedad).

Tiene dos características fundamentales que usamos todo el tiempo en este proyecto:

1. **Nivel o intensidad (decibeles, dB):** qué tan fuerte o despacio llega el sonido.
2. **Frecuencia (Hertz, Hz):** qué tan **grave** o **agudo** es el sonido.
   - **Graves (63 – 250 Hz):** bombos, contrabajos, el "cuerpo" del sonido. Sus ondas son largas (varios metros) y rodean fácilmente los obstáculos.
   - **Medios (500 – 2.000 Hz):** donde vive la mayor parte de la voz humana y la inteligibilidad, además del núcleo melódico de casi todos los instrumentos.
   - **Agudos (4.000 – 8.000 Hz):** brillo, consonantes de la voz ("s", "t", "f"), platillos, detalle fino. Sus ondas son muy cortas (pocos centímetros), rebotan de forma muy direccional y el propio aire los absorbe con más facilidad a grandes distancias.

> **Idea clave para explicar en público:** Una sala no trata igual a todos los sonidos. Una cortina o una butaca puede absorber muy bien los agudos, pero casi no afectar a los graves. Por eso en acústica **siempre se analiza por bandas de frecuencia** (octavas: 63, 125, 250, 500, 1.000, 2.000, 4.000 y 8.000 Hz), no con un solo número.

---

## ¿Qué ocurre cuando un sonido nace dentro de un teatro?

Cuando un músico toca una nota o alguien habla en el escenario, ese sonido **no llega una sola vez** a los oídos del público. Llega en **tres etapas sucesivas**:

```text
Escenario (fuente)
   │
   ├── 1) SONIDO DIRECTO (0 ms)
   │      Viaja en línea recta desde el escenario hasta tu oído.
   │      Te dice DE DÓNDE viene el sonido y te da nitidez inicial.
   │
   ├── 2) REFLEXIONES TEMPRANAS (~5 a 80 ms después del directo)
   │      Primeros rebotes en muros laterales, techo o paneles cercanos.
   │      El cerebro los "funde" con el sonido directo: lo hacen sonar más
   │      fuerte, cercano y claro, SIN escucharse como un eco separado.
   │
   └── 3) COLA REVERBERANTE (después de ~80 ms)
          Miles de rebotes múltiples que van perdiendo energía lentamente.
          Genera la sensación de espacio, amplitud y "calidez" musical;
          pero si pesa demasiado frente a lo temprano, vuelve todo borroso.
```

### Una analogía muy útil: la habitación vacía vs. el cine

- **Una catedral o gimnasio vacío:** tiene mucha cola reverberante. Si alguien canta un coro, suena majestuoso y envolvente; pero si alguien habla rápido, las sílabas se pisan unas con otras y cuesta entender.
- **Un cine o estudio de grabación:** tiene mucha absorción y casi nada de cola. La voz se entiende perfecto, pero una orquesta sinfónica sonaría "seca", apagada y sin vida.
- **Un teatro musical como el Aula Magna:** busca el **equilibrio** entre ambos mundos: suficiente **energía temprana** para sentir cercanía y claridad, y suficiente **cola reverberante** para que la música respire y envuelva al público.

---

## Reverberación vs. Eco vs. Eco flotante (*flutter echo*)

En una presentación es muy común que el público confunda estos tres conceptos. Conviene tener la diferencia clarísima:

| Fenómeno | Qué es | Cómo se escucha |
|---|---|---|
| **Reverberación** | Suma densa y continua de muchísimos rebotes que se van apagando suavemente. | Como una "estela" uniforme que prolonga el sonido. En música es deseable si está controlada. |
| **Eco** | Un rebote aislado, fuerte y tardío que el oído distingue como una repetición separada. | Como repetir una palabra ("hola... *hola*"). Siempre es molesto en una sala. |
| **Eco flotante (*flutter echo*)** | Una seguidilla rápida y repetitiva de rebotes —generalmente en agudos— rebotando entre superficies enfrentadas o escalonadas. | Como un "zumbido metálico" o "aleteo" rápido (*prrrrr / tikitikitiki*) tras un aplauso o un golpe seco. |

---

## Las tres herramientas físicas que tiene la acústica arquitectónica

Cuando el sonido choca contra una pared, techo o panel, solo pueden ocurrir (en distintas proporciones) tres fenómenos útiles para el diseño acústico:

1. **Absorción (quitar energía):**
   - Materiales porosos o fibrosos (lana mineral, fibra de vidrio, cortinas gruesas, alfombras, butacas tapizadas, público) transforman parte de la energía sonora en una cantidad diminuta de calor.
   - **Se expresa con el coeficiente $\alpha$ (alfa):** va de `0` (no absorbe nada, refleja todo) a `1` (absorbe el 100 % de lo que le llega).
   - **Para qué sirve:** reducir reverberación excesiva o frenar rebotes tardíos molestos.
   - **Riesgo si se abusa:** seca demasiado la sala y quita volumen natural a la música.

2. **Reflexión orientada (redirigir energía):**
   - Superficies rígidas y lisas (madera maciza, contrachapado rigidizado, yeso, hormigón) hacen rebotar el sonido de manera ordenada, como un espejo hace rebotar la luz (*reflexión especular*).
   - **Para qué sirve:** aprovechar energía que normalmente se perdería hacia el techo alto o muros lejanos y **dirigirla a tiempo** (en los primeros milisegundos) hacia zonas del público donde llega poco sonido directo.

3. **Difusión / dispersión (repartir energía en muchas direcciones):**
   - Superficies con relieve calculado (como difusores tipo QRD) o formas curvas/facetadas rompen un rebote concentrado y lo reparten en múltiples ángulos, **sin absorber** gran parte de la energía.
   - **Para qué sirve:** suavizar rebotes agresivos, evitar focos o secuencias repetitivas de agudos (*flutter*) manteniendo viva la energía de la sala.
   - **Límite importante:** dispersar un sonido **no lo hace llegar más rápido**; solo cambia hacia dónde y con qué concentración se reparte.

```text
   ABSORCIÓN                  REFLEXIÓN ORIENTADA            DIFUSIÓN / DISPERSIÓN
  (quita energía)             (apunta la energía)            (reparte la energía)

    onda ──▶ ▓▓▓               onda ──┐  ┌──▶ hacia            onda ──▶ ╔═╗ ──▶ ↗
             ▓▓▓ (se atenúa)          ▼  │   el público                 ╚═╝ ──▶ →
             ▓▓▓                   ═══════                              ╔═╗ ──▶ ↘
                                 panel rígido                         relieve/forma
```

---

## ¿Por qué la acústica de una sala depende de su USO?

No existe "una sola acústica perfecta" para todos los recintos. Todo depende de para qué se usa la sala:

- **Palabra / conferencias:** prioriza que las consonantes y sílabas no se mezclen. Necesita tiempos de reverberación más cortos y alta proporción de energía temprana.
- **Música orquestal / conciertos acústicos:** necesita mayor tiempo de reverberación para que los instrumentos se fundan entre sí, ganen cuerpo y envuelvan al oyente, pero manteniendo suficiente definición para distinguir los pasajes rápidos y la ubicación de los músicos.
- **Sala multipropósito (caso del Aula Magna UTFSM):** su vocación principal es **musical/orquestal**, con usos complementarios de **palabra y eventos amplificados**. Esto explica una regla de oro del proyecto:
  - **Conservar el carácter musical reverberante** del teatro (no convertirlo en una sala seca de conferencias),
  - y **mejorar puntualmente la relación entre sonido temprano y tardío** en las zonas que sufren lejanía o falta de definición (especialmente la platea alta).

---

## Resumen para llevar a la exposición (3 ideas fuerza)

1. El sonido en un teatro llega en tres capas: **directo**, **reflexiones tempranas** (útiles) y **cola reverberante** (espacialidad/calidez).
2. La acústica de un recinto es un **equilibrio entre claridad y reverberación**, y cambia según la frecuencia (graves, medios, agudos) y según el uso (música vs. palabra).
3. Solo existen tres palancas físicas para moldear ese sonido: **absorber** (restar), **reflejar de forma orientada** (redirigir) y **difundir** (repartir). Entender qué hace cada una es la clave para entender todo el resto del proyecto.
