"""Curta completo. Uso: python filme.py QUADROS|todos|plano:nome LARGURA PASTA [i/n]
Cada plano é uma função do tempo (sem keyframes): dá p/ renderizar qualquer quadro isolado."""
import sys,os,time; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from kit2 import *
from kit import _obj
from roteiro import *
AQ=os.path.dirname(os.path.abspath(__file__))
s=novo(); rnd=random.Random(4); sin=math.sin; pi=math.pi
LIN=lambda t,a,b:max(0,min(1,(t-a)/(b-a)))
def E(t,a,b): u=LIN(t,a,b); return u*u*(3-2*u)
def mix(a,b,u): return a+(b-a)*u if not hasattr(a,'__len__') else tuple(x+(y-x)*u for x,y in zip(a,b))
EM=lambda m:no(m.node_tree,'BSDF_PRINCIPLED').inputs['Emission Strength']
# ------------------------------------------------ cidade
jan=mat('janela',(1,.4,.07),.4,.001); lamp=mat('lampada',(1,.5,.14),.4,.001); fer=mat('ferro',(.03,.03,.04),.4)
chao=pedras('pedra',(.33,.27,.24),(.07,.05,.06),1.1); nt=chao.node_tree; b=no(nt,'BSDF_PRINCIPLED')
v=nt.nodes.new('ShaderNodeTexVoronoi'); v.inputs['Scale'].default_value=1.1; g=nt.nodes.new('ShaderNodeTexCoord'); nt.links.new(g.outputs['Object'],v.inputs['Vector'])
hs=nt.nodes.new('ShaderNodeHueSaturation'); sp=nt.nodes.new('ShaderNodeSeparateXYZ'); mr=nt.nodes.new('ShaderNodeMapRange'); mr.inputs[3].default_value=.6; mr.inputs[4].default_value=1.35
nt.links.new(v.outputs['Color'],sp.inputs[0]); nt.links.new(sp.outputs[0],mr.inputs[0]); nt.links.new(mr.outputs[0],hs.inputs['Value']); nt.links.new(no(nt,'VALTORGB').outputs[0],hs.inputs['Color']); nt.links.new(hs.outputs[0],b.inputs['Base Color'])
caixa('chao',(80,34,.4),(0,-5,-.2),chao,bis=0)
cores=[(.75,.22,.12),(.1,.38,.5),(.8,.5,.1),(.75,.7,.6),(.5,.14,.3),(.18,.42,.2)]; vens=[(.1,.3,.5),(.8,.75,.6),(.12,.4,.25),(.5,.1,.08),(.85,.6,.1),(.6,.25,.1)]
mods=[]
for i,c in enumerate(cores):
    p=manchas(mat(f'par{i}',c,.8,bump=.3),[x*.62 for x in c],c,1.3)
    for H in(1.9,3.1): mods.append(modelo_casa2(p,mat(f'ven{i}',vens[i],.6),jan,i,H))
mato=manchas(mat('mato',(.04,.13,.05),.9,bump=.6),(.02,.07,.02),(.07,.18,.05),2)
for r in range(8):
    caixa('deg',(80,4,14),(0,13.5+r*2.9,-7+r*1.25),mato,bis=.1)
    for i in range(-9,10):
        x=i*2.75+(r%2)*1.2+rnd.uniform(-.2,.2)
        if abs(x)<.9: continue
        por(rnd.choice(mods[::2] if r<2 else mods),(x,12.9+r*2.9,r*1.25),None,rnd.uniform(-.1,.1),rnd.uniform(.9,1.1))
SUL=[por(rnd.choice(mods),(i*2.7,-15+rnd.uniform(-.3,.3),0),None,pi) for i in range(-8,9)]+[por(rnd.choice(mods),(i*2.7,-18,1.2),None,pi) for i in range(-8,9)]
fs=[]
for i in range(70): fs.append(bola('arv',rnd.uniform(1.2,2.2),(rnd.uniform(-30,30),37+rnd.uniform(-1,3),9.2+rnd.random()),mat('fol1',(.05,.2,.05),.8) if i%2 else mat('fol2',(.1,.28,.06),.8),u=10,v=7))
por(fundir(fs,'arvores'))
def palmeira(x,y):
    P=[]; tr=mat('tronco',(.25,.13,.06),.9)
    for i in range(12): P.append(cil('tr',.2-.007*i,.42,(x+.004*i*i,y,.2+i*.38),tr,r2=.16-.007*i,seg=10))
    for k in range(10):
        a=k*2*pi/10; ant=Vector((x+.5,y,4.7))
        for j in range(7):
            p=ant+Vector((math.cos(a)*.38,math.sin(a)*.38,.22-.13*j)); q=(p-ant).to_track_quat('X','Z').to_euler()
            o=caixa('fo',(.45,.62-.07*j,.03),(p+ant)/2,mat('palma',(.06,.25,.05),.7),bis=0); o.rotation_euler=q; P.append(o); ant=p
    por(fundir(P,'palmeira'))
palmeira(-7.6,7); palmeira(7.8,8)
cb=[mat(f'ban{i}',c,.7) for i,c in enumerate([(.9,.1,.08),(1,.65,.03),(.05,.45,.75),(.1,.6,.2),(.85,.15,.5)])]
fs=[]
for x,y in[(-5.5,-2),(-6,5),(6,5),(5.5,-2)]: fs+=[cil('pos',.09,5.4,(x,y,2.7),fer),cil('bs',.2,.4,(x,y,.2),fer,r2=.12),cil('tp',.34,.18,(x,y,5.8),fer,r2=.05),bola('lum',.26,(x,y,5.5),lamp)]
def varal(a,b,q,n=15,band=False):
    a,b=Vector(a),Vector(b); pts=[a.lerp(b,i/n)-Vector((0,0,q*4*(i/n)*(1-i/n))) for i in range(n+1)]; tubo('fio',pts,.02,fer)
    for i,p in enumerate(pts[1:-1]):
        if band:
            bm=bmesh.new(); vs=[bm.verts.new(v) for v in((-.17,0,0),(.17,0,0),(.17,0,-.42),(0,0,-.28),(-.17,0,-.42))]; bm.faces.new(vs); fs.append(_obj('bd',bm,cb[i%5],p,None,False))
        else: fs.append(bola('lz',.085,p-Vector((0,0,.09)),lamp,u=10,v=7))
