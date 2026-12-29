"""English, Catalan and Spanish press graphics from the two satellite windows."""
from html import escape
from math import cos, radians
import numpy as np
from analysis import KEYS, ROOT, OUT, DOC, run

INK,MUTED,TEAL,RUST = '#0E2A33','#46616B','#00776F','#B84018'
PALE,LINE,SKY,BLUE = '#EEF5F3','#CADBD9','#E7F2FC','#1D5FA3'
LANGS=('en','ca','es')


class Graphic:
    def __init__(self,lang,title,alt):
        self.lang=lang
        self.index=LANGS.index(lang)
        mast=(ROOT/'art/mast.svg').read_text()
        mast=mast.replace('Catalonia',self.word('Catalonia','Catalunya','Cataluña'))
        mast=mast.replace('WATER',self.word('WATER','AIGUA','AGUA')).replace('lang="en"',f'lang="{lang}"')
        self.doc = [f'<svg xmlns="http://www.w3.org/2000/svg" lang="{lang}" width="1200" height="1200" viewBox="0 0 1200 1200" role="img" aria-labelledby="t desc" font-family="Helvetica Neue,Arial,sans-serif">',
                    '<title id="t">'+escape(self.word(*title))+'</title><desc id="desc">'+escape(self.word(*alt))+'</desc>',
                    '<rect width="1200" height="1200" fill="white"/>',mast]

    def word(self,*args):
        return args[self.index]

    def num(self,x):
        return f'{x:,}' if self.index==0 else f'{x:,}'.replace(',',' ')

    def mean(self,x):
        s=f'{x:.1f}'
        return s if self.index==0 else s.replace('.',',')

    def text(self,x,y,s,size=21,weight=550,fill=INK,anchor='start',spacing=0):
        self.doc.append(f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{weight}" fill="{fill}" text-anchor="{anchor}" letter-spacing="{spacing}">{escape(str(s))}</text>')

    def box(self,x,y,w,h,fill,radius=0):
        self.doc.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fill}" rx="{radius}"/>')

    def dot(self,x,y,r,fill,stroke='none',width=0):
        self.doc.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{width}"/>')

    def line(self,x,y,x2,y2,color,width):
        self.doc.append(f'<path d="M{x} {y}L{x2} {y2}" fill="none" stroke="{color}" stroke-width="{width}" stroke-linecap="round"/>')

    def save(self,name):
        self.box(48,1045,1104,1,LINE)
        self.text(49,1076,'Taza Research  ·  taza.ae/research/satellite/ter-reservoirs/  ·  '+self.word('Analysis and design','Anàlisi i disseny','Análisis y diseño')+' CC BY 4.0',21,660)
        self.text(49,1106,'EC JRC/Google. Global Surface Water 1.5. Landsat imagery courtesy of the U.S. Geological Survey.',18,510,MUTED)
        self.text(49,1130,'Contains modified Copernicus data (2022–2024). '+self.word('Source data retain their terms.','Les dades d’origen mantenen la seva llicència.','Los datos de origen conservan su licencia.'),18,510,MUTED)
        self.text(49,1154,'Generalitat de Catalunya. Departament de Territori, Habitatge i Transició Ecològica. Agència Catalana de l’Aigua (ACA).',18,510,MUTED)
        self.text(49,1178,'gn9e-3qhr  ·  '+self.word('Updated 28 December 2026','Actualització del 28 de desembre de 2026','Actualización del 28 de diciembre de 2026')+'  ·  Llicència oberta d’ús d’informació – Catalunya',18,510,MUTED)
        self.doc.append('</svg>')
        target=OUT if self.index==0 else DOC/self.lang
        target.mkdir(exist_ok=True,parents=True)
        (target/(name+'.svg')).write_text('\n'.join(self.doc)+'\n')

    def frame(self,x,y,arr,north):
        assert arr.shape==(320,480) and np.all(arr>0)
        # Local equirectangular display at the central latitude of each window.
        self.box(x,y,538,450,PALE,13)
        dx,dy=1.4*cos(radians(north-.04)),1.4
        paths=[]
        for i,row in enumerate(arr):
            changes=np.flatnonzero(np.diff(np.r_[False,row==2,False]))
            for a,b in changes.reshape((-1,2)):
                paths.append(f'M{a} {i}H{b}v1H{a}Z')
        self.doc.append(f'<path transform="translate({x+269-240*dx} {y+1}) scale({dx} {dy})" d="{"".join(paths)}" shape-rendering="crispEdges" fill="{BLUE}"/>')
        self.box(x+15,y+16,39,60,'white',8)
        self.text(x+34,y+38,'N',16,670,MUTED,'middle')
        self.doc.append(f'<path d="M{x+34} {y+42}l-7 24 7-5 7 5Z" fill="{MUTED}"/>')
        self.box(x+15,y+386,83,48,'white',6)
        self.text(x+56,y+408,'1 km',16,620,MUTED,'middle')
        self.box(x+31,y+418,50.4,2,MUTED)
        for left in (x+31,x+79.4):
            self.box(left,y+412,2,8,MUTED)


