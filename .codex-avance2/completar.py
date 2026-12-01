from pathlib import Path
from copy import deepcopy
import csv,json,statistics,hashlib
from docx import Document
from docx.shared import Inches,Pt,RGBColor
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from PIL import Image
import pypdfium2

ROOT=Path.cwd(); TMP=ROOT/'.codex-avance2'; TMP.mkdir(exist_ok=True)
SRC=Path(r'C:\Users\arias\Downloads\Instrucciones_Avance_2_PT_2026V1.docx')
OUT=ROOT/'informes'/'Avance_2_PT_Aula_Magna_para_completar.docx'
d=Document(SRC); ps=list(d.paragraphs); ts=list(d.tables)
rows=list(csv.DictReader((ROOT/'datos/predicciones/02_rew.csv').open(encoding='utf-8-sig')))
rows=[r for r in rows if r['metodo_id']=='3' and r['toma_descartada']=='0']
def vals(s,f,k):
 return [float(r[k]) for r in rows if r['tipo_fuente_id']==str(s) and int(float(r['frecuencia_hz']))==f and r[k] and (k!='t20_s' or float(r[k])>0)]
def avg(s,f,k): return statistics.mean(vals(s,f,k))
def fmt(v,n=3): return f'{v:.{n}f}'.replace('.',',')
def metric(s,k,fs): return statistics.mean(avg(s,f,k) for f in fs)
rt={s:metric(s,'t20_s',[500,1000]) for s in [1,2]}
c={s:metric(s,'c50_db',[500,1000,2000]) for s in [1,2]}
df={s:metric(s,'d50_pct',[500,1000]) for s in [1,2]}
def setp(i,text):
 p=ps[i]; p.clear(); p.add_run(text)
def cell(t,r,c,text): ts[t].cell(r,c).text=text
def after(i,text):
 p=d.add_paragraph(text); ps[i]._p.addnext(p._p); return p
def table_after(i,headers,data):
 t=d.add_table(rows=1,cols=len(headers)); t.style='Table Grid'
 for c,h in zip(t.rows[0].cells,headers): c.text=h
 for row in data:
  for cc,v in zip(t.add_row().cells,row): cc.text=str(v)
 ps[i]._p.addnext(t._tbl)
 return t

contract={'reference':str(SRC),'sha256':hashlib.sha256(SRC.read_bytes()).hexdigest(),'page_system':'Letter 8.5 x 11 inches, source section and margins preserved','content':'Fill original numbered sections 1–8 and tables 0–15; replace assignment prompts with report prose; remove example drawings and empty spacing paragraphs; add measured octave table and traceability appendix. Preserve header, footer and original page geometry.','unknown':'Literal Rellenar in every missing datum. Isolation marked No aplica with scope justification.','deviations':'Source examples removed as required by source. Empty padding removed to accommodate report content. Tables may expand; headings use source Heading 2.','render':'Packaged renderer failed because soffice.exe unavailable; Word COM unavailable. Visual verification unresolved.'}
(TMP/'artifact.md').write_text(json.dumps(contract,ensure_ascii=False,indent=2),encoding='utf-8')

# Fill every originally empty table cell, including merged cells only once.
for t in ts:
 seen=set()
 for row in t.rows:
  for cc in row.cells:
   if cc._tc in seen: continue
   seen.add(cc._tc)
   if not cc.text.strip(): cc.text='Rellenar'
