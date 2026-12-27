import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from kit import *
s=novo(); rnd=random.Random(4); LIGA=146
# ---------- materiais que acendem
jan=mat('janela',(1,.4,.07),.4,.001); lamp=mat('lampada',(1,.5,.14),.4,.001)
def acende(m,v0,v1,f=LIGA,d=5):
    i=no(m.node_tree,'BSDF_PRINCIPLED').inputs['Emission Strength']
    for ff,v in((1,v0),(f,v0),(f+d,v1)): i.default_value=v; i.keyframe_insert('default_value',frame=ff)
acende(jan,.0,5); acende(lamp,.0,9)
# ---------- chão, ladeira e casas
o=caixa('chao',(80,26,.4),(0,-1,-.2),pedras('pedra',(.33,.27,.24),(.07,.05,.06),1.1),bis=0)
cores=[(.75,.22,.12),(.1,.38,.5),(.8,.5,.1),(.75,.7,.6),(.5,.14,.3),(.18,.42,.2)]
mods=[modelo_casa(mat(f'par{i}',c,.75,bump=.15),jan,i) for i,c in enumerate(cores)]
mato=mat('mato',(.04,.13,.05),.9,bump=.6); 
for r in range(8):
    caixa('deg',(80,4,14),(0,13.5+r*2.9,-7+r*1.25),mato,bis=.1)
    for i in range(-9,10):
        x=i*2.75+(r%2)*1.2+rnd.uniform(-.2,.2)
        if abs(x)<.9 and r<8: continue
        casa(rnd.choice(mods),(x,12.9+r*2.9,r*1.25),rnd.uniform(-.1,.1),rnd.uniform(.9,1.12))
fol=[mat('fol1',(.05,.2,.05),.8),mat('fol2',(.1,.28,.06),.8)]
for i in range(70): bola('arv',rnd.uniform(1.2,2.2),(rnd.uniform(-30,30),37+rnd.uniform(-1,3),9.2+rnd.uniform(0,1)),rnd.choice(fol),u=10,v=7)
# ---------- postes, varal de lâmpadas, bandeirinhas
fer=mat('ferro',(.03,.03,.04),.4); cb=[mat(f'ban{i}',c,.7) for i,c in enumerate([(.9,.1,.08),(1,.65,.03),(.05,.45,.75),(.1,.6,.2),(.85,.15,.5)])]
P=[(-5.5,-2),(-6,5),(6,5),(5.5,-2)]
for x,y in P:
    cil('pos',.09,5.4,(x,y,2.7),fer); bola('lum',.26,(x,y,5.5),lamp)
def varal(a,b,q,n=15,band=False):
    a,b=Vector(a),Vector(b); pts=[a.lerp(b,i/n)-Vector((0,0,q*4*(i/n)*(1-i/n))) for i in range(n+1)]
    tubo('fio',pts,.02,fer)
    for i,p in enumerate(pts[1:-1]):
        if band:
            bm=bmesh.new(); vs=[bm.verts.new(v) for v in((-.17,0,0),(.17,0,0),(.17,0,-.42),(0,0,-.28),(-.17,0,-.42))]; bm.faces.new(vs)
            from kit import _obj; _obj('bd',bm,cb[i%5],p,None,False)
        else: bola('lz',.085,p-Vector((0,0,.09)),lamp,u=10,v=7)