varal((-5.5,-2,5.3),(5.5,-2,5.3),1.0); varal((-6,5,5.3),(6,5,5.3),1.1); varal((-6,5,5.3),(5.5,-2,5.3),1.3,18)
varal((-6,5,4.8),(6,5,4.8),1.2,22,True); varal((-5.5,-2,4.9),(-6,5,4.9),.7,12,True); varal((5.5,-2,4.9),(6,5,4.9),.7,12,True)
por(fundir(fs,'enfeites'))
# texto e placas
FT=bpy.data.fonts.load(os.path.join(AQ,'legenda.ttf'))
def texto(t,tam,loc,m,pai=None,rz=0):
    c=bpy.data.curves.new('tx','FONT'); c.body=t; c.font=FT; c.size=tam; c.align_x='CENTER'; c.align_y='CENTER'; c.extrude=.01; c.materials.append(m)
    o=bpy.data.objects.new('tx',c); s.collection.objects.link(o); o.location=loc; o.rotation_euler=(R(90),0,rz); o.parent=pai; return o
tinta=mat('tinta',(.95,.9,.75),.6); tam=mat('tintaam',(1,.62,.03),.6); tabua=manchas(mat('tabua',(.2,.09,.04),.7,bump=.3),(.1,.04,.02),(.26,.12,.05),2.5)
PL=vazio('placa',(-3.4,6.5,0))
for x in(-1.25,1.25): cil('pe',.09,3.6,(x,.1,1.8),tabua,PL)
for i in range(5): caixa('tb',(3.0,.12,.5),(0,0,1.45+i*.52),tabua,PL,.04)
texto('QUEM LIGA A LUA',.27,(0,-.09,3.52),tam,PL); texto('ONTEM: SEU NILO',.25,(0,-.09,3.0),tinta,PL); HJ=texto('HOJE: LÉO',.33,(0,-.09,2.45),tinta,PL)
AM=texto('AMANHÃ: ?',.33,(0,-.09,1.9),tinta,PL)
# relógio
TR=vazio('torre',(9.5,9.5,0)); pd=manchas(mat('pedratorre',(.55,.5,.45),.85,bump=.4),(.35,.32,.3),(.62,.57,.5),2)
caixa('to',(2.6,2.6,8),(0,0,4),pd,TR,.05); caixa('to',(3,3,.3),(0,0,8),pd,TR,.05); cil('te',2.2,2.2,(0,0,9.2),mat('telhaA0',(.42,.08,.03)),TR,(0,0,R(45)),.05,4); caixa('to',(3,3,.25),(0,0,5),pd,TR,.05)
cil('mo',1.12,.2,(0,-1.32,6.5),mat('ouro',(.8,.5,.1),.3),TR,(R(90),0,0),seg=48); cil('mo',1,.24,(0,-1.33,6.5),mat('marfim',(.9,.84,.68),.5),TR,(R(90),0,0),seg=48)
for h in range(12): a=h*pi/6; o=caixa('nu',(.07,.03,.2 if h%3 else .3),(.8*sin(a),-1.46,6.5+.8*math.cos(a)),fer,TR,0); o.rotation_euler.y=a
PH=vazio('ph',(0,-1.49,6.5),TR); PM=vazio('pm',(0,-1.52,6.5),TR); caixa('p',(.11,.03,.6),(0,0,.25),fer,PH,0); caixa('p',(.07,.03,.86),(0,0,.36),fer,PM,0)
# ------------------------------------------------ lua
lu=mat('lua',(.62,.62,.7),.9,.001,bump=.6,escala=.9); manchas(lu,(.42,.42,.52),(.72,.72,.78),.28); 
nt=lu.node_tree; b=no(nt,'BSDF_PRINCIPLED'); g=nt.nodes.new('ShaderNodeTexCoord'); t=nt.nodes.new('ShaderNodeTexNoise'); t.inputs['Scale'].default_value=.3; t.inputs['Detail'].default_value=6
r=nt.nodes.new('ShaderNodeValToRGB'); e=r.color_ramp.elements; e[0].position=.35; e[1].position=.65; e[0].color=(1,.42,.07,1); e[1].color=(1,.68,.2,1)
nt.links.new(g.outputs['Object'],t.inputs['Vector']); nt.links.new(t.outputs[0],r.inputs[0]); nt.links.new(r.outputs[0],b.inputs['Emission Color'])
L=vazio('L',(0,44,24)); bola('lua',9,(0,0,0),lu,L,u=96,v=64)
crat=mat('cratera',(.36,.36,.44),1,.001,bump=.5,escala=2); no(crat.node_tree,'BSDF_PRINCIPLED').inputs['Emission Color'].default_value=(1,.4,.08,1)
rc=random.Random(9); fs=[]; lista=[(-50,35,1.3),(42,50,1.6),(58,-22,1.2),(-42,-45,1.5),(5,64,.9),(-66,-5,.8),(28,-58,1)]
while len(lista)<44:
    a,ee=rc.uniform(-85,85),rc.uniform(-75,80)
    if abs(a)<42 and -38<ee<32: continue
    lista.append((a,ee,rc.uniform(.2,.7)))
for a,ee,rr in lista:
    d=Vector((sin(R(a))*math.cos(R(ee)),-math.cos(R(a))*math.cos(R(ee)),sin(R(ee)))); q=d.to_track_quat('Z','Y').to_euler()
    k=bola('cr',rr,d*8.98,crat,L,u=20,v=12); k.scale.z=.08; k.rotation_euler=q; k=rosca('bo',rr,rr*.16,d*8.97,lu,L,q,28,8); fs.append(k)
