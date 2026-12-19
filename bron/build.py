import json,sys
sys.path.insert(0,'.')
from lessen import L, NEW
from luce import LUCE
rows=[l.rstrip('\n').split('\t') for l in open(sys.argv[1],encoding='utf-8') if l.strip()]
extra={'אֶת':['lijdend voorwerp','lv','nota accusativi','accusatief','object','lijdend voorwerp aanduider'],
       'לְ':['om te','om … te','naar'],'כִּי':['omdat','dat','want','ja','nee'],
       'אֲשֶׁר':['die','dat','wat','welke','waarvan geldt dat'],'חָכְמַת':['wijsheid van'],
       'אֶחָד / אַחַת':['één','1'],'שְׁנַיִם / שְׁתַּיִם':['2'],'כֹּל':['al','elk','ieder','heel'],
       'אֱלֹהִים':['god','goden'],'אֶרֶץ':['land'],'אֲדָמָה':['grond','akker'],'יָשַׁב':['blijven','verblijven'],
       'קוּם':['staan','opstaan'],'בֵּן':['zoon','kind']}
used=set(); words=[]
for les,labels in L.items():
    for lab in labels:
        nl,_,he=lab.partition('|')
        if nl in NEW:
            v=NEW[nl]; w=[nl,v[0],v[1],v[2] if len(v)>2 else [],les]
        else:
            m=[r for r in rows if r[0]==nl and (not he or r[1]==he)]
            assert len(m)==1,(lab,len(m))
            r=m[0]; used.add(r[1]); w=[r[0],r[1],r[2],extra.get(r[1],[]),les]
        w[2]=LUCE[w[1]]  # transcriptie volgens de regels van Luce
        words.append(w)
left=[r for r in rows if r[1] not in used]
assert not left, left
data=[{'id':'H1','title':'Hoofdstuk 1','words':words}]
t=open('template.html',encoding='utf-8').read().replace('/*DATA*/',json.dumps(data,ensure_ascii=False,indent=0))
open(sys.argv[2],'w',encoding='utf-8').write(t)
print(len(words))
