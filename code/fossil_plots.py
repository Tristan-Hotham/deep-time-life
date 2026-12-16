"""Render the public fossil maps from the released PBDB frames. Requires pyproj, reportlab and PyMuPDF."""
import io,math,json
from pathlib import Path
from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.colors import HexColor
from pyproj import Transformer
import pymupdf as fitz
def build(root):
 data=root/'data'
 load=lambda k:json.loads((data/k).read_bytes())
 site=load('site.json');groups=site['groups'];rr=load('results.json')
 tr=Transformer.from_crs(4326,8857,always_xy=True)
 ink='#192332';red='#AF4832';grey='#475768';ochre='#A6730A'
 def start(w,h):
  nonlocal a,b
  a=io.BytesIO();b=Canvas(a,pagesize=(w,h));b.setFillColor(HexColor('#FAF8F3'));b.rect(0,0,w,h,0,1)
 def text(x,y,t,size=11,c=ink,f='Helvetica',center=False):
  b.setFont(f,size);b.setFillColor(HexColor(c));(b.drawCentredString if center else b.drawString)(x,y,t)
 def path(points,fill=None):
  p=b.beginPath()
  for i,(x,y)in enumerate(points):(p.lineTo if i else p.moveTo)(x,y)
  if fill:p.close();b.setFillColor(HexColor(fill))
  b.drawPath(p,stroke=1,fill=int(bool(fill)))
 def globe(age,x,y,w,dino=False,today=False):
  def px(lon,lat):
   X,Y=tr.transform(lon,lat);return (x+w*X/34500000,y+w*Y/34500000)
  b.setLineWidth(.55);b.setStrokeColor(HexColor('#AAC0C5'))
  path([px(-180,l)for l in range(-90,91,2)]+[px(180,l)for l in range(90,-91,-2)],'#E6EFF0')
  b.setLineWidth(.37)
  for lon in range(-120,121,60):path([px(lon,l)for l in range(-90,91,3)])
  for lat in range(-60,61,30):path([px(lon,lat)for lon in range(-180,181,10)])
  b.setLineWidth(.27);b.setStrokeColor(HexColor('#ffffff'))
  for k,lon,lat,n,*_ in sorted(load('frames/%d.json'%age)['cells'],key=lambda r:-r[3]):
   if dino and groups[k][0]not in ('din','the','sau','orn'):continue
   if today:lon,lat=_[1],_[2]
   X,Y=px(lon,lat);b.setFillColor(HexColor(groups[k][3]));b.circle(X,Y,(1.5+1.45*math.log10(1+n))*w/365*(1.55 if dino else 1),1,1)
 def save(pathname,scale=2):
  b.showPage();b.save();doc=fitz.open(stream=a.getvalue(),filetype='pdf');pic=doc[0].get_pixmap(matrix=fitz.Matrix(scale,scale));out=pic.tobytes('png')
  if pathname=='header':(root/'header.png').write_bytes(out)
  else:
   for k in ['blog','paper']:(root/'release'/k/(k[0].replace('p','f')+'_'+pathname+'.png')).write_bytes(out)
 def leg(els,x,y,dx,dy,cols):
  for i,k in enumerate(els):
   g=groups[k];xx=x+i%cols*dx;yy=y-i//cols*dy;b.setFillColor(HexColor(g[3]));b.circle(xx,yy+4,5,0,1);text(xx+11,yy,g[1],12)
 a=b=None
 start(1200,630);text(54,545,'P A L A E O B I O L O G Y     /     5 4 0   M I L L I O N   Y E A R S',15,grey,'Helvetica-Bold')
 text(50,401,'Life on the',72,ink,'Times-Bold');text(50,327,'moving map',72,red,'Times-Bold')
 for i,t in enumerate(['409,895 fossil finds, from trilobites','to hominids, plotted where the','animals lived.']):text(55,243-i*34,t,24)
 globe(70,803,340,665);text(803,130,'70 million years ago  /  Late Cretaceous',19,grey,'Helvetica-Bold',True)
 text(56,44,'Tristan Hotham     /     Data from the Paleobiology Database, 2026     /     CC BY 4.0',16,grey);save('header',1)
 start(900,930)
 for i,age in enumerate([500,300,200,150,66,0]):
  x=228+(i%2)*444;y=777-i//2*246;globe(age,x,y,401);text(x,y+110,str(age)+' million years ago'if age else 'Today',17,ink,'Times-Bold',True)
 leg(range(24),34,161,214,23,4);text(30,16,'The Paleobiology Database  /  2026  /  CC BY 4.0     •     1° cells by animal group, sized by occurrence count     •     Equal Earth',11,grey);save('multiples')
 start(900,292)
 for i,t in enumerate(["Ancient positions   /   300 million years ago","Present-day positions   /   The same fossils"]):
  x=226+449*i;globe(300,x,137,425,today=bool(i));text(x,265,t,16,ink,"Times-Bold",True)
 save("twoaddresses")
 start(900,540)
 for i,age in enumerate([210,150,70]):
  x=157+i*293;globe(age,x,421,275,True);text(x,504,str(age)+' million years ago',17,ink,'Times-Bold',True)
 leg(range(14,18),98,322,191,20,4)
 text(56,274,'Genera on multiple continents (%)',16,'#325B80','Helvetica-Bold')
 text(581,274,'Largest land mass (% of land)',16,ochre,'Helvetica-Bold')
 pts=[]
 for i in range(5):
  y=65+45*i;b.setStrokeColor(HexColor('#D1D4D0'));b.setLineWidth(.6);path([(61,y),(840,y)]);text(28,y-4,str(i*5),13);text(850,y-4,str(i*25),13,ochre)
 for i,v in enumerate(rr['dino']['intervals']):
  x=125+i*130;h=v['multi_pct']*9;b.setFillColor(HexColor('#417498'));b.rect(x-39,65,78,h,0,1);text(x,65+h-17,str(v['multi_pct']),13,'#FFFFFF','Helvetica-Bold',True)
  pts.append((x,65+v['pangaea_pct']*1.8));text(x,45,v['name'],12,ink,'Helvetica',True)
 b.setLineWidth(2.7);b.setStrokeColor(HexColor(ochre));path(pts)
 for x,y in pts:b.setFillColor(HexColor(ochre));b.circle(x,y,4,0,1)
 text(55,12,'Fossils from the Paleobiology Database, 2026 (CC BY 4.0). Land index calculated from the PALEOMAP model via GPlates.',11,grey)
 save('cosmo')
if __name__=='__main__':build(Path(__file__).resolve().parents[1])
