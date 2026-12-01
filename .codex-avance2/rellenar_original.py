from pathlib import Path
from zipfile import ZipFile
from lxml import etree as E
from copy import deepcopy
import csv,statistics,io,hashlib
from PIL import Image,ImageDraw,ImageFont,ImageOps

root=Path.cwd(); src=Path(r'C:\Users\arias\Downloads\Instrucciones_Avance_2_PT_2026V1.docx')
out=root/'informes/Avance_2_PT_Aula_Magna_formato_original.docx'
z=ZipFile(src); parts={n:z.read(n) for n in z.namelist()}
ns={'w':'http://schemas.openxmlformats.org/wordprocessingml/2006/main'}
W='{'+ns['w']+'}'
x=E.fromstring(parts['word/document.xml']);body=x.find('w:body',ns)
ps=body.findall('w:p',ns); tables=body.findall('w:tbl',ns)
def text(el,value):
 p=el if el.tag==W+'p' else el.find('w:p',ns)
 runs=p.findall('w:r',ns)
 run=runs[0] if runs else E.SubElement(p,W+'r')
 for r in runs:
  for child in list(r):
   if child.tag!=W+'rPr':r.remove(child)
 t=E.SubElement(run,W+'t');t.set('{http://www.w3.org/XML/1998/namespace}space','preserve');t.text=value
def cell(t,r,c,value):
 col=0
 for cc in tables[t].findall('w:tr',ns)[r].findall('w:tc',ns):
  sp=cc.find('w:tcPr/w:gridSpan',ns);span=int(sp.get(W+'val')) if sp is not None else 1
  if col<=c<col+span:text(cc,value);return
  col+=span
 raise IndexError((t,r,c))
def p(i,value):text(ps[i],value)
# Fill only actual blank data cells, leaving layout gutters and unused membership rows untouched.
for ti in [1,2,3,4,5,6,9,10,11,12,13,14,15]:
 for ri,row in enumerate(tables[ti].findall('w:tr',ns)):
  if ti==5 and ri==12:continue
  for cc in row.findall('w:tc',ns):
   if not ''.join(cc.itertext()).strip():text(cc,'Rellenar')
# itertext includes formatting whitespace in some cells; evaluate Word text explicitly.
for ti in [1,2,3,4,5,6,9,10,11,12,13,14,15]:
 for ri,row in enumerate(tables[ti].findall('w:tr',ns)):
  if ti==5 and ri==12:continue
  for cc in row.findall('w:tc',ns):
   if not ''.join(cc.xpath('.//w:t/text()',namespaces=ns)).strip():text(cc,'Rellenar')
