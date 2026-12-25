# Extrae del index.html generado los datos para la app: viaje.json y las fotos usadas.
import json, re, os, base64, sys
from bs4 import BeautifulSoup
H=os.path.dirname(os.path.abspath(__file__)); RAIZ=os.path.dirname(os.path.dirname(H))
html=open(os.path.join(RAIZ,'index.html')).read()
cache=json.load(open(os.path.join(H,'..','imgcache.json')))
uri2key={v['b64']:k for k,v in cache.items()}
soup=BeautifulSoup(html,'html.parser')
ids={}
for im in soup.select('[data-img-id]'): ids[im['data-img-id']]=im.get('src') or im.get('poster')
usadas=set()
def key(im):
    if im is None: return None
    u=im.get('src') or ids.get(im.get('data-img-from'))
    k=uri2key.get(u)
    if k: usadas.add(k)
    return k
def T(el): return re.sub(r'\s+([,.:;)])',r'\1',re.sub(r'\(\s+','(',re.sub(r'\s+',' ',el.get_text(' ',strip=True)))) if el else ''
def dias(bid):
    out=[]
    for a in soup.select(f'#{bid} article.day-card-single'):
        fecha=T(a.select_one('.day-date-title'))
        out.append({'n':int(a['data-dia']),'fecha':fecha.split('·',1)[-1].strip(),'titulo':T(a.select_one('.day-headline')),'corto':a.get('data-title',''),
          'lugar':T(a.select_one('.day-place-tag')),'foto':key(a.select_one('.day-photo-wrap img')),
          'galeria':[{'f':key(f.select_one('img')),'t':T(f.select_one('figcaption'))} for f in a.select('.day-gal-item')],
          'chips':[T(c) for c in a.select('.day-chip')],
          'franjas':[{'h':T(b.select_one('.slot-time')),'t':T(b.select_one('.slot-text'))} for b in a.select('.day-slot-box')],
          'info':[{'h':T(i.select_one('strong')).rstrip(':'),'t':T(i.select_one('span'))} for i in a.select('.info-item')]})
    return out
def visible(el):
    while el is not None and getattr(el,'get',None):
        c=el.get('class') or []
        if 'hotel-oculto' in c or 'guia-oculta' in c: return False
        el=el.parent
    return True
hoteles=[]
for h in soup.select('#seccion-hoteles .hotel-card-item'):
    if not visible(h): continue
    st=h.get('style',''); o=re.search(r'order:(\d+)',st)
    links=[{'t':T(a),'u':a['href']} for a in h.select('.hotel-action-links a')]
    box=next((b for b in h.select('.sleep-comfort-box') if 'En el viaje' in T(b)),None)
    enviaje=T(box.select_one('p')) if box and 'En el viaje' in T(box) else ''
    hoteles.append({'orden':int(o.group(1)) if o else 9,'nombre':T(h.select_one('.hotel-name-title')),'lugar':T(h.select_one('.hotel-place')),
      'desc':T(h.select_one('.hotel-short-desc')),'foto':key(h.select_one('.hotel-photo-holder img')),'tags':[T(t) for t in h.select('.tag-label')],'noches':enviaje,'links':links})
hoteles.sort(key=lambda x:x['orden'])
alts=[]
for st in soup.select('#alternativas .alt-stop'):
    sh=st.select_one('.alt-stop-head')
    alts.append({'parada':T(sh.select_one('strong')),'cuando':T(sh.select_one('span')),'items':[{'nombre':T(c.select_one('h4')),'lugar':T(c.select_one('.alt-place')),'precio':T(c.select_one('.alt-price')),
      'desc':T(c.select_one('.alt-why')),'aviso':T(c.select_one('.alt-aviso')),'nota':T(c.select_one('.alt-score')),'meta':T(c.select_one('.alt-meta')),'foto':key(c.select_one('img')),'u':c['href']} for c in st.select('.alt-card')]})