bo=mat('olhob',(.9,.88,.84),.15,.1); pt=mat('preto',(.01,.01,.012),.2); pes=mat('cilio',(.03,.025,.04),.6); veia=mat('veia',(.75,.12,.1),.4)
iri=mat('irisl',(.95,.42,.03),.25,.6); nt=iri.node_tree; b=no(nt,'BSDF_PRINCIPLED'); N=nt.nodes.new; K=nt.links.new
g=N('ShaderNodeTexCoord'); sx=N('ShaderNodeSeparateXYZ'); cx=N('ShaderNodeCombineXYZ'); nz=N('ShaderNodeVectorMath'); nz.operation='NORMALIZE'; tx=N('ShaderNodeTexNoise'); tx.inputs['Scale'].default_value=13; tx.inputs['Detail'].default_value=5; rp=N('ShaderNodeValToRGB'); e=rp.color_ramp.elements
e[0].position=.36; e[0].color=(.32,.07,.004,1); e[1].position=.62; e[1].color=(1,.6,.06,1)
K(g.outputs['Object'],sx.inputs[0]); K(sx.outputs[0],cx.inputs[0]); K(sx.outputs[1],cx.inputs[1]); K(cx.outputs[0],nz.inputs[0]); K(nz.outputs[0],tx.inputs['Vector']); K(tx.outputs[0],rp.inputs[0]); K(rp.outputs[0],b.inputs['Base Color']); K(rp.outputs[0],b.inputs['Emission Color'])
def calota(rr,corte,m,pai,x=0):
    k=bola('cal',rr,(0,0,0),m,pai,u=64,v=48); bm=bmesh.new(); bm.from_mesh(k.data); bmesh.ops.delete(bm,geom=[v for v in bm.verts if v.co.z<corte],context='VERTS'); bm.to_mesh(k.data); bm.free(); k.rotation_euler.x=x; return k
PU=[];PA=[];SO=[];PP=[]
for lado in(-1,1):
    e=vazio('olho',(2.9*lado,-7.6,1.0),L); bola('gl',2.0,(0,0,0),bo,e,u=64,v=40)
    for i in range(7):
        a0=(0 if lado>0 else pi)+rc.uniform(-.7,.7); pts=[]
        for j in range(5):
            th=1.45-j*.13; a=a0+rc.uniform(-.09,.09); pts.append(Vector((sin(th)*math.cos(a),-math.cos(th),sin(th)*sin(a)))*2.008)
        tubo('ve',pts,.014,veia).parent=e
    g=vazio('gira',(0,0,0),e); PU.append(g); calota(2.02,1.75,mat('aroi',(.2,.06,.01),.3),g,R(90)); calota(2.05,1.83,iri,g,R(90)); k=calota(2.08,2.02,pt,g,R(90)); PP.append(k)
    bola('br',.2,(.45,-2.03,.5),mat('brilho',(1,1,1),.2,3),g)
    p=vazio('palp',(0,0,0),e); PA.append(p); calota(2.24,-.02,lu,p); k=rosca('bp',2.24,.07,(0,0,0),lu,p,a=64)
    for a in range(-68,69,8): cil('ci',.075,1.05,(2.6*sin(R(a)),-2.6*math.cos(R(a)),-.13),pes,p,(R(99),0,R(a)),.004,8)
    w=vazio('sob',(2.9*lado,-8.3,4.1),L); SO.append(w); nuv=mat('nuvemb',(.9,.9,.96),.9,.03)
    por(fundir([bola('n',rc.uniform(.42,.62),(-1.4+i*.4,.12*(abs(i-3.5)),.35*sin(i/7*pi)+rc.uniform(-.1,.1)),nuv,w,u=16,v=10) for i in range(8)],'sobr',w),(0,0,0),w)
bola('nariz',1.0,(0,-8.9,-1.6),lu,L,(1,.7,.8),32,20)
SR=tubo('sorriso',[(-1.5,-8.35,-3.6),(-.6,-8.35,-4.1),(.6,-8.35,-4.1),(1.5,-8.35,-3.6)],.15,pes); SR.parent=L
BL=vazio('bocal',(0,-8.12,-4.0),L); BL.rotation_euler.x=R(24)
bola('bo',1,(0,0,0),mat('bocaF',(.16,.008,.012),.5),BL,(1.5,.35,1),32,20); macio('de',(1.9,.3,.42),(0,-.22,.62),mat('dente',(.92,.9,.82),.3),BL,5); macio('li',(1.4,.35,.5),(0,-.2,-.6),mat('lingua',(.7,.12,.12)),BL,2.5); rosca('la',1,.09,(0,-.06,0),lu,BL,(R(90),0,0),40,8).scale=(1.5,1,1)
nv=mat('nuvem',(.34,.3,.5),1); NU=[]
for x,y,z,e_ in[(-15,50,16,1.5),(16,52,20,1.7),(-20,60,30,2),(20,64,33,2),(-9,38,13.5,.8),(11,39,14.5,.9)]:
    o=por(fundir([bola('n',rc.uniform(.9,1.7),(rc.uniform(-3.5,3.5),rc.uniform(-.6,.6),rc.uniform(-.3,.6)),nv,u=20,v=14) for i in range(12)],'nuv'),(x,y,z),esc=e_); NU.append((o,x))
