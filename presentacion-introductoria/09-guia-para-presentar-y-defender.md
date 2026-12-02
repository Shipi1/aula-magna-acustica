# 9. Guía práctica para presentar y defender el proyecto

> **Objetivo de este bloque:** Dar herramientas concretas a quienes **no estuvieron involucrados en el proyecto** para que puedan exponerlo con naturalidad, transmitir seguridad técnica y responder preguntas exigentes de un público o comisión evaluadora sin caer en trampas.

---

## 1. El resumen de 2 minutos (para practicar en voz alta)

Si alguien te pide que expliques de qué trata todo el proyecto en dos minutos, este es el hilo conductor completo:

> *"Este proyecto estudia el comportamiento acústico del Teatro Aula Magna de la UTFSM, un recinto grande de vocación principalmente musical y orquestal que también se usa para actos y eventos con palabra.*
>
> *En acústica de salas no buscamos simplemente 'quitar eco', sino equilibrar tres cosas que medimos con tres parámetros: el **T30**, que indica cuánto dura la reverberación de la sala; el **D50**, que mide qué porcentaje del sonido llega en los primeros 50 milisegundos para darnos definición; y el **C80**, que mide el balance entre claridad y reverberación para la música.*
>
> *Para diagnosticar el teatro medimos respuestas al impulso en sus tres zonas —platea baja, bajo balcón y platea alta— usando dos posiciones de fuente en el escenario y dos métodos distintos: barridos con parlante por su limpieza energética, y explosiones de globo como control casi omnidireccional para medir cuánto sesgaba la directividad del parlante.*
>
> *Al analizar los datos confirmamos que el teatro tiene una reverberación saludable para música (alrededor de 1,6 a 1,8 segundos), pero que en la **platea alta** el sonido se percibe más lejano y difuso: no porque haya una reverberación separada allá arriba, sino porque llega **menos energía temprana** frente al peso de la cola reverberante de la sala. También vimos que la zona bajo balcón tiene otra necesidad distinta, más ligada al refuerzo sonoro.*
>
> *Con las mediciones construimos y calibramos un modelo 3D en I-Simpa para probar soluciones sin intervenir el edificio. Descubrimos que **difundir solo** no mejora la definición temprana, y que **absorber solo** en el fondo seca demasiado el balance musical si se usa en exceso. En cambio, incorporar **superficies reflectoras orientadas** sí logra sumar energía temprana útil (0–50 ms) casi sin tocar la reverberación.*
>
> *Por eso proponemos un **enfoque mixto y localizado** en la platea alta —combinando reflexión temprana dirigida con absorción moderada y puntual— que busca acercar y definir el sonido arriba sin arruinar el carácter musical del teatro, manteniendo aparte la estrategia de refuerzo sonoro por zonas para eventos amplificados y reconociendo con rigor las restricciones reales del recinto y los límites propios de toda simulación."*

---

## 2. Frases que SÍ dan solidez vs. frases trampa que conviene EVITAR

En una defensa ante profesores o público técnico, muchas veces **cómo** dices algo importa tanto como **qué** dices.

| ❌ Evita decir... | ✅ Di mejor... | Por qué |
|---|---|---|
| *"Queremos eliminar la reverberación del teatro."* | *"Queremos **conservar** la reverberación musical del teatro y mejorar localmente la definición en la platea alta."* | El Aula Magna es un teatro musical; secarlo sería un error acústico grave. |
| *"El D50 mide cuánto sonido directo llega."* | *"El D50 mide el porcentaje de energía en los primeros **50 ms**: sonido directo **más** reflexiones tempranas."* | Justamente por eso funcionan los reflectores: porque agregan reflexiones tempranas útiles. |
| *"El T30 de REW hay que multiplicarlo por 2 para sacar el RT60."* | *"T20 y T30 **ya vienen extrapolados a 60 dB**; el número 20 o 30 solo indica el rango de caída que se usó para calcular la pendiente."* | Es un error clásico; aclararlo demuestra que sabes leer mediciones reales. |
| *"Promediamos las mediciones de parlante y globo."* | *"Mantuvimos **parlante y globo separados** porque la directividad del parlante infla D50 y C80 frente a una fuente omnidireccional."* | Mezclar dos fuentes con distinta directividad invalida el análisis. |
| *"Comprobamos que hay un eco flotante en la pared trasera."* | *"En terreno se percibió persistencia aguda; el análisis confirmó mayor peso de energía tardía arriba, pero no un único eco simple en el muro trasero."* | El retorno simple del muro trasero queda obstruido por las gradas; ser exacto evita contradicciones. |
| *"La solución garantiza que toda la platea alta quedará perfecta."* | *"Este tipo de solución demuestra en modelo una **mejora parcial y localizada** que equilibra claridad y musicalidad, respetando las zonas inferiores."* | La honestidad técnica frente a compromisos reales siempre genera mucha más credibilidad. |
| *"Subió un 10 % el D50."* (cuando pasó de 40 % a 50 %) | *"Aumentó **10 puntos porcentuales** el D50."* | Evita ambigüedad entre aumento relativo y diferencia absoluta en porcentaje. |