cell(0,1,0,'Martín Arias');cell(0,1,1,'Rellenar')
cell(1,0,1,'Teatro Aula Magna, USM, Valparaíso')
cell(4,0,1,'Teatro Aula Magna de la Universidad Técnica Federico Santa María')
cell(4,1,1,'Barrido: 15/09/2026. Fecha de terreno con globos: Rellenar.')
cell(4,7,1,'23,33 (modelo; comprobación: Rellenar)')
cell(4,8,1,'40,25 (modelo; comprobación: Rellenar)')
cell(4,9,1,'Variable; cota máxima modelada +13,32 m. Altura local: Rellenar.')
cell(4,10,1,'Aprox. 9.544 según modelo nativo. Volumen definitivo: Rellenar.')
equip=['Altavoz Behringer B115W, barrido senoidal.','Globos. Tamaño: Rellenar.','Micrófono: marca, modelo y serie: Rellenar.','Interfaz SSL. Modelo y serie: Rellenar.','Room EQ Wizard V5.31.3.','Barrido de 256k, una pasada, 48 kHz.','Soporte y altura local del micrófono: Rellenar.','Calibrador y verificación de calibración: Rellenar.','Computador y accesorios: Rellenar.']
for i,v in enumerate(equip,1):cell(6,i,0,v)
rr=list(csv.DictReader((root/'datos/predicciones/02_rew.csv').open(encoding='utf-8-sig')))
rr=[r for r in rr if r['metodo_id']=='3' and r['toma_descartada']=='0']
def avg(s,f,k):return statistics.mean(float(r[k]) for r in rr if r['tipo_fuente_id']==str(s) and float(r['frecuencia_hz'])==f and r[k] and (k!='t20_s' or float(r[k])>0))
def fmt(n):return f'{n:.3f}'.replace('.',',')
def metric(s,k,fs):return statistics.mean(avg(s,f,k) for f in fs)
rt={s:metric(s,'t20_s',[500,1000]) for s in [1,2]}
c={s:metric(s,'c50_db',[500,1000,2000]) for s in [1,2]}
dd={s:metric(s,'d50_pct',[500,1000]) for s in [1,2]}
cell(7,2,2,fmt(avg(1,500,'t20_s')));cell(7,3,2,fmt(avg(1,1000,'t20_s')));cell(8,0,2,fmt(rt[1]))
cell(9,1,0,fmt(rt[1]));cell(9,1,1,'Rellenar')
cell(10,1,0,f'Barrido: {c[1]:.2f}\nGlobo: {c[2]:.2f}'.replace('.',','))
cell(11,1,0,f'Barrido: {dd[1]:.2f}\nGlobo: {dd[2]:.2f}'.replace('.',','))
p(17,'Rellenar')
p(23,'Rellenar');p(27,'Rellenar');p(32,'Rellenar')
p(47,'Nueve receptores P1–P9 y dos posiciones de fuente F1/F2: 18 combinaciones por campaña, no 18 puntos distintos. Confirmación respecto de los 12 puntos solicitados: Rellenar.')
p(48,'Barrido: 18 registros utilizables. Globos: 16 tras excluir F1–P3 y F2–P6 por audio duplicado. Identificación espacial de los duplicados: Rellenar.')
p(49,'La sala se midió sin público según los antecedentes del autor. Número de personas y estado de puertas y ventanas: Rellenar.')
p(60,'Modelo elaborado desde planos y fotografías. La finalidad volumétrica fue aclarada por el docente; el modelo detallado es admisible. No corresponde a un levantamiento exacto.')
p(61,'La revisión v2.2 registra 9.550,48 m³; la envolvente nativa posterior, aprox. 9.543,734 m³. Geometría definitiva para ocupación: Rellenar.')
p(70,'Coordenadas aproximadas en metros del plano del proyecto. P8/P9: platea alta; P3/P5/P6: bajo balcón; P1/P2/P4/P7: platea abierta. Alturas locales: Rellenar.')
p(76,'Rellenar')
p(95,'Tabla: barrido, medias aritméticas de octavas filtradas de los WAV (método 3 en datos/predicciones/02_rew.csv). RT mid = [T20(500) + T20(1.000)] / 2.')
p(96,'T20 barrido a 125 / 250 / 2.000 / 4.000 Hz: '+ ' / '.join(fmt(avg(1,f,'t20_s')) for f in [125,250,2000,4000])+' s. Globos: RT mid = '+fmt(rt[2])+' s; conjunto distinto, presentado separadamente.')
p(104,'Barrido: RT mid = '+fmt(rt[1])+' s. Referencia para el volumen y uso del teatro, enlace y diagnóstico: Rellenar.')
p(108,'El decaimiento de frecuencias medias es cercano entre campañas. La adecuación a la actividad del teatro requiere una referencia apropiada, las condiciones de medición y el ruido de fondo. Diagnóstico: Rellenar.')
p(115,'Rellenar')
p(117,'C50: promedio de 500, 1.000 y 2.000 Hz y de las combinaciones aceptadas, según la definición operativa del proyecto. Criterio definitivo solicitado: Rellenar.')
p(120,'C50 expresa la relación entre la energía hasta 50 ms y la posterior. Las diferencias entre campañas requieren considerar la directividad y la ubicación; no se combinan sus promedios. Evaluación frente a la referencia: Rellenar.')
p(133,'Rellenar');p(139,'Promedio operativo de D50 del proyecto: 500 y 1.000 Hz. Referencia y confirmación del criterio: Rellenar.')
p(143,'D50 expresa el porcentaje de energía de los primeros 50 ms respecto del total. La media espacial no asegura comprensión verbal uniforme. Diagnóstico para el uso del teatro: Rellenar.')
p(154,'Rellenar');p(158,'Rellenar. Faltan aforo, absorción de butacas vacías y ocupadas, áreas por material y coeficientes con referencias. Los ajustes efectivos de la simulación no identifican materiales reales.')
p(163,'No aplica: el proyecto caracteriza el interior de un único teatro. No se ha definido un par de recintos emisor–receptor ni un elemento separador para medir aislamiento.')
for ti in [13,14,15]:
 for row in tables[ti].findall('w:tr',ns)[1:]:
  for cc in row.findall('w:tc',ns)[1:]:text(cc,'No aplica')