# ------------------------------------------------ tomada (2 pinos) + gigante no céu
bege=manchas(mat('bege',(.85,.8,.68),.35),(.7,.63,.5),(.87,.82,.7),2); ver=mat('verm',(.8,.06,.04),.3); met=mat('metal',(.7,.6,.35),.25); no(met.node_tree,'BSDF_PRINCIPLED').inputs['Metallic'].default_value=1; cz=mat('cinza',(.25,.24,.24),.4)
T=vazio('tom',(2.6,1,0)); macio('base',(1.3,1.3,.3),(0,0,.13),fer,T,8); macio('cx',(.5,1.7,1.9),(.15,0,1.4),bege,T,8); cil('fur',.55,.1,(-.1,0,1.45),cz,T,(0,R(90),0),seg=40)
for d in(-.2,.2): cil('f',.09,.12,(-.14,d,1.45),pt,T,(0,R(90),0))
for y,z in((-.68,.65),(.68,.65),(-.68,2.15),(.68,2.15)): cil('pf',.06,.06,(-.1,y,z),met,T,(0,R(90),0),seg=12)
G=vazio('plug',(0,0,0)); cil('pl',.33,.6,(0,0,0),ver,G,(0,R(90),0),.4,40); [rosca('an',.36+.012*i,.025,(-.12+.1*i,0,0),ver,G,(0,R(90),0),32) for i in range(3)]
for d in(-.2,.2): cil('pi',.06,.4,(.42,d,0),met,G,(0,R(90),0))
cabo=tubo('cabo',[(0,0,0)]*8,.085,ver)
TG=vazio('gig',(0,80,34)); macio('gx',(30,3,36),(0,0,0),bege,TG,9); macio('gm',(24,1,30),(0,-1.4,0),mat('beg2',(.75,.7,.58),.4),TG,9)
cil('gf',8.5,1,(0,-1.9,0),cz,TG,(R(90),0,0),seg=6)
for x,z in((-4,0),(4,0),(0,-2.4)): cil('gp',1.15,1.2,(x,-2.1,z),pt,TG,(R(90),0,0),seg=40)
for x,z in((0,16.2),(0,-16.2)): cil('gs',.8,.6,(x,-1.7,z),met,TG,(R(90),0,0),seg=32); caixa('gs2',(1.2,.7,.18),(x,-1.75,z),cz,TG,0)
BI=vazio('bil',(6.8,-3.2,-9),TG); BI.rotation_euler=(R(6),R(5),0); caixa('pa',(8.4,.1,7),(0,0,0),mat('papel',(1,.8,.2),.8),BI,0); caixa('fi',(2.6,.14,1),(0,-.03,3.4),mat('fita',(.75,.7,.55),.4),BI,0)
texto('NÃO LIGAR',1.25,(0,-.1,1.2),fer,BI); texto('O SOL!',2.0,(0,-.1,-1.1),mat('verml',(.75,.03,.02),.6),BI)
# ------------------------------------------------ gente
pe=[manchas(mat(f'pele{i}',c,.5),[x*.86 for x in c],c,5) for i,c in enumerate([(.36,.15,.07),(.62,.33,.19),(.2,.08,.04),(.75,.47,.32),(.47,.22,.1)])]
ck=[mat('cabp',(.025,.014,.01),.55),mat('cabr',(.16,.05,.02),.55),mat('cabg',(.6,.6,.62),.6),mat('cabl',(.55,.3,.07),.55)]
J=boneco('leo',pe[0],tecido('camL',(.95,.62,.05)),tecido('jeans',(.04,.13,.4),20),ck[0],mat('tenis',(.8,.06,.05),.5),'cacho',tecido('fxL',(.04,.42,.48)),cachos=240)
C=boneco('cida',pe[1],tecido('camC',(.45,.12,.55)),None,ck[2],mat('chin',(.1,.25,.6),.6),'coque',None,tecido('saiaC',(.45,.12,.55)),seed=3)
LOD[:]=[16,12]; VAR=[]
def pose(P,br=(0,0),abre=6,ca=(0,0),tr=0,pern=0,boca=.35):
    for k,a,d in(('E',br[0],1),('D',br[1],-1)): P['braco'+k].rotation_euler=(R(-a),0,R(0)); P['braco'+k].rotation_euler.y=R(abre*d)
    P['cabeca'].rotation_euler=(R(ca[0]),0,R(ca[1])); P['tronco'].rotation_euler.x=R(tr); P['pernaE'].rotation_euler.x=R(pern); P['pernaD'].rotation_euler.x=R(-pern); P['boca'].scale=(1.2,1,boca)
cam_=[(.8,.15,.1),(.1,.35,.65),(.15,.5,.25),(.9,.45,.08),(.85,.25,.45),(.85,.82,.72),(.3,.2,.6),(.08,.45,.45)]
for i,tp in enumerate(['cacho','longo','chapeu','coque','curto','cacho','curto','longo']):
    sa=tecido(f'sv{i}',cam_[(i+3)%8]) if tp in('longo','coque') else None
    P=boneco(f'v{i}',pe[(i*2+1)%5],tecido(f'cv{i}',cam_[i]),tecido(f'kv{i}',[(.12,.1,.09),(.05,.1,.25),(.3,.2,.1)][i%3]),ck[2 if tp=='coque' else i%4 if i%4!=2 else 0],mat(f'sv_{i%3}',[(.05,.05,.05),(.6,.6,.6),(.35,.15,.05)][i%3]),tp,mat(f'fv{i}',cam_[(i+5)%8],.8) if i%2 else None,sa,seed=i,bigode=ck[2] if tp=='chapeu' else ck[0] if i==4 else None,cachos=70)
    D={}
    for nm,kw in dict(solto={},alto=dict(br=(168,160),abre=14,boca=1.2),palma1=dict(br=(80,80),abre=-22,boca=1.0),palma2=dict(br=(80,80),abre=-2,boca=1.0),baixo=dict(ca=(24,0)),puxa=dict(br=(80,70),abre=-14,tr=-20,pern=20,boca=.9),susto=dict(br=(20,14),abre=26,boca=1.7)).items():
        pose(P,**kw); D[nm]=fundir(desc(P['raiz']),f'{nm}{i}',None,True)
    for o in desc(P['raiz']): bpy.data.objects.remove(o)
    VAR.append(D)
POV=[]; k=0
for y in(4.6,6.4,8.2,9.9):
    for x in range(-7,8,2):
        x=x+rnd.uniform(-.45,.45)+(.8 if y in(6.4,9.9) else 0); 
        if (-5.6<x<-1.4 and y<8) or (-5.6<x<.1 and y<5.6) or abs(x-7.7)<.7: continue
        POV.append((por(VAR[k%8]['solto']),VAR[k%8],x,y+rnd.uniform(-.3,.3),rnd.random())); k=k*5+3 if 0 else k+rnd.choice((1,3,5))
def povo(p,rz=0,pulo=0,q=0,ver_=True):
    for o,D,x,y,f in POV:
        n=p if isinstance(p,str) else p(f); o.data=D[n]; o.location=(x,y,pulo*abs(sin((q*2.2+f)*pi))); o.rotation_euler.z=(rz+R((f-.5)*50)) ; o.hide_render=not ver_
def cabo_de_guerra(q,x0=0):
    for i,(o,D,x,y,f) in enumerate(POV):
        l=1 if i%2 else -1; o.data=D['puxa']; o.location=(l*.62-.1,3.2+i*.42+.12*sin(q*9+f),0); o.rotation_euler.z=pi-l*R(16); o.hide_render=i>13
fais=[(bola('fa',.05,(0,0,0),mat('faisca',(1,.8,.3),.5,25),u=6,v=4),Vector((rnd.uniform(-3.5,.4),rnd.uniform(-2.5,2.5),rnd.uniform(0,3.6)))) for i in range(24)]
terra=mat('terra',(.2,.11,.06),1); PO=[(macio('po',[rnd.uniform(.12,.4)]*3,(0,0,0),terra,None,3),Vector((rnd.uniform(-2.5,2.5),rnd.uniform(-2.5,2.5),rnd.uniform(2,6)))) for i in range(26)]
BU=cil('bur',.9,.04,(2.6,1,.005),mat('buraco',(.02,.012,.01),1),seg=11)
# ------------------------------------------------ luz e céu
def area(n,loc,alvo,e,tam_,c):
    l=bpy.data.lights.new(n,'AREA'); l.energy=e; l.size=tam_; l.color=c; o=bpy.data.objects.new(n,l); s.collection.objects.link(o); mira(o,loc,alvo); return o
