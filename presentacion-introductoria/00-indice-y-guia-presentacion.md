# Presentación Introductoria — Proyecto Acústico Teatro Aula Magna UTFSM

Bienvenido/a a la documentación introductoria del proyecto de **estudio y acondicionamiento acústico del Teatro Aula Magna de la Universidad Técnica Federico Santa María (UTFSM)**.

Esta carpeta fue diseñada especialmente para **personas que no participaron en el desarrollo técnico del proyecto**, pero que necesitan **comprenderlo en su totalidad de forma clara y ordenada** para poder **presentarlo y defenderlo frente a un público o comisión evaluadora** en el futuro.

---

## ¿De qué trata este proyecto en una frase?

> Evaluamos cómo se comporta el sonido dentro del Teatro Aula Magna de la UTFSM —mediante mediciones reales en el recinto y un modelo computacional en 3D— para entender por qué en la **platea alta** el sonido se percibe más lejano y difuso, y explorar qué **tipo de intervención acústica localizada** podría mejorar esa zona sin arruinar la reverberación musical que caracteriza al teatro.

---

## Contexto general rápido

- **Recinto estudiado:** Teatro Aula Magna de la UTFSM (sala de gran volumen, aproximadamente 9.500 m³ en el modelo completo, pensada principalmente para **música orquestal y conciertos**, pero que también alberga **actos, presentaciones y eventos con palabra o amplificación**).
- **Tres zonas de público muy distintas:**
  1. **Platea baja (piso abierto):** frente directo al escenario, con buena llegada del sonido.
  2. **Bajo balcón:** debajo del voladizo superior, con menos volumen de aire encima y otra dinámica de reflexiones.
  3. **Platea alta (nivel elevado):** más lejos y por encima del escenario; es el foco principal del estudio de acondicionamiento.
- **Punto de partida:** Al medir la sala y escucharla en terreno, se notó que en la platea alta el sonido se sentía más lejano, con menor definición y con cierta persistencia de agudos.
- **Principio rector del proyecto:** **No queremos "matar" la sala.** Un teatro musical necesita reverberación (calidez y envolvimiento). Por eso el desafío nunca fue tapizar el teatro con espuma absorbente, sino buscar una mejora **localizada y equilibrada**.

---

## Mapa de documentos (orden de lectura recomendado)

Cada archivo corresponde a un bloque temático de la presentación. Están escritos en lenguaje progresivo: parten desde cero y construyen el criterio técnico paso a paso.

| Nº | Archivo | Tema que cubre | Objetivo para el expositor |
|---:|---|---|---|
| 01 | [01-introduccion-a-la-acustica.md](01-introduccion-a-la-acustica.md) | **Introducción a la Acústica** | Explicar qué hace el sonido dentro de una sala (directo, reflexiones, cola, absorción, reflexión y difusión) sin tecnicismos innecesarios. |
| 02 | [02-parametros-acusticos-t30-d50-c80.md](02-parametros-acusticos-t30-d50-c80.md) | **Qué es el T30, D50 y C80** | Traducir los tres indicadores centrales del proyecto a lo que realmente percibe el oído humano y mostrar cómo se relacionan entre sí. |
| 03 | [03-que-necesitamos-medir.md](03-que-necesitamos-medir.md) | **Qué necesitamos medir** | Justificar qué información hace falta levantar en un teatro para diagnosticarlo (respuesta al impulso, zonas, bandas de frecuencia y condiciones). |
| 04 | [04-como-lo-medimos.md](04-como-lo-medimos.md) | **Cómo lo medimos** | Contar cómo se hizo la campaña en terreno (equipos, parlante vs. globo, puntos F1/F2 y P1–P9) y cómo esos datos alimentaron el modelo 3D y la simulación. |
| 05 | [05-problemas-detectados.md](05-problemas-detectados.md) | **De qué problemas nos dimos cuenta** | Separar con claridad los **problemas acústicos de la sala** de los **desafíos y limitaciones técnicas** descubiertos al medir y analizar los datos. |
| 06 | [06-soluciones-probadas.md](06-soluciones-probadas.md) | **Soluciones probadas** | Mostrar el camino de pruebas en simulación (difusión, absorción aislada, reflectores y combinaciones) y el aprendizaje clave de cada intento. |
| 07 | [07-solucion-propuesta.md](07-solucion-propuesta.md) | **Solución propuesta (en palabras simples)** | Explicar el **tipo de solución** planteada (sin entrar en planos ni medidas finales exactas) y **por qué físicamente tiene sentido** que funcione. |
| 08 | [08-consideraciones-extras-del-proyecto.md](08-consideraciones-extras-del-proyecto.md) | **Consideraciones extras del proyecto** | Tener presentes los detalles prácticos, arquitectónicos, metodológicos y límites del modelo que dan rigor y honestidad al proyecto. |
| 09 | [09-guia-para-presentar-y-defender.md](09-guia-para-presentar-y-defender.md) | **Guía para presentar y defender** | Herramienta práctica con el relato en 2 minutos, errores que evitar al hablar y respuestas preparadas a preguntas típicas de un jurado o público. |

---

## Cómo usar esta carpeta para armar una exposición

1. **Primera lectura completa (30–40 min):** Lee los documentos del `01` al `08` en orden. Al final tendrás la película completa sin necesidad de abrir gráficos complejos ni código.
2. **Estructura de exposición sugerida (15–20 min):**
   - **Apertura y contexto (3 min):** Bloques `01` y `02` — poner a toda la audiencia en el mismo idioma.
   - **Diagnóstico y trabajo en terreno (5 min):** Bloques `03`, `04` y `05` — qué se midió, cómo se midió y qué problemas se descubrieron.
   - **Búsqueda y propuesta conceptual (6 min):** Bloques `06` y `07` — qué se probó, qué no bastó y por qué el tipo de solución elegida tiene lógica física.
   - **Cierre responsable y alcance (3 min):** Bloque `08` — consideraciones reales del teatro y límites del estudio.
3. **Preparación para preguntas (15 min):** Estudia el documento `09` antes de exponer. En una defensa acústica, la clave no es memorizar decenas de decimales, sino **entender la lógica física** y **ser transparente sobre lo que el estudio demuestra y lo que no**.
