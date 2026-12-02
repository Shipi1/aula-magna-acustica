# 8. Consideraciones extras del proyecto (detalles clave a tener en cuenta)

> **Objetivo de este bloque:** Reunir todos los detalles prácticos, arquitectónicos, metodológicos y de alcance que **no se ven en un gráfico simple**, pero que cualquier persona que presente o defienda el proyecto necesita conocer para hablar con precisión y honestidad técnica.

---

## 1. Sala vacía vs. sala con público (ocupación)

- Todas las mediciones en terreno y las simulaciones del estudio se realizaron en **condición de sala vacía** (sin público en las butacas).
- En un concierto o acto real (por ejemplo, con **~80 % de ocupación**), las personas y su vestimenta absorben sonido —especialmente en frecuencias medias y agudas—. Eso hace que la reverberación real con público sea **algo menor** que en sala vacía.
- **Por qué importa tenerlo presente:** es una razón adicional para **no exagerar con la absorción** en el diseño. Si secamos demasiado una sala cuando está vacía, cuando se llene de público podría sonar apagada y sin vida para música orquestal.

---

## 2. Restricciones físicas y arquitectónicas del Teatro Aula Magna

Que un panel "quepa" en un modelo 3D simplificado **no significa** que se pueda colgar mañana mismo sin revisar el edificio real. Cualquier paso hacia un diseño constructivo deberá contrastar:

| Factor real del recinto | Qué debemos cuidar |
|---|---|
| **Visuales del público** | Ningún panel suspendido puede bloquear la vista al escenario desde la platea alta ni desde la platea baja. |
| **Iluminación y escenografía** | El cielo del teatro tiene puentes de luces, varas, focos y tramoya que no están completamente levantados en 3D; los paneles no pueden chocar con ellos ni generar sombras molestas sobre el escenario. |
| **Sistema de sonido (*line array*)** | Hay que verificar la posición y elevación real del arreglo de parlantes para que los reflectores no obstruyan su cobertura ni generen rebotes indeseados en eventos amplificados. |
| **Alturas libres y circulación** | Mantener holgura suficiente sobre butacas, pasillos y accesos, separando zonas donde realmente se sienta público de sectores de circulación. |
| **Seguridad estructural y normativa** | Elementos suspendidos sobre público requieren cálculo de anclajes, fijaciones certificadas y materiales con **reacción al fuego** acorde a un recinto de uso masivo. |
| **Estética y reversibilidad** | Conviene priorizar soluciones modulares, limpias y, en lo posible, ajustables o desmontables que respeten la arquitectura del teatro. |

---

## 3. Límites del modelo computacional (I-Simpa / SPPS)

Ser transparentes sobre qué puede y qué no puede hacer la simulación es una señal de madurez técnica:

1. **Es una simulación energética/geométrica, no ondulatoria completa:**
   - El motor SPPS sigue "partículas" de energía sonora. Funciona muy bien para estudiar tendencias en medios y agudos, pero **no modela en detalle** fenómenos ondulatorios complejos como la difracción exacta en los bordes de un panel, las interferencias de fase ni la vibración estructural de la tarima del escenario (posible escenario hueco).
   - En **frecuencias graves (63–125 Hz)**, donde las ondas miden varios metros, hay que interpretar los resultados sobre paneles finitos con especial cautela.
2. **Fuentes omnidireccionales idealizadas:**
   - En el simulador, F1 y F2 emiten energía igual en todas direcciones. No reproducen la directividad real de una orquesta distribuida sobre el escenario, del parlante usado en el barrido ni del *line array* del teatro.
3. **Materiales "efectivos" calibrados ≠ ensayos de laboratorio:**
   - Para que el modelo base se pareciera a las mediciones del teatro, se ajustó una absorción *efectiva* en los muros. Eso **no equivale** a haber ensayado en laboratorio el hormigón, la madera o las cortinas del Aula Magna; esos coeficientes compensan también pérdidas geométricas no detalladas.
   - Al pasar a productos comerciales reales, se deben usar **fichas ensayadas** (considerando espesor, revestimiento y cámara de aire real de montaje).
4. **Bandas con distinta confianza de calibración:**
   - La base calibrada coincide mejor en frecuencias medias-altas (especialmente 1–4 kHz), mientras que en **250 Hz** persistió una discrepancia en claridad (C80) que no se oculta y en los extremos (63 y 8.000 Hz) se trabajaron extrapolaciones documentadas.
5. **Alcance espacial del estudio:**
   - Al analizar toda la platea alta, se decidió priorizar el **frente y la franja media** sobre butacas (conservando las últimas filas y los pasillos de madera como controles visibles). Asimismo, los resultados muestran una **mejora parcial y repartida**, no una uniformidad idéntica en el 100 % de las butacas (existen posiciones difíciles en la franja media que conservan déficit).

---

## 4. Detalles de precisión técnica en el lenguaje (para no cometer errores al hablar)

Estos cuatro puntos suelen ser fuente de confusión en exposiciones; tenerlos claros evita tropiezos frente a evaluadores:

- **Puntos porcentuales vs. porcentaje relativo (en D50):**
  - Pasar de D50 = 40 % a D50 = 50 % es un aumento de **+10 puntos porcentuales**, **no** "un aumento del 10 %". (Un 10 % relativo sobre 40 % sería apenas 44 %).
- **Predicción comparativa ≠ suma directa a la medición real:**
  - Si la simulación dice que una propuesta mejora `+5 puntos` de D50 respecto del modelo base, **no es válido** sumar simplemente `+5` al valor medido con el parlante y asegurar que el teatro real quedará exactamente en ese número. La simulación demuestra el **efecto relativo bajo sus hipótesis**.
- **Potencia de la fuente ($L_w$) ≠ Nivel escuchado en las butacas ($SPL$):**
  - En la simulación se configura una fuente de referencia de $L_w = 90\text{ dB}$ globales. Eso es potencia acústica emitida por la fuente (1 mW), **no** significa que al público le lleguen 90 dB SPL ni que cada banda tenga 90 dB. Y en un modelo lineal, subir o bajar la potencia global **no altera T30, D50 ni C80**.
- **Alcance de la campaña: acondicionamiento interior vs. ruido de fondo y aislamiento:**
  - Este proyecto caracterizó la **acústica interna de la sala** (reverberación, claridad y distribución temporal). No incluye mediciones calibradas de **ruido de fondo en dBA ($L_{eqA}$)** con sonómetro ni ensayos de **aislamiento acústico** hacia recintos vecinos; son evaluaciones independientes que no pueden deducirse desde las respuestas al impulso.

---

## 5. Qué faltaría para llevar este anteproyecto a una implementación real

Si la universidad decidiera avanzar desde este estudio exploratorio/predictivo hacia una obra física en el Teatro Aula Magna, los pasos lógicos serían:

1. **Levantamiento físico de detalle:** medir con precisión el cielo escalonado real, la infraestructura de iluminación, la ubicación exacta del *line array* y las zonas disponibles de montaje.
2. **Campaña complementaria de campo:** registrar ruido de fondo calibrado ($L_{eqA}$), temperatura/humedad reales en sala, conciliar la bitácora completa y modelar/evaluar la condición con público (~80 % de ocupación).
3. **Ingeniería de detalle acústica y constructiva:** elegir materiales/paneles reales con fichas certificadas por octava, validar la solución con el sistema de refuerzo sonoro real y verificar anclajes y seguridad.
4. **Verificación posterior a la instalación:** repetir mediciones de respuesta al impulso y pruebas de escucha subjetiva en el teatro real para confirmar y afinar el resultado.