def mira(o,p,a): o.location=p; o.rotation_euler=(Vector(a)-Vector(p)).to_track_quat('-Z','Y').to_euler()
AZ=area('azul',(-9,-10,12),(0,4,1),1500,7,(.45,.6,1)); area('contra',(7,9,9),(0,0,1),900,4,(.55,.5,1)); LL=area('luaL',(-14,8,38),(0,44,24),14000,14,(.6,.7,1)); area('cidL',(20,-5,30),(0,24,4),9000,16,(.5,.6,1))
QU=area('quente',(3,-7,6),(0,1,1.4),260,4,(1,.65,.35)); LR=area('luar',(0,33,22),(0,10,0),0,12,(1,.7,.3)); GL=area('gigL',(-24,40,60),(0,80,34),0,16,(.75,.8,1)); CL=area('rost',(0,0,0),(0,0,1),0,1.6,(1,.82,.62))
pf=bpy.data.lights.new('fl','POINT'); pf.shadow_soft_size=.3; pf.color=(1,.85,.5); FL=bpy.data.objects.new('fl',pf); s.collection.objects.link(FL); FL.location=(2.1,.4,1.8)
w=bpy.data.worlds.new('w'); s.world=w; w.use_nodes=True; nt=w.node_tree; bg=no(nt,'BACKGROUND')
tc=nt.nodes.new('ShaderNodeTexCoord'); sp=nt.nodes.new('ShaderNodeSeparateXYZ'); rp=nt.nodes.new('ShaderNodeValToRGB'); e=rp.color_ramp.elements
e[0].position=0; e[0].color=(.42,.2,.42,1); e[1].position=.55; e[1].color=(.012,.02,.13,1); nt.links.new(tc.outputs['Generated'],sp.inputs[0]); nt.links.new(sp.outputs[2],rp.inputs[0]); nt.links.new(rp.outputs[0],bg.inputs[0])
por(fundir([bola('es',rnd.uniform(.1,.28),(rnd.uniform(-70,70),105,rnd.uniform(15,110)),mat('estrela',(1,.95,.85),.5,6),u=6,v=4) for i in range(200)],'estrelas'))
cd=bpy.data.cameras.new('c'); cd.sensor_fit='VERTICAL'; cd.sensor_height=36; cd.clip_end=400; CA=bpy.data.objects.new('c',cd); s.collection.objects.link(CA); s.camera=CA
def cam(p,a,l,foco=None):
    mira(CA,p,a); cd.lens=l; cd.dof.use_dof=foco is not None
    if foco: cd.dof.focus_distance=foco; cd.dof.aperture_fstop=.35
# ------------------------------------------------ controles
def luz(k,flash=0):
    EM(jan).default_value=5*k; EM(lamp).default_value=9*k; EM(lu).default_value=.02+.66*k; EM(crat).default_value=.2*k
    QU.data.energy=260+900*k; LR.data.energy=24000*k; LL.data.energy=14000-11000*k; pf.energy=2600*flash
def rosto(P,boca=(1.3,.35),olhar=(0,0),sob=0,pisca=False,brav=0):
    P['boca'].scale=(boca[0],1,boca[1])
    for p in P['pup']: p.location.x=p.location.x-p.get('dx',0)+olhar[0]*.055; p['dx']=olhar[0]*.055; p.location.z=.47+olhar[1]*.055
    for i,o in enumerate(P['sob']): o.location.z=.75+.045*sob; o.rotation_euler.y=R((-7-brav)*(-1 if i==0 else 1))
    for q in P['palp']: q.hide_render=not pisca
fala=lambda q,v=1: .3+v*.9*abs(sin(q*13))*(.6+.4*sin(q*31))
def leo(x,y,rz=0,z=0,inc=0): J['raiz'].location=(x,y,z); J['raiz'].rotation_euler=(R(inc),0,R(rz))
def cida(x,y,rz=0): C['raiz'].location=(x,y,0); C['raiz'].rotation_euler=(0,0,R(rz))
def lua(fecha=1,ol=(0,0),boca=0,larg=1,sob=0,pup=1,loc=(0,44,24),rx=12,rz=0):
    L.location=loc; L.rotation_euler=(R(rx),0,R(rz))
    for p in PA: p.rotation_euler.x=R(-22+70*fecha)
    for g in PU: g.rotation_euler=(R(ol[1]),0,R(ol[0]))
    for p in PP: p.scale=(pup,pup,1)
    for o in SO: o.location.z=4.1+sob
    SR.hide_render=boca>.05; BL.scale=(larg*max(boca,.001)**.3 if boca>.05 else 0.001,1 if boca>.05 else .001,boca if boca>.05 else .001)
def plug(p,modo='chao',rz=0,q=0):
    G.location=p; G.rotation_euler=(0,0,R(rz)); a=Vector(p)-Vector((.3,0,0)); M=L.location+Vector((0,-3,-8.4))
    if modo=='chao': pts=[a,a+Vector((-.9,0,-.2)),(a.x-1.8,2,.1),(-4,5,.1),(-1,10,.4),(0,20,4.5),(0,33,12),M]
    elif modo=='ligado': pts=[a,a+Vector((-.5,.1,-.3)),(1.5,2.0,.1),(2.4,3.6,.08),(1.2,6,.08),(0,13,2),(0,30,10.5),M]
    else:
        tr=.05*sin(q*40); pts=[a,(1.2,2,1.4+tr),(.1,3.6,1.4),(0,6,1.42-tr),(0,9,1.5+tr),(0,12.5,4.2),(0,28,10),M]
    for c,v in zip(cabo.data.splines[0].points,pts): c.co=(*v,1)
def tomada(loc=(2.6,1,0),rot=(0,0,0),q=-1):
    T.location=loc; T.rotation_euler=rot; BU.hide_render=q<0
    for o,v in PO: o.hide_render=not 0<=q<1.3; o.location=Vector((2.6,1,0))+v*max(q,0)+Vector((0,0,-4.9*max(q,0)**2)); o.rotation_euler=(q*5,q*3,0)
def faisca(q):
    for o,v in fais: o.hide_render=not 0<=q<.55; q_=max(q,0); o.location=Vector((2.3,1,1.45))+v*q_+Vector((0,0,-4.9*q_*q_)); o.scale=(1-min(q_/.55,.95),)*3