varal((-5.5,-2,5.3),(5.5,-2,5.3),1.0); varal((-6,5,5.3),(6,5,5.3),1.1); varal((-6,5,5.3),(5.5,-2,5.3),1.3,18)
varal((-6,5,4.8),(6,5,4.8),1.2,22,True); varal((-5.5,-2,4.9),(-6,5,4.9),.7,12,True); varal((5.5,-2,4.9),(6,5,4.9),.7,12,True)
# ---------- lua com rosto
lu=mat('lua',(.62,.62,.7),.9,.001,bump=.55,escala=3); i=no(lu.node_tree,'BSDF_PRINCIPLED').inputs['Emission Color']; i.default_value=(1,.6,.13,1)
acende(lu,.02,.62,LIGA+4,9)
L=vazio('L',(0,44,24)); bola('lua',9,(0,0,0),lu,L,u=64,v=40); L.rotation_euler.x=R(12)
crat=mat('cratera',(.36,.36,.44),1,.001,bump=.4,escala=3); acende(crat,.0,.25,LIGA+4,9)
for (a,e,r) in[(-50,35,1.3),(42,48,1.6),(55,-22,1.2),(-38,-42,1.5),(5,62,.9),(-62,-5,.8),(22,-60,1)]:
    v=Vector((math.sin(R(a))*math.cos(R(e)),-math.cos(R(a))*math.cos(R(e)),math.sin(R(e))))
    k=bola('cr',r,v*8.95,crat,L); k.scale.z=.1; k.rotation_euler=v.to_track_quat('Z','Y').to_euler()
bo=mat('olhob',(.9,.88,.84),.15,.12); iri=mat('irisl',(.95,.42,.03),.2,.5); pt=mat('preto',(.01,.01,.012),.2); pes=mat('cilio',(.03,.025,.04),.6)
PU=[];PL=[]
for sx in(-1,1):
    e=vazio('olho',(2.9*sx,-7.6,1.0),L); bola('gl',2.0,(0,0,0),bo,e,u=48,v=32)
    g=vazio('gira',(0,0,0),e); PU.append(g)
    for r,m,d in((1.05,mat('aroi',(.3,.09,.01),.3),0),(.94,iri,.03),(.5,pt,.07)):
        k=bola('ir',2.02+d,(0,0,0),m,g,u=48,v=32)   # calota da íris
        bm=bmesh.new(); bm.from_mesh(k.data); bmesh.ops.delete(bm,geom=[v for v in bm.verts if v.co.z<(2.02+d)*math.cos(math.asin(r/2.1))],context='VERTS'); bm.to_mesh(k.data); bm.free(); k.rotation_euler.x=R(90)
    bola('br',.2,(.45,-1.98,.5),mat('brilho',(1,1,1),.2,3),g)
    p=vazio('palp',(0,0,0),e); PL.append(p)
    k=bola('pal',2.22,(0,0,0),lu,p,u=48,v=32); bm=bmesh.new(); bm.from_mesh(k.data)
    bmesh.ops.delete(bm,geom=[v for v in bm.verts if v.co.z<-.02],context='VERTS'); bm.to_mesh(k.data); bm.free()
    for a in range(-65,66,13): # cílios na borda da pálpebra
        q=cil('ci',.09,1.0,(2.45*math.sin(R(a)),-2.45*math.cos(R(a)),-.15),pes,p,(R(100),0,R(a)),.005,8)
bola('nariz',1.0,(0,-8.9,-1.6),lu,L,(1,.7,.8))
tubo_b=tubo('boca',[(-1.5,-8.35,-3.6),(-.6,-8.35,-4.1),(.6,-8.35,-4.1),(1.5,-8.35,-3.6)],.17,pes); tubo_b.parent=L
for p in PL: # fechada=30° p/ baixo; aberta=-95
    for f,a in((1,48),(LIGA+20,48),(LIGA+26,-22),(LIGA+30,-8),(LIGA+34,-16),(197,-16),(199,45),(203,-20)): chave(p,f,rotation_euler=(R(a),0,0))
for g in PU:
    for f,a in((1,(0,0,0)),(188,(R(-4),0,R(-14))),(193,(R(-4),0,R(12))),(200,(R(-4),0,R(12))),(204,(R(22),0,0)),(222,(R(22),0,0))): chave(g,f,rotation_euler=a)
