#!/usr/bin/env python3
"""Aggiunge post a feed.json. Uso: python3 pubblica.py bozza.txt [AAAA-MM-GG]
Formato della bozza: vedi FORMATO.md. Se un post ha un errore non scrive nulla e spiega quale riga correggere."""
import json,re,sys,datetime,os
CAT=["Politica","Storia d'Italia","Storia antica","Imprese","Personaggi","Curiosità","Economia","Scienza","Spazio","Animali","Crescita"]
def leggi(testo,giorno):
    out=[];err=[]
    for blk in re.split(r'^@',testo,flags=re.M)[1:]:
        L=[l.strip() for l in blk.strip().split('\n') if l.strip()];nome='?'
        try:
            i,cat,nome,titolo=L[0].split('|');p=dict(id=f'{giorno}-{i}',title=titolo,cat=cat,name=nome,day=giorno,slides=[],src=[])
            assert re.fullmatch(r'[a-z0-9-]{3,40}',i),'id: solo a-z, 0-9 e trattini'
            assert cat in CAT,'categoria non valida: '+cat
            assert len(titolo)<=75 and len(nome)<=34,'titolo o nome troppo lungo'
            kv=lambda z:[dict(zip('kv',q.split('=',1))) for q in z.split(';')]
            for l in L[1:]:
                m=re.match(r'([FTHQSP]):(.*)',l)
                if m:
                    k,v=m.groups();a=v.split('|')
                    if k=='F':p['facts']=v.split(';')
                    elif k=='T':assert len(a)==3,l;p['theme'],p['a'],p['b']=a
                    elif k=='H':p['hard']=v
                    elif k=='Q':assert len(a)==5 and a[4] in '012',l;p['quiz']=dict(q=a[0],o=a[1:4],a=int(a[4]))
                    elif k=='S':assert len(a)==2 and a[1].startswith('https://'),l;p['src'].append(dict(t=a[0],u=a[1]))
                    else:p['ph']=v.split(',')
                    continue
                a=l[1:].split('|') if l[0] in '#~^' else l.split('|')
                if l[0]=='#':assert len(a)==3 and len(a[0])<=11,l;x=dict(big=a[0],t=a[1],b=a[2])
                elif l[0]=='~':assert len(a)==2,l;x=dict(t=a[0],steps=kv(a[1]));assert 2<=len(x['steps'])<=5,l
                elif l[0]=='^':assert len(a)==3,l;x=dict(t=a[0],duo=kv(a[1]),b=a[2]);assert len(x['duo'])==2,l
                else:assert len(a)==2,l;x=dict(t=a[0],b=a[1])
                assert all(len(q)==2 for q in x.get('steps',[])+x.get('duo',[])),l
                assert len(x.get('b',''))<=340 and len(x['t'])<=64,'scheda troppo lunga: '+l[:60]
                p['slides'].append(x)
            assert len(p['slides'])>=(5 if cat=='Curiosità' else 8),'poche schede'
            for k in ('facts','quiz','ph'):assert p.get(k),'manca '+k
            assert p['src'],'manca almeno una fonte (S:)'
            out.append(p)
        except Exception as e:err.append(f'{nome}: {e}')
    return out,err
if __name__=='__main__':
    qui=os.path.dirname(os.path.abspath(__file__));f=os.path.join(qui,'feed.json')
    giorno=sys.argv[2] if len(sys.argv)>2 else datetime.date.today().isoformat()
    nuovi,err=leggi(open(sys.argv[1],encoding='utf-8').read(),giorno);vecchi=json.load(open(f,encoding='utf-8'))['posts']
    ids={p['id'] for p in vecchi};nomi={p['name'].lower() for p in vecchi}
    for p in nuovi:
        if p['id'] in ids or p['name'].lower() in nomi:err.append(p['name']+': già pubblicato')
    if err or not nuovi:sys.exit('NON PUBBLICATO\n'+'\n'.join(err or ['nessun post']))
    json.dump({'posts':(nuovi+vecchi)[:200]},open(f,'w',encoding='utf-8'),ensure_ascii=False,indent=0)
    print('ok',len(nuovi),'nuovi,',min(200,len(nuovi+vecchi)),'in totale')
