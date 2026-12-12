import re,base64,os,sys,hashlib
src,out=sys.argv[1],sys.argv[2]
HERE=os.path.dirname(os.path.abspath(__file__))
s=open(src).read()
os.chdir(out)
for d in ('img/sholat','img/x','fonts'): os.makedirs(d,exist_ok=True)
EXT={'jpeg':'jpg','png':'png','webp':'webp','woff2':'woff2','svg+xml':'svg','gif':'gif'}
# 1 logo (keep old name)
m=re.search(r'(<img class="logo f" alt="Putik.Era" src=")data:image/png;base64,([A-Za-z0-9+/=]+)"',s)
open('img/logo.png','wb').write(base64.b64decode(m.group(2)))
s=s[:m.start()]+m.group(1)+'img/logo.png"'+s[m.end():]
# 2 sholat images (keep old names)
pat=re.compile(r'(?:"(\w+)":|IMG\.(\w+)=)\{"f":"data:image/jpeg;base64,([A-Za-z0-9+/=]+)","m":"data:image/jpeg;base64,([A-Za-z0-9+/=]+)"\}')
def sub(mo):
    key=mo.group(1) or mo.group(2)
    for g,b in (('f',mo.group(3)),('m',mo.group(4))):
        open(f'img/sholat/{key}-{g}.jpg','wb').write(base64.b64decode(b))
    head=f'"{key}":' if mo.group(1) else f'IMG.{key}='
    return head+'{"f":"img/sholat/%s-f.jpg","m":"img/sholat/%s-m.jpg"}'%(key,key)
s=pat.sub(sub,s)
# 3 everything else
def gen(mo):
    kind,typ,b=mo.group(1),mo.group(2),mo.group(3)
    raw=base64.b64decode(b); h=hashlib.sha1(raw).hexdigest()[:10]
    p=('fonts/' if kind=='font' else 'img/x/')+h+'.'+EXT.get(typ,typ)
    open(p,'wb').write(raw); return p
s=re.sub(r'data:(image|font)/([a-z0-9+.-]+);base64,([A-Za-z0-9+/=]+)',gen,s)
assert 'base64,' not in s
def r(old,new):
    global s
    assert s.count(old)==1,('anchor',old[:60]); s=s.replace(old,new)
r('<title>Persiapan Ramadan · Putik.Era</title>',
  '<title>Persiapan Ramadan · Putik.Era</title>\n<meta name="description" content="Persiapan Ramadan dari Putik.Era: hitung mundur, lembar kontrol 30 hari, ayat dan kisah harian, kuis sambung ayat, makna bacaan sholat, dan Berbagi Bersama.">\n<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns=%27http://www.w3.org/2000/svg%27 viewBox=%270 0 100 100%27%3E%3Ctext y=%27.9em%27 font-size=%2790%27%3E%F0%9F%8C%99%3C/text%3E%3C/svg%3E">')
r('var g=gk(), s=IMG[key][g].split(","), bin=atob(s[1]), arr=new Uint8Array(bin.length);\n  for(var i=0;i<bin.length;i++) arr[i]=bin.charCodeAt(i);\n  try{\n   await dl.save({filename:file+"-Putik-Era-"+(g==="m"?"ikhwan":"akhwat")+".jpg",data:new Blob([arr],{type:"image/jpeg"})});',
  'var g=gk();\n  try{\n   var blob=await (await fetch(IMG[key][g])).blob();\n   await dl.save({filename:file+"-Putik-Era-"+(g==="m"?"ikhwan":"akhwat")+".jpg",data:blob});')
r('try{ if(typeof claude!=="undefined") dl=await claude.use("downloads"); }catch(e){ dl=null; }',
  'try{ if(typeof claude!=="undefined") dl=await claude.use("downloads"); }catch(e){ dl=null; }\n  if(!dl) dl={save:async function(o){ var u=URL.createObjectURL(o.data), a=document.createElement("a"); a.href=u; a.download=o.filename; document.body.appendChild(a); a.click(); a.remove(); setTimeout(function(){URL.revokeObjectURL(u);},4000); }};')
r('function set(g){ d.setAttribute("data-g",g);',
  'function set(g){ try{ if(window.goatcounter&&goatcounter.count) goatcounter.count({path:"pilih-"+g,title:"Pilih "+g,event:true}); }catch(e){}\n  d.setAttribute("data-g",g);')
r('</head>','<link rel="stylesheet" href="hp.css">\n</head>')
r('</body>','<script data-goatcounter="https://putikera.goatcounter.com/count" async src="//gc.zgo.at/count.js"></script>\n</body>')
import importlib.util as u
sp=u.spec_from_file_location('tambahan',os.path.join(HERE,'tambahan.py'));t=u.module_from_spec(sp);sp.loader.exec_module(t)
s=t.apply(s)
open('index.html','w').write(s)
print('ok', len(s))