def july(maps,rows,lang):
    i=30
    row=rows[i]
    assert row['month']=='2024-07' and row['coverage']=='complete'
    title=['Which reservoir held more water?','Quin embassament tenia més aigua?','¿Qué embalse tenía más agua?']
    alt=['In July 2024 the Sau window had more water pixels. Susqueda recorded more water in storage on all 31 dates.',
         'Al juliol del 2024, la finestra de Sau tenia més píxels d’aigua. Susqueda va registrar més volum els 31 dies.',
         'En julio de 2024 la ventana de Sau tenía más píxeles de agua. Susqueda registró más volumen los 31 días.']
    f=Graphic(lang,title,alt)
    w=f.word
    f.text(48,145,w(*title),51,750,spacing=-1.3)
    f.text(49,185,w('July 2024  ·  Blue marks pixels classified as water in two fixed windows on the River Ter.',
                  'Juliol del 2024  ·  En blau, els píxels classificats com a aigua en dues finestres fixes al Ter.',
                  'Julio de 2024  ·  En azul, los píxeles clasificados como agua en dos ventanas fijas del río Ter.'),24,510,MUTED)
    for j,key in enumerate(KEYS):
        x=48+565*j
        f.text(x,237,key.capitalize(),34,720,spacing=-.8)
        f.frame(x,254,maps[key][i],[42.030,42.015][j])
        f.text(x,748,w('Water pixels','Píxels d’aigua','Píxeles de agua'),24,620,BLUE)
        f.text(x+538,748,f.num(row[key+'_water']),34,740,BLUE,'end')
        f.box(x,766,538,1,LINE)
        f.text(x,809,w('Mean storage','Volum mitjà','Volumen medio'),24,620,INK)
        f.text(x+538,809,f.mean(row[key+'_mean_hm3'])+' hm³',34,740,INK,'end')
    f.box(48,844,1104,111,PALE,15)
    f.text(72,886,w('More blue around Sau. More water stored at Susqueda.',
                     'Més blau al voltant de Sau. Més aigua emmagatzemada a Susqueda.',
                     'Más azul alrededor de Sau. Más agua almacenada en Susqueda.'),29,720,TEAL,spacing=-.5)
    f.text(72,928,w('Susqueda held more in all 31 daily records. Its July average was 50% higher.',
                    'Susqueda tenia més aigua els 31 dies. La mitjana del juliol era un 50% superior.',
                    'Susqueda tenía más agua los 31 días. La media de julio fue un 50% superior.'),23,510)
    f.text(49,988,w('Each map covers 480 × 320 observed cells. The windows may include other water. Neither traces an exact shoreline.',
                    'Cada mapa conté 480 × 320 cel·les observades. Les finestres poden incloure altres aigües i no delimiten la riba.',
                    'Cada mapa contiene 480 × 320 celdas observadas. Las ventanas pueden incluir otras aguas y no delimitan la orilla.'),19,520,MUTED)
    f.text(49,1019,w('Storage comes from the Catalan Water Agency. One cubic hectometre (hm³) is one million cubic metres.',
                     'El volum prové de l’Agència Catalana de l’Aigua. Un hectòmetre cúbic (hm³) equival a un milió de metres cúbics.',
                     'El volumen procede de la Agencia Catalana del Agua. Un hectómetro cúbico (hm³) equivale a un millón de metros cúbicos.'),19,520,MUTED)
    f.save('main')