p(168,'No aplica al alcance del proyecto.')
p(184,'No aplica. No se midieron L1 y L2 ni un elemento separador entre recintos.')
p(188,'No aplica. No se determina R’w.');p(191,'No aplica.')
p(194,'No aplica al alcance del proyecto. Esto no exime de medir el ruido de fondo interior del teatro.')
p(202,'El barrido entrega RT mid = '+fmt(rt[1])+' s y los globos '+fmt(rt[2])+' s. La geometría distingue platea abierta, bajo balcón y platea alta; deben revisarse las diferencias espaciales. Los promedios C50 y D50 no constituyen una medición directa de inteligibilidad.')
p(203,'Limitaciones: ruido de fondo pendiente, instrumental y condiciones incompletos, duplicados en globos y geometría aproximada. Temperatura de 18 °C y humedad de 57 % son supuestos del procesamiento. Se recomienda completar el registro de terreno y evaluar cada zona antes de definir tratamientos.')
p(204,'Evaluación final frente a referencias y RT mid con 80 % de ocupación: Rellenar.')
# Keep every drawing frame and relationship; substitute only example image contents.
def pack_image(im,size):
 canvas=Image.new('RGB',size,'white');im=ImageOps.contain(im,size);canvas.paste(im,((size[0]-im.width)//2,(size[1]-im.height)//2));b=io.BytesIO();canvas.save(b,format='PNG');return b.getvalue()
fontpath=r'C:\Windows\Fonts\arial.ttf'
def placeholder(size):
 im=Image.new('RGB',size,'white');dr=ImageDraw.Draw(im);font=ImageFont.truetype(fontpath,max(16,int(size[1]*.2)));dr.text((size[0]/2,size[1]/2),'Rellenar',font=font,fill='black',anchor='mm');return pack_image(im,size)
parts['word/media/image1.png']=pack_image(Image.open(root/'.codex-avance2/modelo-base.png'),(836,370))
# Known measurement layout replaces the classroom example in its original frame.
parts['word/media/image3.png']=pack_image(Image.open(root/'.codex-avance2/plantas-medicion.png'),(1436,908))
coords={'F1':(5.36,.02),'F2':(5.60,4.72),'P1':(18.16,9.40),'P2':(15.73,4.53),'P3':(27.42,-4.55),'P4':(18.16,-9.72),'P5':(33.50,.34),'P6':(30.96,4.30),'P7':(19.57,-4.53),'P8':(26.66,-8.14),'P9':(26.59,8.01)}
im=Image.new('RGB',(605,770),'white');draw=ImageDraw.Draw(im);font=ImageFont.truetype(fontpath,35)
draw.text((8,5),'Punto   X ; Y (m)',font=font,fill='black')
for i,(k,v) in enumerate(coords.items()):draw.text((8,65+i*62),f'{k}   {v[0]:.2f}; {v[1]:.2f}'.replace('.',','),font=font,fill='black')
parts['word/media/image2.png']=pack_image(im,im.size)
for n in ['word/media/image4.png','word/media/image5.png','word/media/image6.png']:
 im=Image.open(io.BytesIO(parts[n]));parts[n]=placeholder(im.size)
parts['word/document.xml']=E.tostring(x,xml_declaration=True,encoding='UTF-8',standalone=True)
with ZipFile(out,'w') as zz:
 for item in z.infolist():zz.writestr(deepcopy(item),parts[item.filename])
# Verify that layout and all parts outside the filled body/example media are unchanged.
final=ZipFile(out);orig=E.fromstring(z.read('word/document.xml'))
for tag in ['pPr','rPr','tblPr','tblGrid','trPr','tcPr','sectPr']:
 a=orig.findall('.//w:'+tag,ns);b=x.findall('.//w:'+tag,ns)
 assert len(a)==len(b),(tag,len(a),len(b))
 assert all(E.tostring(v)==E.tostring(w) for v,w in zip(a,b)),tag
assert len(orig.findall('.//w:p',ns))==len(x.findall('.//w:p',ns))
assert all(z.read(n)==final.read(n) for n in z.namelist() if n!='word/document.xml' and not n.startswith('word/media/image'))
assert final.testzip() is None
print(out);print('Formato verificado: párrafos, propiedades, tablas, celdas, secciones y partes externas conservados.')
