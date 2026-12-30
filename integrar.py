#!/usr/bin/env python3
"""Suma la guía «Cueva de las Manos» (cueva.html) a la app cifrada.

datos.bin se genera fuera de este repositorio. Cada vez que se regenere,
hay que volver a correr esto antes de subirlo:   CLAVE=... python3 integrar.py
Se puede correr varias veces: si la guía ya está, no cambia nada.
"""
import hashlib, os, re
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
d = open('datos.bin', 'rb').read()
k = hashlib.pbkdf2_hmac('sha256', os.environ['CLAVE'].encode(), d[:16], 600000)
s = AESGCM(k).decrypt(d[16:28], d[28:], None).decode()
if 'id="cug"' in s: raise SystemExit('La guía ya estaba integrada.')

def pone(viejo, nuevo):
    global s
    assert s.count(viejo) == 1, (s.count(viejo), viejo[:60])
    s = s.replace(viejo, nuevo)

# botón en la ficha del lugar
pone('</dl><div class="bt">${p.ux', '</dl><div class="bt">${p.n===CUN?`<button class="pr" data-z="cueva">Leer la guía ilustrada</button>`:\'\'}${p.ux')
# botón en «Más»
pone("<small>${x}</small></button>`).join('')}</div>`}", "<small>${x}</small></button>`).join('')}<button data-z=\"cueva\"><svg viewBox=\"0 0 20 20\" aria-hidden=\"true\"><path d=\"M6 18v-4L3.500 9.500M6 11V4M9 10V2.500M12 10V3.500M15 11.500V6M15 11.500c0 3-1 4-1 6.500\"/></svg><b>${CUN}</b><small>La guía ilustrada</small></button></div>`}")
# botón en «Ahora», el día de la visita
pone('<button data-z="gnuevo">Anotar un gasto</button>${CL(D.c)', '${acts(D).some(a=>by[a.p]?.n===CUN)?\'<button data-z="cueva">Guía de la cueva</button>\':\'\'}<button data-z="gnuevo">Anotar un gasto</button>${CL(D.c)')
# pantalla de lectura
pone('const ACC={', """const CUN='Cueva de las Manos';
const cug=document.createElement('dialog');cug.id='cug';cug.setAttribute('aria-label',CUN);cug.innerHTML='<style>#cug{width:100%;height:100%;max-width:none;max-height:none;margin:0;padding:0;border:0;background:#231a18;color:#f4eadb}#cug[open]{display:grid;grid-template-rows:auto minmax(0,1fr)}#cug div{padding:calc(6px + env(safe-area-inset-top)) 12px 6px}#cug button{min-height:44px;border:0;background:none;color:inherit;font-weight:800;padding:0 10px}#cug iframe{width:100%;height:100%;border:0;background:#8e261a}#cug p{padding:24px 20px}</style><div><button type="button">‹ Volver a la guía</button></div><section style="min-height:0"></section>';document.body.append(cug);
cug.querySelector('button').onclick=()=>cug.close();
const cuT=()=>fetch('cueva.html').then(r=>{if(!r.ok)throw 0;return r.text()});setTimeout(()=>cuT().catch(()=>{}),5000);
const cueva=async()=>{const c=cug.querySelector('section');if(!cug.open)cug.showModal();if(c.firstChild?.tagName==='IFRAME')return;c.innerHTML='<p>Abriendo…</p>';try{const t=await cuT(),D=DIAS.find(d=>acts(d).some(a=>by[a.p]?.n===CUN)),f=document.createElement('iframe');f.title=CUN;f.srcdoc=D?t.replace('Guía para la visita, desde',`Guía para el ${new Date(D.d+'T12:00').toLocaleDateString('es-AR',{weekday:'long',day:'numeric',month:'long'}).replace(',','')}, desde`):t;c.replaceChildren(f)}catch(e){c.innerHTML='<p>No se pudo abrir. La primera vez hace falta señal.</p>'}};
const ACC={cueva,""")
v0 = re.search(r"const VER='([0-9a-f]{12})'", s).group(1)
v = hashlib.sha256(s.encode()).hexdigest()[:12]
s = s.replace(f"const VER='{v0}'", f"const VER='{v}'")
iv = os.urandom(12)
open('datos.bin', 'wb').write(d[:16] + iv + AESGCM(k).encrypt(iv, s.encode(), None))
open('version.txt', 'w').write(v)
if os.environ.get('VER_HTML'): open(os.environ['VER_HTML'], 'w').write(s)
print('Integrada. Versión', v)