vuelos=[]
for c in soup.select('.fx-card'):
    if not visible(c): continue
    legs=[]
    for l in c.select('.fx-leg'):
        p=l.select('.fx-pt'); 
        legs.append({'tipo':T(l.select_one('.fx-lbl')),'sale':{'h':T(p[0].b),'c':T(p[0].span),'d':T(p[0].small)},'escala':T(l.select_one('.fx-esc')),'llega':{'h':T(p[1].b),'c':T(p[1].span),'d':T(p[1].small)},'luego':T(l.find_next_sibling()) if l.find_next_sibling() and 'fx-lay' in (l.find_next_sibling().get('class') or []) else ''})
    vuelos.append({'nombre':T(c.select_one('h4')),'tag':T(c.select_one('.fx-tag')),'via':T(c.select_one('.fx-via')),'precio':T(c.select_one('.fx-price')).split(' ')[0] if c.select_one('.fx-price') else '','legs':legs,'chips':[T(x) for x in c.select('.fx-chips span')],'nota':T(c.select_one('.fx-note'))})
ve=soup.select_one('#seccion-vuelo-elegido')
elegido={'resumen':T(ve.select_one('.section-head p')),'bloques':[{'t':T(g.select_one('h3')),'p':[T(p) for p in g.select('p')]} for g in ve.select('.guide-grid .guide-card') if visible(g)]}
tareas=[{'k':li.select_one('.ck')['data-k'],'cuando':T(li.select_one('.when')),'t':T(li.strong),'d':T(li.p)} for li in soup.select('#checklist li')]
jet=[{'cuando':T(li.select_one('.when')),'t':T(li.strong),'d':T(li.p)} for li in soup.select('#plan .pl-static li')]
guia=[]
for g in soup.select('#seccion-guia .guide-card'):
    if not visible(g): continue
    for s_ in g.select('svg, .guide-card-icon'): s_.decompose()
    tit=T(g.select_one('h3')); g.select_one('.guide-card-head').decompose() if g.select_one('.guide-card-head') else None
    for t in g.find_all(True):
        for a in list(t.attrs):
            if a not in ('href','target','rel','class'): del t[a]
    guia.append({'t':tit,'html':re.sub(r'\s+',' ',g.decode_contents()).strip()})
sys.path.insert(0,H)
from guia import GUIA
for i,f in enumerate(GUIA): f['detalle']=guia[i]['html'] if i<len(guia) else ''
V={'titulo':'Indonesia 2027','sub':'Java y Bali, entre templos y volcanes','inicio':'2027-04-26','fin':'2027-05-10',
   'opciones':[{'id':'d','nombre':'Opción 1 · Dos volcanes y playa','desc':'Merapi y Bromo, y dos noches en la playa de Lembongan','dias':dias('block-opcion-d')},
               {'id':'c','nombre':'Opción 2 · Tres volcanes','desc':'Merapi, Bromo y el cráter del Ijen','dias':dias('block-opcion-c')}],
   'hoteles':hoteles,'alternativas':alts,'vuelos':vuelos,'elegido':elegido,'tareas':tareas,'jetlag':jet,'guia':GUIA}
SAL=os.path.join(RAIZ,'app'); os.makedirs(os.path.join(SAL,'img'),exist_ok=True)
json.dump(V,open(os.path.join(SAL,'viaje.json'),'w'),ensure_ascii=False,separators=(',',':'))
usadas.add('hero_bromo')
for k in usadas:
    b=cache[k]['b64']; ext='webp' if 'webp' in b[:30] else 'jpg'
    open(os.path.join(SAL,'img',k+'.webp'),'wb').write(base64.b64decode(b.split(',',1)[1]))
print('dias',[len(o['dias']) for o in V['opciones']],'hoteles',len(hoteles),'alts',sum(len(a['items']) for a in alts),'vuelos',len(vuelos),'tareas',len(tareas),'guia',len(guia),'fotos',len(usadas))