---

## 3. Banco de preguntas frecuentes (y difíciles) en una defensa

### P1. "¿Por qué no simplemente pusieron paneles absorbentes en toda la platea alta para quitar la reverberación y listo?"
**Respuesta:** Porque el Aula Magna tiene vocación principalmente musical/orquestal, y su tiempo de reverberación (1,6–1,8 s) ya es adecuado para ese uso. Además, en nuestras simulaciones probamos absorción aislada en la pared trasera y vimos el problema concreto: para lograr una mejora importante de D50 solo absorbiendo, hay que quitar tanta cola tardía que el **C80 sube por encima de +2 dB**, secando el carácter musical de la sala. El problema arriba no es exceso de reverberación global, sino falta de energía temprana.

### P2. "¿Por qué midieron con globos si ya tenían un parlante y un software profesional?"
**Respuesta:** Porque la norma ISO 3382-1 pide una fuente omnidireccional (como un dodecaedro), y un parlante convencional es direccional: apunta más energía de frente que hacia los lados o el techo. Usamos el parlante por su excelente relación señal/ruido en todas las frecuencias, y los globos como **fuente de contraste cuasi-omnidireccional**. Gracias a eso pudimos medir el sesgo real del parlante: casi no altera el T30 (+3,7 %), pero sube C80 en unos 3 dB y D50 en unos 20 puntos promedio respecto del globo.

### P3. "Si solo midieron 2 puntos en la platea alta (P8 y P9), ¿cómo saben qué pasa en el resto de las butacas de arriba?"
**Respuesta:** Esa fue precisamente una de las limitaciones que identificamos en la campaña en terreno: P8 y P9 solo cubren el primer bloque de la platea alta. Por eso, al construir el modelo 3D en I-Simpa, agregamos **12 receptores virtuales** distribuidos en las distintas franjas de la platea alta. Eso nos permitió descubrir que soluciones que se veían bien en P8 y P9 podían dejar zonas intermedias sin mejorar, y nos obligó a evaluar **cobertura espacial** y no solo dos puntos.

### P4. "¿Por qué la difusión (como paneles QRD) no resolvió el problema por sí sola?"
**Respuesta:** Porque la difusión reparte la energía de un rebote en varias direcciones, pero **no acorta el camino ni hace que el sonido llegue antes de 50 ms**. En nuestras simulaciones, aumentar la dispersión en el muro trasero apenas movió el D50 (~+0,5 puntos, inaudible), y hacerlo en muros laterales más adelantados incluso **empeoró el D50** porque dispersó reflexiones tempranas que estaban ayudando a la platea alta. La difusión sigue siendo útil para objetivos puntuales (como suavizar reflejos agudos muy concentrados), pero no como mecanismo principal para subir D50.

### P5. "¿Cómo es posible que poner superficies reflectoras (duras) mejore la claridad en vez de crear más eco?"
**Respuesta:** Todo depende de **cuándo** llega el rebote. Si un rebote llega muy tarde (después de 80 ms), se siente como cola o eco; pero si orientamos un reflector para que el sonido llegue dentro de los **primeros 50 milisegundos** (idealmente pocos milisegundos después del directo), el oído humano **fusiona** ese rebote con el sonido directo. El resultado es más volumen percibido, más cercanía y mayor definición (D50), sin generar eco y sin quitarle reverberación al teatro.