def relogio(m): PM.rotation_euler.y=m/60*2*pi; PH.rotation_euler.y=(6+m/60)/12*2*pi
def base():
    luz(0); lua(); relogio(0); tomada(); faisca(-1); povo('solto'); plug((1.5,1,.35)); leo(-1.2,1); cida(30,30); pose(J); pose(C); rosto(J); rosto(C)
    J['tronco'].scale=C['tronco'].scale=(1,1,1); TG.location=(0,80,-60); GL.data.energy=0; CL.data.energy=0; HJ.data.body='HOJE: LÉO'; AM.data.body='AMANHÃ: ?'; bg.inputs[1].default_value=.75; AZ.data.energy=1500
    for o,x in NU: o.location.x=x; o.hide_render=False
    for o in SUL: o.hide_render=True
def rostoluz(p,a,e_=120): mira(CL,p,a); CL.data.energy=e_
def LIG(olho=1,**k): luz(1); lua(olho,**k); plug((2.08,1,1.45),'ligado')
# ------------------------------------------------ PLANOS (t 0..1, q segundos)
def abre(t,q):
    u=E(t,.12,1); c=mix((0,17,23),(0,-17.5,8.5),u); pose(J,(62,62)); plug((-1.2,.05,1.42)); cam(c,mix((0,44,24.5),(0,44,12),u),32)
def relog(t,q): relogio(-1+min(1,LIN(t,.45,.5))); PM.rotation_euler.y+=R(3)*math.exp(-9*max(0,q-1.5))*sin(q*40)*(q>1.5); cam(mix((7.2,-1.5,4.6),(8.9,4.2,6.2),E(t,0,1)),(9.5,8,6.4),36)
def escala(t,q): povo('solto',pi*.9); cam(mix((-3.0,-1.4,2.0),(-3.3,1.9,2.7),E(t,0,1)),(-3.4,6.5,2.5),42); rostoluz((-1,1,5),(-3.4,6.5,2.5),260)
def leo_(t,q):
    a=E(t,.35,.55)-E(t,.8,.95); pose(J,(66+6*a,66+6*a),14,(-14*a,-8*a)); rosto(J,(1.3-.3*a,.35+.8*a),(-.3*a,.8*a),a,.62<t<.67); plug((-1.2,.02,1.45+.08*a)); J['tronco'].scale=(1,1,1+.015*sin(q*5)); cam(mix((-.7,-5,1.7),(-.85,-3.6,1.8),t),(-1.15,1,2.0),42,mix(6,4.6,t)); rostoluz((.8,-3,3.4),(-1.2,1,2.3))
def corre(t,q):
    u=E(t,.16,.72); x=-2.6-.3*sin(LIN(t,0,.16)*pi)+3.75*u; f=u*pi*5; m=0<u<1; am=48*m; z=.2*abs(sin(f))*m; dep=max(0,q-.72*2)
    leo(x,1,90,z,(10 if m else -6 if u==0 else 14*math.exp(-6*dep))); pose(J,(82,82),0); J['pernaE'].rotation_euler.x=R(am*sin(f)); J['pernaD'].rotation_euler.x=R(-am*sin(f)); rosto(J,(1.4,.9),(0,0),-.6,brav=14)
    plug((x+.93,1,1.45+z)); k=.4*E(t,.72,.8); luz(k,math.exp(-7*dep)*(dep>0)*(.6+.4*sin(q*70))); faisca(dep if dep>0 else -1); tr=.12*math.exp(-6*dep)*sin(q*60)*(dep>0)
    cam(mix((-1.9,-5.7,1),(1.1,-4.6,1.0+tr),E(t,0,.7)),mix((-1.9,1,1.6),(1.4,1,1.5+tr),E(t,0,.7)),30); povo('solto' if k<.2 else 'alto')
def acende(t,q): LIG(); luz(.4+.6*E(t,.02,.2)); povo(lambda f:'alto' if t>.12+f*.2 else 'solto',pi,.5*(t>.3),q); leo(1.0,1,90); pose(J,(150,150),14); cam(mix((-1,-9,2.2),(0,-14,6.5),E(t,0,1)),(0,44,15.5),32)
def palmas(t,q): LIG(); leo(1,1,0); pose(J,(150,160),14); povo(lambda f:'palma1' if int(q*9+f*2)%2 else 'palma2',0,.25,q); cam(mix((1.2,-.9,1.7),(.2,.3,1.8),t),(.8,7,1.75),30); rostoluz((1,-1,5),(1,6,1.5),460); J['raiz'].location=(-6,-9,0)
def ninguem(t,q):
    LIG(); povo('baixo',0); leo(0,2.2,0); a=sin(LIN(t,.1,.85)*2*pi); pose(J,(4,4),6,(0,38*a)); rosto(J,(1,.3),(.8*a,0),.8); u=E(t,.0,1); cam(mix((0,-3.4,1.5),(0,-5.2,1.3),u),mix((0,3,2.0),(0,8,5.2),E(t,.35,1)),30); rostoluz((1.5,-2.5,4),(0,3,2),260)
def cida_(t,q): LIG(); povo('baixo',0); leo(-1.0,1.6,58); cida(1.1,1.6,-62); pose(J,(30+25*sin(q*6),8),8,(4,6)); rosto(J,(1.2,fala(q)),(0,.2),.6); pose(C,(8,8),5,(10,0)); rosto(C,(1.1,.25),(0,-.8),-.3); cam(mix((-.4,-4.6,1.8),(.3,-4.2,1.8),t),(0,1.6,1.95),36,5.9); rostoluz((0,-3,4.2),(0,1.6,2),200)
def regra(t,q):
    LIG(); povo('baixo',0); cida(.6,1.6,-6); d=E(t,.45,.55); pose(C,(8,150*d),4,(4,(9*sin(q*11) if t>.55 else 0)+4)); C['bracoD'].rotation_euler.z=R(12*sin(q*11)*(t>.55)); rosto(C,(1.1,fala(q)),(-.1,.0 if t>.4 else -.7),.9 if t>.5 else 0,.38<t<.43,8*d); leo(-9,-9); cam(mix((.5,-3.2,2.1),(.6,-2.3,2.2),E(t,0,1)),(.6,1.6,2.2),46,mix(4.7,3.8,E(t,0,1))); rostoluz((-1.2,-2.5,3.6),(.6,1.6,2.3),110)