# ---------- tomada gigante
bege=mat('bege',(.85,.8,.68),.35); ver=mat('verm',(.8,.06,.04),.3); met=mat('metal',(.7,.6,.35),.25); no(met.node_tree,'BSDF_PRINCIPLED').inputs['Metallic'].default_value=1
T=(2.6,1.0,0); caixa('base',(1.2,1.2,.3),(2.6,1,.15),fer); caixa('cx',(.5,1.7,1.9),(2.75,1,1.4),bege,bis=.14); cil('fur',.55,.1,(2.49,1,1.45),mat('cinza',(.25,.24,.24),.4),rot=(0,R(90),0),seg=40)
for d in(-.2,.2): cil('f',.09,.12,(2.45,1+d,1.45),pt,rot=(0,R(90),0))
# ---------- personagem
J=personagem('leo',(-2,1,0),mat('pele',(.36,.15,.07),.5),mat('camisa',(.95,.62,.05),.6,bump=.1,escala=40),mat('jeans',(.04,.15,.45),.7,bump=.15,escala=40),mat('cabelo',(.025,.014,.01),.55),mat('sap',(.85,.85,.85),.5),mat('fxa',(.05,.45,.5),.6))
raiz,tr,ca=J['raiz'],J['tronco'],J['cabeca']
# plugue segue as mãos
G=vazio('plug',(0,0,0)); cil('pl',.33,.6,(0,0,0),ver,G,(0,R(90),0),.4,48); 
for d in(-.2,.2): cil('pi',.06,.4,(.42,d,0),met,G,(0,R(90),0))
cabo=tubo('cabo',[(0,0,0)]*7,.085,ver)
def cabo_em(f,p):
    a=Vector(p)-Vector((.3,0,0)); pts=[a,a+Vector((-.9,0,-.2)),Vector((a.x-1.8,2,.1)),Vector((-4,5,.1)),Vector((-1,10,.4)),Vector((0,30,12)),Vector((0,42,16.5))]
    for q,v in zip(cabo.data.splines[0].points,pts): q.co=(*v,1); q.keyframe_insert('co',frame=f)