def calendar(rows,lang):
    title=['Which window had more water pixels?','On hi havia més píxels d’aigua?','¿Dónde había más píxeles de agua?']
    alt=['Susqueda held more water in all 1,096 daily records. The window around Sau had more water pixels in nine months, Susqueda in eleven. Sixteen months cannot be ranked.',
         'Susqueda tenia més volum els 1.096 dies. Hi ha més píxels d’aigua a la finestra de Sau en nou mesos i a la de Susqueda en onze. Setze mesos sense un resultat clar.',
         'Susqueda tenía más volumen los 1.096 días. Hay más píxeles de agua en la ventana de Sau en nueve meses y en la de Susqueda en once. Dieciséis meses sin un resultado claro.']
    f=Graphic(lang,title,alt)
    w=f.word
    f.text(48,145,w(*title),49,750,spacing=-1.2)
    f.text(49,186,w('Susqueda had more water in storage in every one of the 1,096 daily records.',
                    'Susqueda va registrar més aigua emmagatzemada en cadascun dels 1.096 dies.',
                    'Susqueda registró más agua almacenada en cada uno de los 1.096 días.'),25,530,MUTED)
    names=w('January February March April May June July August September October November December',
            'Gener Febrer Març Abril Maig Juny Juliol Agost Setembre Octubre Novembre Desembre',
            'Enero Febrero Marzo Abril Mayo Junio Julio Agosto Septiembre Octubre Noviembre Diciembre').split()
    for j in range(3):
        f.text(389+306*j,241,str(2022+j),28,700,INK,'middle')
    for i,name in enumerate(names):
        y=257+i*42
        f.text(49,y+26,name,22,650)
        for j in range(3):
            row=rows[j*12+i];lead=row['monthly_map_leader']
            x=240+306*j
            fill,color={'sau':('#FDE7D8',RUST),'susqueda':(SKY,BLUE),'unknown':('#F1F3F3',MUTED)}[lead]
            f.box(x,y,298,37,fill,6)
            f.text(x+149,y+26,lead.capitalize() if lead!='unknown' else w('Unclear','Sense resultat','Sin determinar'),22,640,color,'middle')
            if row['coverage']=='complete':
                f.dot(x+28,y+18,7,color)
    f.dot(60,793,7,INK)
    f.text(82,800,w('Full coverage. A name without a dot means missing cells cannot change which window leads.',
                     'Cobertura total. Si hi ha un nom sense punt, les dades que falten no poden canviar el resultat.',
                     'Cobertura total. Si hay un nombre sin punto, los datos que faltan no pueden cambiar el resultado.'),21,530)
    f.box(48,827,1104,127,PALE,14)
    for j,(n,days,name,color) in enumerate([
        (9,275,w('Sau leads on the map','Sau al capdavant al mapa','Sau lidera en el mapa'),RUST),
        (11,337,w('Susqueda leads','Susqueda al capdavant','Susqueda lidera'),BLUE),
        (16,484,w('Too many missing cells','Dades insuficients','Datos insuficientes'),MUTED)]):
        x=232+368*j
        if j:
            f.box(x-184,849,1,85,LINE)
        f.text(x,867,name,22,650,color,'middle')
        f.text(x,918,str(n)+' '+w('months','mesos','meses')+'  ·  '+str(days)+' '+w('days','dies','días'),26,710,INK,'middle',-.5)
    f.text(49,989,w('Each monthly map covers two fixed windows around the reservoirs. The day counts refer to storage records.',
                     'Cada mapa mensual cobreix dues finestres fixes al voltant dels embassaments. Els dies són registres de volum.',
                     'Cada mapa mensual cubre dos ventanas fijas alrededor de los embalses. Los días son registros de volumen.'),20,520,MUTED)
    f.text(49,1019,w('A satellite water label describes a patch of surface. It carries no information about depth.',
                     'Una classificació per satèl·lit indica aigua en superfície. No mesura la profunditat.',
                     'Una clasificación por satélite indica agua en superficie. No mide la profundidad.'),20,520,MUTED)
    f.save('calendar')


def make(maps,rows):
    for lang in LANGS:
        july(maps,rows,lang)
        calendar(rows,lang)


if __name__=='__main__':
    maps,_,rows,_,_=run()
    make(maps,rows)