def olhei(t,q): LIG(); povo('baixo',0); leo(0,1.6,0); a=E(t,.25,.7); pose(J,(4,4),6,(12-34*a,0)); rosto(J,(1.0,.3+.9*E(t,.7,.85)),(0,-.8+1.8*a),a); cam(mix((0,-1.7,1.7),(0,-1.3,1.5),t),(0,1.6,2.35),44,3.1); rostoluz((.8,-2,4.2),(0,1.6,2.4),90)
def abreolho(t,q):
    f=1-E(t,.42,.52)*.55-E(t,.68,.74)*.62+E(t,.55,.6)*.3-E(t,.62,.66)*.13; LIG(max(f,-.05),sob=1.0*E(t,.66,.76),pup=1.25-.4*E(t,.7,.9)); povo('baixo',0); leo(0,-1.5,180); pose(J,(4,4),6,(-20,0)); cam(mix((0,-9.5,1.1),(0,-7.2,1.0),t),(0,44,17.5),38)
def lados(t,q):
    a=-19*E(t,.05,.1)+42*E(t,.35,.4)-23*E(t,.68,.73); b_=21*E(t,.68,.73); pi_=E(t,.6,.63)-E(t,.64,.68); LIG(.08+.92*pi_-.12*E(t,.7,.74),ol=(a,b_),pup=1-.3*E(t,.74,.8),sob=.8*E(t,.74,.8)); sh=0
    cam(mix((0,13,17),(0,20,19.5),E(t,0,.7)+.0),(0,44,25),42); povo('baixo',ver_=False)
def congela(t,q): LIG(.05,ol=(0,20)); povo('susto',0); leo(0,2,0); pose(J,(20,20),26,(-6,0)); rosto(J,(1.0,1.7),(0,.3),1.3); [setattr(p,'location',p.location) for p in J['pup']]; cam(mix((-2.4,-3.8,1.7),(2.2,-3.6,1.7),E(t,0,1)),(0,4,1.9),32); rostoluz((0,-3,5),(0,4,1.6),420)
def baixinho(t,q): LIG(.1,ol=(0,21),boca=.12+.25*abs(sin(q*7))*E(t,.3,.5),larg=.55,sob=.4); cam(mix((0,14,17),(0,24.5,19.5),E(t,0,1)),mix((0,44,23.5),(0,40,21.5),E(t,0,1)),42)
def horas(t,q): LIG(.12,ol=(0,21),boca=.2+.6*abs(sin(q*8.5))*(t<.8),larg=.75,sob=.9,rz=7*E(t,.1,.5)); cam((0,16+2*t,17.5),(0,44,24),40)
def seisedois(t,q): LIG(.05,ol=(0,20)); relogio(2); leo(.4,1,-14); d=E(t,.1,.3); pose(J,(4,158*d),6+10*d,(-14,8)); rosto(J,(1.1,fala(q,.8)),(.2,.9),.9); povo('susto',0); cam(mix((.2,-3.4,1.5),(.3,-2.8,1.5),t),(.4,1,2.25),36,4.2); rostoluz((-1,-2.5,3.8),(.4,1,2.3),120)
def atrasada(t,q): sh=.16*sin(q*55)*(t>.1); LIG(-.28,ol=(5*sin(q*30),14),boca=.75+.45*abs(sin(q*10)),larg=1.05,sob=1.8,pup=.6,loc=(sh,44,24+.3*sin(q*20)),rz=4*sin(q*18)); cam(mix((0,15,17),(0,19.5,18.5),E(t,0,.3)),(sh*.5,44,23.8),40)
def puxa(t,q): u=E(t,.15,.9); LIG(.0,ol=(0,16),loc=(0,44,24+2.2*u),boca=.35,larg=.8); plug((2.08,1,1.45),'tenso',q=q); tomada(rot=(0,R(-5*u+1.2*sin(q*45)*u),0)); povo('susto',0); leo(-.3,2.2,-60); pose(J,(80,80),0,(0,0),-10); rosto(J,(1.1,1.5),(.8,0),1.2); cam(mix((-1.6,-5.8,1.1),(-.9,-5,1.0),t),(1.0,1,2.6),30); rostoluz((-1,-4,4),(1,1,1.5),220)
def segura(t,q):
    LIG(.0,loc=(0,44,26.2)); plug((2.08,1,1.45),'tenso',q=q); cabo_de_guerra(q); leo(.62,2.4,165); pose(J,(80,70),-14,(0,0),-22,20); rosto(J,(1.5,.9),(0,0),-.5,brav=16)
    for o in SUL: o.hide_render=False
    cam(mix((2.9,11.3,2.9),(2.2,10.9,2.4),t),(.2,5.2,1.35),30); rostoluz((3,10,5),(0,4,1.4),420); AZ.data.energy=2500
def arranca(t,q):
    d=max(0,q-.55); h=min(9,7*d*d+2.2*d); LIG(-.05,loc=(0,44,26.2+h)); k=1-LIN(t,.55,.6)*(.5+.5*sin(q*50)); luz(max(k,.25),math.exp(-6*d)*(d>0)); p=(2.6-1.2*E(d,0,1),1+2.5*d,h)
    rx=(0,R(-6-60*min(d,1)),0) if d else (0,R(-6+3*sin(q*50)),0); tomada(p,rx,d if d else -1); M=Euler(rx).to_matrix()@Vector((-.52,0,1.45)); plug(tuple(Vector(p)+M),'tenso',q=q); G.rotation_euler=rx; faisca(d if d else -1)
    leo(-1.3,.4,-100+10*d); pose(J,(150*min(1,d*4),140*min(1,d*4)),14,(-16*min(1,d*3),0)); rosto(J,(1.1,1.6),(0,.8),1.3); povo('susto',0); tr=.1*math.exp(-4*d)*sin(q*60)*(d>0); cam((-.6,-6.4,1.1+tr),mix((1.6,1,1.8),(1.3,2,4.4),E(d,.05,.8)),30); rostoluz((0,-4,4),(1,1,1.5),220)
def solta(h,lado=0): # tomada pendurada na lua
    M=L.location+Vector((0,-3,-8.4)); p=M+Vector((3.2*sin(lado),0,-7)); tomada(tuple(p),(0,R(90)+lado*.8,0),9); [setattr(o,'hide_render',True) for o,_ in PO]; a=p+Vector((1.4,0,.6)); G.location=a; G.rotation_euler=(0,R(90)+lado*.8,0)
    for i,c in enumerate(cabo.data.splines[0].points): c.co=(*mix(tuple(a+Vector((0,0,.3))),tuple(M),i/7),1)