br=lambda f,a,b=0: [chave(J['braco'+k],f,rotation_euler=(R(-a),0,R(b*(1 if k=='E' else -1)))) for k in'ED']
def pose(f,x,y=1,z=0,rz=0,inc=0): chave(raiz,f,location=(x,y,z),rotation_euler=(R(inc),0,R(rz)))
# plano 2 (63-108): parado, olha pra câmera, depois pra cima, engole seco
pose(1,-1.2); pose(108,-1.2)
for f in range(63,109,9): chave(tr,f,scale=(1,1,1.0 if (f//9)%2 else 1.025))
br(1,62,14); br(63,62,14); br(84,62,14); br(90,72,14); br(108,68,14)
for f,a in((63,(0,0,0)),(80,(0,0,R(4))),(86,(R(-16),0,R(-10))),(98,(R(-16),0,R(-10))),(103,(R(6),0,0)),(108,(R(6),0,0))): chave(ca,f,rotation_euler=a)
for f,e in((1,(1.2,.25,.4)),(82,(1.2,.25,.4)),(86,(.9,.25,1.3)),(98,(.9,.25,1.3)),(103,(1.5,.25,.25)),(140,(1.5,.25,.25)),(146,(1.6,.25,1.4))): chave(J['boca'],f,scale=e)
piscar(J,72); piscar(J,101)
for f in(1,1): G.keyframe_insert('location',frame=f)
def plug(f,p,rz=0): chave(G,f,location=p,rotation_euler=(0,0,R(rz))); cabo_em(f,p)
plug(1,(1.5,1,.35)); plug(61,(1.5,1,.35)); plug(62,(-1.2,.05,1.42),0); plug(84,(-1.2,.05,1.42)); plug(90,(-1.2,.03,1.55)); plug(109,(-1.2,.03,1.5))
# plano 3 (110-150): corre de lado (vira p/ +X = rz 90) e enfia o plugue
for f in range(110,147):
    t=(f-110)/36; antec=-.35*math.sin(min(t/.22,1)*math.pi) if t<.22 else 0
    u=max(0,(t-.22)/.78); u=u*u*(3-2*u) if u<1 else 1
    x=-2.6+antec+u*3.75; ph=u*math.pi*5; z=abs(math.sin(ph))*.22*(0<u<1)
    pose(f,x,1,z,90,10 if u>0 else -6)
    amp=48*(0<u<1)
    chave(J['pernaE'],f,rotation_euler=(R(amp*math.sin(ph)),0,0)); chave(J['pernaD'],f,rotation_euler=(R(-amp*math.sin(ph)),0,0))
    plug(f,(x+.92,1,1.45+z*(1-u)))
br(109,68,14); br(110,82,14); br(149,82,14); chave(ca,109,rotation_euler=(0,0,0)); chave(tr,150,scale=(1,1,1))
pose(147,1.15,1,0,90,14); pose(151,1.0,1,0,90,-8)
# plano 4 (152-186): de costas olhando a lua
pose(152,-.6,-1.5,0,180); pose(186,-.6,-1.5,0,180)
plug(147,(2.1,1,1.45)); plug(222,(2.1,1,1.45))
br(151,70,14); br(152,8,0); br(168,8,0); br(173,165,-18); br(186,160,-18)
chave(ca,156,rotation_euler=(0,0,0)); chave(ca,166,rotation_euler=(R(-18),0,0))
for k in('pernaE','pernaD'): chave(J[k],150,rotation_euler=(0,0,0))
# corte seco: poses entre planos não interpolam
def seco(o,fs):
    for lay in o.animation_data.action.layers:
        for st in lay.strips:
            for bag in st.channelbags:
                for fc in bag.fcurves:
                    for k in fc.keyframe_points:
                        if round(k.co.x) in fs: k.interpolation='CONSTANT'
for o in(raiz,ca,G,J['bracoE'],J['bracoD']): seco(o,(61,62,108,109,151))
# ---------- faíscas
fa=mat('faisca',(1,.8,.3),.5,25)
for i in range(26):
    q=bola('fa',.05,(2.3,1,1.45),fa,u=6,v=4); v=Vector((rnd.uniform(-3.5,.4),rnd.uniform(-2.5,2.5),rnd.uniform(0,3.6)))
    for f in(1,LIGA-1): chave(q,f,scale=(0,0,0))
    for d in range(0,13,2): t=d/24; chave(q,LIGA+d,location=Vector((2.3,1,1.45))+v*t+Vector((0,0,-4.9*t*t)),scale=(1-d/12,)*3)
# ---------- luz
def area(n,loc,alvo,e,tam,c):
    l=bpy.data.lights.new(n,'AREA'); l.energy=e; l.size=tam; l.color=c; o=bpy.data.objects.new(n,l); s.collection.objects.link(o)
    o.location=loc; o.rotation_euler=(Vector(alvo)-Vector(loc)).to_track_quat('-Z','Y').to_euler(); return o
def anim(l,ks):
    for f,v in ks: l.data.energy=v; l.data.keyframe_insert('energy',frame=f)
area('azul',(-9,-10,12),(0,4,1),1500,7,(.45,.6,1)); area('contra',(7,9,9),(0,0,1),900,4,(.55,.5,1))
LL=area('luaL',(-14,8,38),(0,44,24),14000,14,(.6,.7,1)); area('cidL',(20,-5,30),(0,24,4),9000,16,(.5,.6,1))
anim(area('quente',(3,-7,6),(0,1,1.4),0,4,(1,.65,.35)),((1,260),(LIGA,260),(LIGA+6,1300)))
anim(LL,((1,14000),(LIGA+4,14000),(LIGA+13,5000)))
anim(area('luar',(0,33,22),(0,10,0),0,12,(1,.7,.3)),((1,0),(LIGA+4,0),(LIGA+14,26000)))
pf=bpy.data.lights.new('flash','POINT'); pf.shadow_soft_size=.3; po=bpy.data.objects.new('flash',pf); s.collection.objects.link(po); po.location=(2.1,.4,1.8); pf.color=(1,.85,.5); anim(po,((LIGA-1,0),(LIGA,2600),(LIGA+3,500),(LIGA+5,1500),(LIGA+10,0)))
w=bpy.data.worlds.new('w'); s.world=w; w.use_nodes=True; nt=w.node_tree; bg=no(nt,'BACKGROUND')
tc=nt.nodes.new('ShaderNodeTexCoord'); sp=nt.nodes.new('ShaderNodeSeparateXYZ'); rp=nt.nodes.new('ShaderNodeValToRGB'); e=rp.color_ramp.elements
e[0].position=0; e[0].color=(.42,.2,.42,1); e[1].position=.55; e[1].color=(.012,.02,.13,1)
nt.links.new(tc.outputs['Generated'],sp.inputs[0]); nt.links.new(sp.outputs[2],rp.inputs[0]); nt.links.new(rp.outputs[0],bg.inputs[0]); bg.inputs[1].default_value=.75
est=mat('estrela',(1,.95,.85),.5,6)
for i in range(130): bola('es',rnd.uniform(.1,.24),(rnd.uniform(-60,60),95,rnd.uniform(15,95)),est,u=6,v=4)
# ---------- câmeras: um plano por câmera
def cam(n,lente,ks):
    c=bpy.data.cameras.new(n); c.lens=lente; c.sensor_fit='VERTICAL'; c.sensor_height=36; o=bpy.data.objects.new(n,c); s.collection.objects.link(o)
    o.rotation_mode='QUATERNION'
    for f,p,a in ks: chave(o,f,location=p,rotation_quaternion=(Vector(a)-Vector(p)).to_track_quat('-Z','Y'))
    m=s.timeline_markers.new(n,frame=ks[0][0]); m.camera=o; return o
cam('c1',32,[(1,(0,17,23),(0,44,24)),(26,(0,10,19),(0,44,22)),(62,(0,-17,8.5),(0,44,12.2))])
cam('c2',42,[(63,(-.7,-5.0,1.7),(-1.15,1,1.95)),(109,(-.8,-3.7,1.75),(-1.15,1,2.1))])
cam('c3',30,[(110,(-1.9,-5.7,1.0),(-1.9,1,1.6)),(140,(1.0,-4.9,1.0),(1.2,1,1.5)),(LIGA,(1.1,-4.6,1.0),(1.4,1,1.5)),(LIGA+1,(1.25,-4.5,1.12),(1.5,1,1.38)),(LIGA+3,(1.0,-4.6,.95),(1.3,1,1.6)),(LIGA+5,(1.1,-4.6,1.0),(1.4,1,1.5))])
cam('c4',36,[(152,(-.1,-11.5,1.2),(0,44,16.5)),(187,(-.3,-9.8,1.0),(0,44,18))])
cam('c5',44,[(188,(0,14,17),(0,44,24)),(222,(0,19,19),(0,44,25))])
# ---------- render
s.render.engine='CYCLES'; cy=s.cycles; cy.device='CPU'; cy.samples=12; cy.use_denoising=True; cy.max_bounces=3; cy.diffuse_bounces=2; cy.glossy_bounces=1; cy.transmission_bounces=0; cy.sample_clamp_indirect=3
s.render.use_persistent_data=True; s.render.fps=24; s.frame_start=1; s.frame_end=222
s.view_settings.view_transform='AgX'; s.view_settings.exposure=.45
try: s.view_settings.look='AgX - Punchy'
except Exception as ex: print(ex)
s.render.image_settings.file_format='PNG'
arg=sys.argv[1:]; W=int(arg[1]) if len(arg)>1 else 540
s.render.resolution_x=W; s.render.resolution_y=W*16//9; dst=arg[2] if len(arg)>2 else 'frames'
if arg and arg[0]=='blend': bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath('lua_na_tomada.blend')); sys.exit()
fs=[int(x) for x in arg[0].split(',')] if arg and arg[0]!='todos' else range(1,223)
import time
for f in fs:
    fp=os.path.join(dst,f'f_{f:04d}.png')
    if os.path.exists(fp) and arg[0]=='todos': continue
    s.frame_set(f); s.camera=[m.camera for m in sorted(s.timeline_markers,key=lambda m:m.frame) if m.frame<=f][-1]
    s.render.filepath=os.path.abspath(fp); t=time.time(); bpy.ops.render.render(write_still=True); print('QUADRO',f,round(time.time()-t,1),flush=True)
