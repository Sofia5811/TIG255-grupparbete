# Bygger v2/i18n.js från oversattning/sprak/<språk>.txt.
# Varje rad: nummer<TAB>översättning. Numret pekar på den svenska texten i nycklar.json.
# Kontrollerar att {platshållare}, HTML-taggar och inledande mellanslag stämmer med svenskan.
# Kör från repots rot: python3 oversattning/bygg_i18n.py
import json,re,glob,os
D=os.path.dirname(os.path.abspath(__file__))
keys=json.load(open(os.path.join(D,'nycklar.json')))
out={};bad=0
for f in sorted(glob.glob(os.path.join(D,'sprak','*.txt'))):
    l=os.path.basename(f)[:-4];d={}
    for ln in open(f,encoding='utf-8').read().split('\n'):
        if not ln.strip():continue
        i,t=ln.split('\t',1);i=int(i)
        assert i not in d,(l,i);d[i]=t
    miss=[i for i in range(len(keys)) if i not in d]
    if miss:print(l,'saknas',miss);bad+=1
    for i,t in d.items():
        k=keys[i]
        if sorted(re.findall(r'\{\w+\}',k))!=sorted(re.findall(r'\{\w+\}',t)):print(l,i,'platshållare',t);bad+=1
        tg=lambda x:re.findall(r'</?(\w+)',x)
        if tg(k)!=tg(t) and not (i==155 or i==165):print(l,i,'taggar',tg(k),tg(t));bad+=1
        if tg(k)!=tg(t) and i==155 and sorted(tg(k))!=sorted(tg(t)):print(l,i,'taggar',tg(t));bad+=1
        if (k.startswith(' ')!=t.startswith(' ')):print(l,i,'inledande mellanslag');bad+=1
    out[l]={keys[i]:t for i,t in d.items() if i<len(keys)}
js='// Översättningar av appens texter. Nyckeln är den svenska texten.\n// Byggs av oversattning/bygg_i18n.py från en fil per språk. Namn på skyddsrum, adresser, kommuner och platser översätts inte.\nwindow.SR_TR='+json.dumps(out,ensure_ascii=False,separators=(',',':')).replace('</','<\\/')+';\n'
open(os.path.join(D,'..','v2','i18n.js'),'w',encoding='utf-8').write(js)
print('fel',bad,'språk',list(out),len(js))