def apagou(t,q): lua(0,loc=(0,44,36)); solta(0); luz(1-LIN(t,.12,.2) if t<.2 else (.35 if .28<t<.33 else 0)); povo('susto',0); leo(0,-1.5,0); pose(J,(20,20),20,(-4,0)); rosto(J,(1,1.2),(0,.4),1); cam(mix((0,-8,2),(0,-13,4.5),E(t,0,1)),(0,10,4.4),32)
def embora(t,q): z=28+13*t*t+3*t; lua(.0,ol=(18*sin(q*2),8),loc=(0,44,z),sob=.6); luz(.0); EM(lu).default_value=.16; EM(crat).default_value=.06; solta(0,.35*sin(q*3.4)); povo('susto',pi); leo(0,-1.5,180); pose(J,(4,150*E(t,.2,.4)),8,(-20,0)); J['bracoD'].rotation_euler.z=R(16*sin(q*10)); cam((0,-10,1.2),(0,44,22+5*t),32)
def gig(k): TG.location=(0,80,36); GL.data.energy=60000*k; [setattr(o,'hide_render',True) for o,_ in NU]
def outra(t,q): lua(.2,loc=(0,44,33+38*E(t,.05,.75))); EM(lu).default_value=.12; solta(0,.3*sin(q*3)); gig(.35+.65*E(t,.45,.9)); povo('susto',pi); leo(0,-1.5,180); pose(J,(4,4),8,(-22,0)); cam(mix((0,-9.5,1.2),(0,-13,1.4),E(t,0,1)),(0,60,25.5),29)
def maior(t,q): lua(loc=(0,44,140)); solta(0); gig(1); povo('susto',pi); u=1-(1-t)**3; cam(mix((0,-13,1.4),(0,22,22),u),(0,80,34),36)
def bilhete(t,q): lua(loc=(0,44,140)); solta(0); gig(1.1); BI.rotation_euler.x=R(6+3*sin(q*5)); u=E(t,0,.55); cam(mix((0,22,24),(6.2,53,26),u),mix((0,80,34),(6.8,76,27),u),40)
def escala2(t,q): lua(loc=(0,44,140)); solta(0); gig(.6); povo('susto',0); leo(-1.6,1.5,0); a=E(t,.4,.7); pose(J,(4,4),8,(0,-50*a)); rosto(J,(1,.4+1.0*a),(-.9*a,.1),.4+.8*a,.28<t<.34); cam(mix((-1.4,-2.8,1.9),(-1.5,-2.1,2.0),t),(-1.6,1.5,2.2),40,4); rostoluz((.5,-2,3.8),(-1.6,1.5,2.3),130)
def vez(t,q):
    lua(loc=(0,44,140)); solta(0); gig(.6); HJ.data.body='ONTEM: LÉO' ; AM.data.body='AMANHÃ: '+('LÉO' if t>.55 else '?'); povo('susto',0); leo(-1.15,4.9,70 if t<.6 else mix(70,-8,E(t,.6,.7))); b_=E(t,.62,.72); pose(J,(4+150*b_,4+150*b_),10,(-8,0)); rosto(J,(1.2,.5+1.4*b_),(0,0),1.3*b_)
    cam(mix((-2.3,-3.2,2.2),(-2.35,-1.0,2.3),E(t,0,.55)),mix((-2.7,6.5,2.4),(-2.45,6.3,2.2),E(t,.5,.7)),34); rostoluz((-1,.5,5),(-3,6,2.2),300)
FN=dict(abre=abre,relogio=relog,escala=escala,leo=leo_,corre=corre,acende=acende,palmas=palmas,ninguem=ninguem,cida=cida_,regra=regra,olhei=olhei,abreolho=abreolho,lados=lados,congela=congela,baixinho=baixinho,horas=horas,seisedois=seisedois,atrasada=atrasada,puxa=puxa,segura=segura,arranca=arranca,apagou=apagou,embora=embora,outra=outra,maior=maior,bilhete=bilhete,escala2=escala2,vez=vez)
def quadro(f):
    n,(a,d)=next((n,x) for n,x in INICIO.items() if x[0]<=f<x[0]+x[1]); base(); FN[n]((f-a)/max(1,d-1),(f-a)/FPS); return n
if __name__=='__main__':
    arg=sys.argv[1:]; W=int(arg[1]); dst=arg[2]; os.makedirs(dst,exist_ok=True)
    s.render.engine='CYCLES'; cy=s.cycles; cy.samples=int(os.environ.get('AMOSTRAS',6)); cy.use_denoising=True; cy.max_bounces=3; cy.diffuse_bounces=2; cy.glossy_bounces=1; cy.transmission_bounces=0; cy.sample_clamp_indirect=3; cy.device='CPU'; cy.use_light_tree=False; cy.denoising_quality='FAST'; cy.denoising_prefilter='FAST'
    if os.environ.get('GPU'): # GPU=OPTIX|CUDA|HIP|ONEAPI
        p=bpy.context.preferences.addons['cycles'].preferences; p.compute_device_type=os.environ['GPU']; p.get_devices(); [setattr(d,'use',True) for d in p.devices]; cy.device='GPU'
    s.render.use_persistent_data=True; s.render.resolution_x=W; s.render.resolution_y=W*16//9; s.view_settings.view_transform='AgX'; s.view_settings.look='AgX - Punchy'; s.view_settings.exposure=.7
    if arg[0]=='todos': qs=range(1,TOTAL+1)
    elif arg[0]=='amostra': fr=[float(x) for x in arg[3].split(',')]; qs=[a+int((d-1)*x) for a,d in INICIO.values() for x in fr]
    elif arg[0].startswith('plano:'): qs=[f for n in arg[0][6:].split(',') for f in range(INICIO[n][0],sum(INICIO[n]))]
    else: qs=[int(x) for x in arg[0].split(',')]
    print('PRONTO',len(bpy.data.objects),'objetos',flush=True)
    for f in qs:
        fp=os.path.abspath(os.path.join(dst,f'f_{f:04d}.png'))
        if os.path.exists(fp): continue
        n=quadro(f); bpy.context.view_layer.update(); t0=time.time(); s.render.filepath=fp+'.tmp.png'; bpy.ops.render.render(write_still=True); os.replace(fp+'.tmp.png',fp); print('QUADRO',f,n,round(time.time()-t0,1),flush=True)