setp(0,'Avance 2 Portafolio de Título')
ps[0].style='Title'
setp(1,'Evaluación acústica del Teatro Aula Magna de la Universidad Técnica Federico Santa María')
setp(2,'Autor: Martín Arias. Docente: Cristián Cárdenas Tudela. Grupo: Rellenar. Sección: Rellenar.')
setp(3,'Se estudian la reverberación, la claridad del habla, la definición y el ruido de fondo interior del teatro. Las campañas con barrido y globos se presentan por separado. Los resultados de campo y las estimaciones geométricas se identifican según su procedencia.')
cell(0,1,0,'Martín Arias');cell(0,1,1,'Rellenar')
# Unconfirmed additional members remain explicitly unfilled.
setp(6,'Determinar el nivel de ruido de fondo LeqA al interior del teatro y compararlo con una referencia apropiada para su uso.')
setp(7,'Determinar T20, RT mid, C50 y D50 a partir de las respuestas al impulso, entre 125 y 4.000 Hz, y evaluar su variación por fuente y ubicación. La campaña comprende nueve posiciones receptoras y dos posiciones de fuente, equivalentes a 18 combinaciones por metodología.')
setp(8,'Evaluar la pertinencia del aislamiento entre recintos para el alcance del proyecto. Este estudio se concentra en el comportamiento acústico interior del Aula Magna y no incorpora un par emisor–receptor para medir aislamiento.')
cell(1,0,1,'Teatro Aula Magna de la USM');cell(1,0,2,'Valparaíso')
setp(16,'Planta del punto de ruido de fondo y distancias a los dos muros más cercanos: Rellenar. Coordenadas P(X,Y), en metros: Rellenar.')
setp(22,'2.3 Registro fotográfico del sonómetro en el punto de medición: Rellenar.')
setp(24,'Valor de referencia de ruido de fondo para el uso del teatro y justificación de su selección: Rellenar.')
setp(26,'Enlace de la referencia: Rellenar.')
setp(31,'Rellenar')
cell(4,0,1,'Teatro Aula Magna de la Universidad Técnica Federico Santa María')
cell(4,1,1,'Barrido: 15 de septiembre de 2026, según encabezados REW. Globos: Rellenar fecha de terreno; los exportes están fechados el 21 de septiembre de 2026.')
cell(4,3,0,'Condiciones de medición');cell(4,3,1,'Sala sin público: Rellenar confirmación. Estado de puertas y ventanas: Rellenar.')
for r in [7,8,9,10]: cell(4,r,1,'Rellenar')
cell(4,7,1,'23,33 m de ancho máximo del modelo revisado; verificación en terreno: Rellenar.')
cell(4,8,1,'40,25 m de longitud del modelo revisado; verificación en terreno: Rellenar.')
cell(4,9,1,'Cota máxima del modelo +13,32 m; altura interior variable. Alturas locales confirmadas: Rellenar.')
cell(4,10,1,'Aproximadamente 9.544 m³ en la envolvente nativa utilizada en los últimos estudios. Volumen definitivo para el cálculo de ocupación: Rellenar.')
setp(53,'3.2 Equipamiento utilizado')
equip=['Altavoz Behringer B115W, utilizado con barrido senoidal, según lo informado por el autor.','Globos utilizados como fuente impulsiva. Tamaño y procedimiento de inflado: Rellenar.','Micrófono de medición: marca, modelo y número de serie: Rellenar.','Interfaz de audio: SSL. Modelo, número de serie y ajustes: Rellenar.','Software Room EQ Wizard REW V5.31.3, identificado en los exportes.','Barrido logarítmico de 256k, una pasada y muestreo a 48 kHz, según la configuración documentada.','Soporte de micrófono y altura respecto del piso local: Rellenar.','Calibrador acústico, calibración y verificación antes/después: Rellenar.','Computador y accesorios de conexión: Rellenar.']
for r,x in enumerate(equip,1): cell(6,r,0,x)
setp(55,'3.3 Modelo geométrico del recinto')
setp(56,'El modelo se elaboró a partir de planos y fotografías, con escenario, platea, balcón, pilares y cielos escalonados. El docente indicó por correo que su finalidad es establecer el volumen y que un esquema más elaborado es admisible. Las dimensiones y el volumen son estimaciones geométricas, no un levantamiento exacto.')
setp(57,'Modelo del estado base sin tratamiento nuevo. En esta vista se omiten cielos y un muro lateral para mostrar el interior. Ancho máximo del modelo revisado: 23,33 m; largo: 40,25 m; cota superior: +13,32 m. Visor: https://shipi1.github.io/aula-magna-acustica/modelo-3d/visor.html')
im=Image.open(ROOT/'prediccion/estudio-difusion/comparacion-sala-propuesta/modelos-3D-comparados.png')
im.crop((0,150,im.width//2,1200)).save(TMP/'modelo-base.png')
after(57,'').add_run().add_picture(str(TMP/'modelo-base.png'),width=Inches(6))
setp(58,'La revisión v2.2 registra 9.550,48 m³; la envolvente nativa de los estudios posteriores registra aproximadamente 9.543,734 m³. Se debe fijar una única geometría y alcance para el cálculo de ocupación. La estimación histórica de 8.000 m³ no se utiliza como volumen confirmado.')
setp(67,'Distribución de fuentes y receptores')
setp(69,'Las fuentes se identifican como F1 y F2 y los receptores como P1 a P9. P1, P2, P4 y P7 corresponden a platea baja abierta; P3, P5 y P6 a bajo balcón; P8 y P9 a platea alta. Las coordenadas trazadas sobre el plano son aproximadas y las alturas locales deben confirmarse.')
pdf=pypdfium2.PdfDocument(str(ROOT/'datos/Aula Magna Marcado.pdf'))
im=pdf[0].render(scale=0.9).to_pil();im.crop((0,0,im.width,int(im.height*.61))).save(TMP/'plantas-medicion.png')
after(69,'').add_run().add_picture(str(TMP/'plantas-medicion.png'),width=Inches(6))
after(58,'En la revisión v2.2 se distinguen superficies equivalentes de butacas (662,74 m²), pasillos de alfombra (153,68 m²), madera expuesta (208,09 m²) y cortinas de fondo (78,00 m²). Son áreas del modelo y no sustituyen el inventario físico por material de la ficha. Áreas de muros, puertas y ventanas verificadas: Rellenar.')
setp(74,'Fotografía de medición con fuente, micrófono e integrante del grupo: Rellenar.')
setp(94,'Resultados de T20 por octava')
table_after(94,['Frecuencia Hz','Barrido T20 s','n','Globo T20 s','n'],[[f,fmt(avg(1,f,'t20_s')),len(vals(1,f,'t20_s')),fmt(avg(2,f,'t20_s')),len(vals(2,f,'t20_s'))] for f in [125,250,500,1000,2000,4000]])
setp(97,'Procedimiento de cálculo y control de registros')
setp(98,'Los resultados se calculan desde las octavas filtradas de los WAV, identificadas como método 3 en 02_rew.csv. Se promedian aritméticamente los valores válidos por banda y campaña. RT mid es la media de T20 a 500 y 1.000 Hz. Estos tiempos ya están extrapolados a una caída de 60 dB. No se usa el promedio de tercios como sustituto del filtrado por octava.')
after(98,'El barrido aporta 18 combinaciones utilizables. En globos se excluyen F1–P3 y F2–P6 por duplicación de audio con F1–P2 y F2–P4, respectivamente, quedando 16 registros. La identidad espacial de cada par duplicado requiere contrastar las notas de campo. La pauta menciona 12 puntos; la aceptación de nueve receptores y 18 combinaciones debe confirmarse: Rellenar.')
setp(99,'Valor recomendado de RT mid y enlace de respaldo: Rellenar.')
setp(103,f'Resultado obtenido por barrido: RT mid = {fmt(rt[1])} s. Resultado por globos: RT mid = {fmt(rt[2])} s.')
cell(7,1,2,fmt(avg(1,500,'t20_s')));cell(7,2,2,fmt(avg(1,1000,'t20_s')));cell(7,3,2,fmt(rt[1]))
for r in range(4):
 cell(7,r,0,'Barrido' if r==0 else '');cell(7,r,3,'')
for cc in ts[8].rows[0].cells: cc.text=''
cell(9,1,0,fmt(rt[1]));cell(9,1,1,'Rellenar')
setp(107,'Los promedios de RT mid describen la persistencia del decaimiento en frecuencias medias. Su diagnóstico para el teatro requiere seleccionar un intervalo recomendado según volumen y uso y confirmar las condiciones de sala vacía. Comparación y diagnóstico: Rellenar.')
setp(110,'4. Claridad del habla C50')
setp(111,'Valor recomendado, criterio de promedio y enlace de respaldo: Rellenar.')
setp(116,'4.1 Resultado obtenido')
after(116,f'Siguiendo la definición operativa documentada en el proyecto, se promedian las octavas de 500, 1.000 y 2.000 Hz y las combinaciones aceptadas. C50 Speech Average por barrido: {fmt(c[1],2)} dB; por globos: {fmt(c[2],2)} dB. Confirmación del criterio solicitado por el docente: Rellenar.')
cell(10,1,0,f'Barrido: {fmt(c[1],2)} dB\nGlobos: {fmt(c[2],2)} dB');cell(10,1,1,'Rellenar')
setp(119,'C50 compara la energía recibida hasta 50 ms con la posterior, en decibeles. Las diferencias entre campañas impiden considerarlas intercambiables para la claridad. La directividad de la fuente y el reparto de reflexiones influyen en este indicador. Comparación con la referencia y evaluación de comprensión verbal: Rellenar.')
setp(132,'5. Definición D50')
setp(134,'Valor recomendado, criterio de promedio y enlace de respaldo: Rellenar.')
cell(11,1,0,f'Barrido: {fmt(df[1],2)} %\nGlobos: {fmt(df[2],2)} %');cell(11,1,1,'Rellenar')
setp(142,'El promedio operativo del proyecto utiliza 500 y 1.000 Hz. D50 expresa la fracción de energía recibida en los primeros 50 ms respecto del total. Una media espacial no garantiza un desempeño uniforme y debe complementarse con los resultados por posición. Referencia para el uso del teatro y diagnóstico: Rellenar.')
setp(152,'6. Modelamiento del recinto con 80 por ciento de ocupación')
setp(153,'Aforo confirmado, número de personas al 80 %, superficies por material y coeficientes de absorción a 500 y 1.000 Hz con sus enlaces: Rellenar.')
setp(155,'Para el cálculo se utilizará una geometría única y se distinguirá la absorción de butacas vacías y ocupadas. Los coeficientes efectivos ajustados del modelo predictivo no identifican por sí solos los materiales reales.')
setp(157,'RT mid con 80 % de ocupación, puertas y ventanas cerradas: Rellenar. Cálculo trazable en Excel y comparación con la referencia: Rellenar.')
cell(12,1,0,'Rellenar');cell(12,1,1,'Rellenar')
just='No aplica al alcance de este avance. Se caracteriza un único teatro y no se definió un recinto emisor, uno receptor ni un elemento separador para evaluar aislamiento entre recintos.'
setp(162,just)
for tno in [13,14,15]:
 for row in ts[tno].rows[1:]:
  for cc in row.cells[1:] if tno!=15 else row.cells[1:]: cc.text='No aplica'
cell(13,1,1,'Teatro Aula Magna; evaluación acústica interior, sin par emisor–receptor.')
setp(166,'No aplica. No se realizó un esquema de aislamiento entre dos recintos.')
setp(179,'7.3 Procedimiento de medición');setp(180,'')
setp(181,'No aplica. No se midieron L1, L2 ni la superficie de un elemento separador para este estudio.')
setp(183,'No aplica. No se calculan D, DnT ni R’ a partir de las respuestas al impulso del teatro.')
setp(187,'No aplica. No se determina R’w para este alcance.')
setp(190,'Enlace de referencia de aislamiento: No aplica.')
setp(193,just+' La medición interior de ruido de fondo se mantiene como requisito independiente.')
setp(196,f'Los resultados de barrido permiten caracterizar el decaimiento del recinto con RT mid de {fmt(rt[1])} s. Los globos entregan {fmt(rt[2])} s con el conjunto aceptado. La evaluación global de adecuación requiere completar el ruido de fondo y seleccionar referencias apropiadas para el uso del teatro.')
setp(197,'La geometría con platea abierta, zonas bajo balcón y platea alta exige revisar el comportamiento por sector. El modelo reproduce estos elementos de forma aproximada. La relación cuantitativa entre materialidad y comportamiento requiere confirmar materiales, áreas y coeficientes: Rellenar.')
setp(198,f'La claridad y la definición difieren entre campañas: C50 medio de {fmt(c[1],2)} y {fmt(c[2],2)} dB; D50 medio de {fmt(df[1],2)} y {fmt(df[2],2)} %, para barrido y globos, respectivamente. Estos promedios no equivalen a una medición directa de inteligibilidad ni permiten afirmar que todas las ubicaciones presentan igual comprensión verbal.')
setp(199,'Las principales limitaciones son la falta de LeqA interior documentado, la identificación incompleta del instrumental y las condiciones de campo, los duplicados de globos y la incertidumbre geométrica. Los valores de 18 °C y 57 % de humedad usados en el procesamiento son supuestos y no mediciones ambientales.')
setp(200,'Se recomienda completar el registro de ruido de fondo, verificar las notas de campo y el montaje, mantener separados los métodos de excitación y revisar los resultados por zona antes de definir una intervención. Los estudios predictivos de reflectores y absorción disponibles son complementarios y no sustituyen estas verificaciones.')
setp(201,'Conclusión final frente a los valores recomendados y al cálculo con 80 % de ocupación: Rellenar.')

# Remove examples, obsolete instructions and empty padding, retaining source section geometry.
remove=[59,73,75,100,101,102,112,113,114,135,137,138,156,167]
for i in remove: ps[i]._p.getparent().remove(ps[i]._p)
for p in list(d.paragraphs):
 if not p.text.strip() and not p._p.xpath('.//w:drawing') and not p._p.xpath('.//w:sectPr'):
  p._p.getparent().remove(p._p)
for i in [5,13,45,110,132,152,160,195]:
 ps[i].style='Heading 2'
for st in ['Title','Heading 1','Heading 2','Heading 3']:
 d.styles[st].font.color.rgb=RGBColor(0,0,0)
# Annex of calculated band results and traceability, with inherited table style.
d.add_heading('Anexo de resultados y trazabilidad',level=2)
d.add_paragraph('Promedios por banda calculados a partir de los registros de campo aceptados. Los promedios se mantienen separados por campaña; n puede variar según la disponibilidad de cada parámetro.')
tt=d.add_table(rows=1,cols=5);tt.style='Table Grid'
for cc,x in zip(tt.rows[0].cells,['Banda Hz','C50 barrido dB','C50 globos dB','D50 barrido %','D50 globos %']):cc.text=x
for f in [125,250,500,1000,2000,4000]:
 for cc,x in zip(tt.add_row().cells,[str(f),fmt(avg(1,f,'c50_db'),2),fmt(avg(2,f,'c50_db'),2),fmt(avg(1,f,'d50_pct'),2),fmt(avg(2,f,'d50_pct'),2)]):cc.text=x
d.add_paragraph('Fuentes internas: datos/predicciones/02_rew.csv, filas con metodo_id = 3 y toma_descartada = 0; analisis/sala.py y analisis/README.md para las posiciones y exclusiones; modelo-3d/validacion.json y el apartado 3.2 de informes/AVANCES-Y-ESTADO-DEL-ESTUDIO-ACUSTICO.md para la geometría. Los exportes originales REW y los archivos .mdat se conservan en datos/.')
d.add_paragraph('Antecedentes aportados por el autor: altavoz Behringer B115W, dos posiciones de fuente y nueve de receptor; respuesta del docente que admite globos o sweep y aclara la finalidad volumétrica del modelo. Instrumental y condiciones pendientes se indican en sus fichas.')
d.add_paragraph('Los valores recomendados y las referencias externas de cumplimiento están pendientes. Rellenar.')
# Keep tables readable without fixed row heights, repeat header and prevent rows splitting.
for t in d.tables:
 for ri,row in enumerate(t.rows):
  trpr=row._tr.get_or_add_trPr()
  e=OxmlElement('w:cantSplit');trpr.append(e)
  if ri==0:
   e=OxmlElement('w:tblHeader');trpr.append(e)
  for cc in row.cells:
   for p in cc.paragraphs:
    p.paragraph_format.space_after=Pt(4)
    for run in p.runs:run.font.size=Pt(10)
d.core_properties.author='Martín Arias';d.core_properties.title='Avance 2 Evaluación acústica del Teatro Aula Magna'
d.save(OUT)
(TMP/'calculos.json').write_text(json.dumps({'rtmid':rt,'c50':c,'d50':df},indent=2),encoding='utf-8')
print(OUT);print(json.dumps({'rtmid':rt,'c50':c,'d50':df},indent=2))