### P6. "¿Qué pasa cuando el teatro está lleno de público? ¿Sus mediciones sirven igual?"
**Respuesta:** Las mediciones en sala vacía son el punto de partida estándar de la norma ISO 3382-1 porque son repetibles y controladas. Sabemos que con público (por ejemplo al 80 % de ocupación) habrá absorción adicional aportada por las personas, especialmente en medios y agudos, lo que bajará levemente la reverberación. Por eso mismo nuestra estrategia evita sobrecargar la sala de material absorbente y prioriza reflectores: así protegemos la musicalidad también cuando la sala está llena. Estimar y validar el escenario ocupado es uno de los pasos declarados para una etapa siguiente.

### P7. "¿Esta propuesta acústica reemplaza al sistema de parlantes (*line array*) del teatro?"
**Respuesta:** No, son dos cosas complementarias e independientes. El acondicionamiento físico que proponemos está pensado para que el teatro funcione bien en **conciertos acústicos sin amplificación** (como una orquesta). Para actos hablados, conferencias o eventos amplificados, sigue siendo clave el **refuerzo sonoro por zonas** —especialmente altavoces de apoyo bajo el balcón y una correcta cobertura hacia la platea alta—, porque el refuerzo y la acústica pasiva resuelven necesidades distintas.

### P8. "Mencionaron que en terreno se escuchó persistencia en agudos (*flutter echo*). ¿Quedó demostrado y resuelto?"
**Respuesta:** Se mantuvo como un antecedente importante de terreno, pero al analizar la periodicidad en las grabaciones (2, 4 y 8 kHz) no apareció un único eco repetitivo simple ni una sola pared causante en todos los puntos. Por eso el proyecto optó por ser riguroso: enfocó la comparación cuantitativa en **D50, C80, T30 y distribución temporal de energía**, y realizó además ensayos específicos en agudos (4 y 8 kHz) para revisar concentraciones tempranas, sin afirmar falsamente que una simulación energética demuestre por sí sola la desaparición total de un *flutter* perceptual.

### P9. "¿Qué tan confiable es el modelo 3D? ¿Los resultados del simulador se cumplen igual en la realidad?"
**Respuesta:** El simulador (I-Simpa/SPPS) es una excelente herramienta **comparativa** para evaluar si un tipo de intervención mueve la sala en la dirección correcta bajo reglas iguales, pero no es un clon exacto del edificio real. Tiene simplificaciones conocidas: geometría sin ornamentación fina, fuentes omnidireccionales, absorción efectiva calibrada (no ensayos de laboratorio de cada muro) y método energético sin ondas completas en graves. Por eso hablamos de una **demostración predictiva y conceptual**, no de una garantía centimétrica post-obra.

### P10. "¿Qué faltaría para pasar de este estudio a instalar algo físicamente en el Aula Magna?"
**Respuesta:** Haría falta una etapa de **ingeniería de detalle**: hacer un levantamiento geométrico exacto del cielo, luces y *line array* para verificar visuales y colisiones; completar mediciones pendientes como el ruido de fondo calibrado ($L_{eqA}$) y evaluar ocupación; seleccionar productos reales con ensayos acústicos certificados por banda y normativa contra incendios; calcular fijaciones estructurales seguras sobre público; y finalmente medir el teatro después de instalar para verificar y ajustar en terreno.

---

## 4. Checklist final antes de subir a exponer

- [ ] ¿Tengo clara la diferencia entre **T30** (cuánto dura), **D50** (qué % llega en 0–50 ms) y **C80** (balance 0–80 ms vs. >80 ms)?
- [ ] ¿Sé explicar en una frase por qué medimos con **parlante y globo** y por qué **no se mezclan**?
- [ ] ¿Sé explicar por qué la **platea alta** suena más lejana (falta de energía temprana, no una reverberación aparte)?
- [ ] ¿Recuerdo qué aprendimos de cada prueba (**difusión sola**, **absorción sola**, **reflectores**, **enfoque mixto**)?
- [ ] ¿Puedo explicar el **tipo de solución propuesta** (mixta y localizada: reflectores orientados + absorción moderada puntual) y **por qué funciona**, sin enredarme en medidas constructivas definitivas?
- [ ] ¿Tengo presentes las **consideraciones reales** (sala vacía vs. ocupada, visuales/luces/seguridad y límites del modelo 3D)?
