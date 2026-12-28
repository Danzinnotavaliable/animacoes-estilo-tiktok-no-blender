"""Versão 2 do kit: malhas fundidas (render mais leve), formas arredondadas, cachos, multidão."""
from kit import *
from kit import _obj
from mathutils import Matrix, Euler
LOD=[40,26]
def macio(n,t,loc,m,pai=None,p=6):
    """caixa bem arredondada, sem facetas"""
    bm=bmesh.new(); bmesh.ops.create_uvsphere(bm,u_segments=LOD[0],v_segments=LOD[1],radius=1)
    for v in bm.verts:
        c=v.co; k=(abs(c.x)**p+abs(c.y)**p+abs(c.z)**p)**(1/p); v.co=Vector((c.x/k*t[0]/2,c.y/k*t[1]/2,c.z/k*t[2]/2))
    return _obj(n,bm,m,loc,pai)
def rosca(n,Rr,r,loc,m,pai=None,rot=(0,0,0),a=12,b=6):
    vs=[((Rr+r*math.cos(j*2*math.pi/b))*math.cos(i*2*math.pi/a),(Rr+r*math.cos(j*2*math.pi/b))*math.sin(i*2*math.pi/a),r*math.sin(j*2*math.pi/b)) for i in range(a) for j in range(b)]
    fs=[(i*b+j,((i+1)%a)*b+j,((i+1)%a)*b+(j+1)%b,i*b+(j+1)%b) for i in range(a) for j in range(b)]
    me=bpy.data.meshes.new(n); me.from_pydata(vs,[],fs); me.shade_smooth(); me.materials.append(m)
    o=bpy.data.objects.new(n,me); bpy.context.scene.collection.objects.link(o); o.location=loc; o.rotation_euler=rot; o.parent=pai; return o
def desc(o): return [o]+[x for c in o.children for x in desc(c)]
def fundir(objs,n,raiz=None,manter=False):
    """junta objetos numa malha só (coordenadas de 'raiz')"""
    V=[];F=[];M=[];S=[];mats=[]
    for o in objs:
        if o.type!='MESH' or o.hide_render: continue
        m=o.matrix_basis.copy(); q=o.parent
        while q and q!=raiz: m=q.matrix_basis@m; q=q.parent
        ix=[]
        for mt in o.data.materials:
            if mt not in mats: mats.append(mt)
            ix.append(mats.index(mt))
        k=len(V); V+=[tuple(m@v.co) for v in o.data.vertices]
        for p in o.data.polygons: F.append([k+i for i in p.vertices]); M.append(ix[p.material_index]); S.append(p.use_smooth)
    me=bpy.data.meshes.new(n); me.from_pydata(V,[],F)
    for x in mats: me.materials.append(x)
    me.polygons.foreach_set('material_index',M); me.polygons.foreach_set('use_smooth',S); me.update()
    if not manter:
        for o in objs: bpy.data.objects.remove(o)
    return me
def por(me,loc=(0,0,0),pai=None,rz=0,esc=1):
    o=bpy.data.objects.new(me.name,me); bpy.context.scene.collection.objects.link(o); o.location=loc; o.parent=pai; o.rotation_euler.z=rz; o.scale=(esc,)*3; return o
def tecido(n,c,esc=15,forca=.3):
    m=mat(n,c,.8)
    if m.get('ok'): return m
    m['ok']=1; nt=m.node_tree; b=no(nt,'BSDF_PRINCIPLED'); L=nt.links.new
    g=nt.nodes.new('ShaderNodeTexCoord'); ws=[]
    for d in('X','Z'):
        w=nt.nodes.new('ShaderNodeTexWave'); w.bands_direction=d; w.inputs['Scale'].default_value=esc; L(g.outputs['Object'],w.inputs['Vector']); ws.append(w)
    a=nt.nodes.new('ShaderNodeMath'); a.operation='MULTIPLY'; L(ws[0].outputs[1],a.inputs[0]); L(ws[1].outputs[1],a.inputs[1])
    k=nt.nodes.new('ShaderNodeBump'); k.inputs['Strength'].default_value=forca; k.inputs['Distance'].default_value=.02; L(a.outputs[0],k.inputs['Height']); L(k.outputs[0],b.inputs['Normal'])
    return m
def manchas(m,c1,c2,esc,alvo=('Base Color',),pos=(.35,.65)):
    nt=m.node_tree; b=no(nt,'BSDF_PRINCIPLED'); g=nt.nodes.new('ShaderNodeTexCoord'); t=nt.nodes.new('ShaderNodeTexNoise'); t.inputs['Scale'].default_value=esc; t.inputs['Detail'].default_value=6
    r=nt.nodes.new('ShaderNodeValToRGB'); e=r.color_ramp.elements; e[0].position=pos[0]; e[1].position=pos[1]; e[0].color=(*c1,1); e[1].color=(*c2,1)
    nt.links.new(g.outputs['Object'],t.inputs['Vector']); nt.links.new(t.outputs[0],r.inputs[0])
    for a in alvo: nt.links.new(r.outputs[0],b.inputs[a])
    return m
def cabelo(tipo,m,c,seed,n=170):
    rnd=random.Random(seed); L=[]
    if tipo=='cacho':
        L.append(macio('h',(.96,.8,.5),(0,.05,.68),m,c))
        for i in range(n):
            a=rnd.uniform(0,2*math.pi); h=rnd.random(); f=1-.4*h*h
            x,y,z=.5*math.cos(a)*f,.45*math.sin(a)*f+.05,.5+.5*h
            if y<-.18 and z<.84: continue
            L.append(rosca('h',rnd.uniform(.06,.1),.032,(x,y,z),m,c,[rnd.uniform(0,3) for _ in'abc'],10,5))
    else:
        L.append(macio('h',(1.0,.72,.62),(0,.1,.66),m,c)); L.append(macio('h',(.98,.9,.26),(0,.0,.88),m,c))
        if tipo=='longo': L.append(macio('h',(1.02,.34,1.0),(0,.34,.32),m,c))
        if tipo=='coque': L.append(macio('h',(.46,.46,.42),(0,.12,1.16),m,c,3)); L.append(rosca('h',.17,.05,(0,.12,1.0),mat('laco',(.9,.1,.3)),c))
        if tipo=='chapeu':
            p=mat('palha',(.75,.5,.18),.8); L.append(cil('h',.78,.05,(0,.02,.88),p,c,seg=32)); L.append(cil('h',.45,.34,(0,.02,1.05),p,c,r2=.36,seg=32)); L.append(cil('h',.46,.09,(0,.02,.95),mat('fitah',(.6,.05,.05)),c,seg=32))
    me=fundir(L,'cabelo',c); return por(me,(0,0,0),c)
def boneco(n,pele,camisa,calca,cab,sap,tipo='cacho',faixa=None,saia=None,seed=1,bigode=None,cachos=170):
    """Olha para -Y. Juntas em J."""
    J={}; r=J['raiz']=vazio(n,(0,0,0)); t=J['tronco']=vazio(n+'t',(0,0,.92),r); fio=mat('linha',(.85,.55,.15),.6); sola=mat('sola',(.85,.84,.8),.6)
    macio('tor',(1,.58,1.0),(0,0,.46),camisa,t)
    if faixa: macio('fx',(1.02,.6,.2),(0,0,.52),faixa,t,10)
    rosca('gola',.27,.045,(0,0,.95),camisa,t,a=20)
    if not saia: macio('cos',(1.02,.6,.13),(0,0,.0),calca,t,10); macio('fiv',(.16,.05,.1),(0,-.3,.0),fio,t)
    else: cil('saia',.72,.72,(0,0,-.26),saia,t,r2=.5,seg=28); rosca('barra',.7,.04,(0,0,-.6),mat('renda',(.9,.88,.85)),t,a=28)
    for s,k in((-1,'E'),(1,'D')):
        p=J['perna'+k]=vazio('p'+k,(.25*s,0,.95),r)
        macio('per',(.47,.5,.84),(0,0,-.42),pele if saia else calca,p)
        if not saia: macio('bar',(.5,.53,.1),(0,0,-.72),calca,p,10); macio('bol',(.03,.2,.2),(.23*s,0,-.18),fio,p)
        macio('sap',(.48,.66,.2),(0,-.07,-.83),sap,p,4); macio('sol',(.5,.7,.07),(0,-.07,-.92),sola,p,8)
        for i in range(3): cil('cad',.018,.24,(0,-.2-.07*i,-.735-.012*i),sola,p,(0,R(90),0),seg=8)
        b=J['braco'+k]=vazio('b'+k,(.7*s,0,.82),t)
        macio('man',(.42,.48,.48),(0,0,-.12),camisa,b); macio('pun',(.44,.5,.07),(0,0,-.33),faixa or camisa,b,10); macio('ant',(.34,.38,.5),(0,0,-.5),pele,b)
        macio('mao',(.32,.36,.24),(0,0,-.8),pele,b,4)
        for i in range(4): macio('ded',(.13,.075,.2),(-.06*s,-.13+.088*i,-.94),pele,b,3)
        macio('pol',(.09,.09,.2),(-.17*s,-.14,-.82),pele,b,3)
    c=J['cabeca']=vazio(n+'c',(0,0,.98),t); macio('cab',(.94,.84,.86),(0,0,.42),pele,c,5)
    pt=mat('pretoF',(.008,.008,.01),.7); br=mat('branco',(.95,.95,.95),.6); ir=mat('iris',(.3,.1,.02),.7)
    J['pup']=[];J['palp']=[];J['sob']=[]; g=(R(90),0,0)
    macio('nar',(.13,.12,.1),(0,-.44,.32),pele,c,2.5)
    for s in(-1,1):
        x=.215*s; macio('ore',(.1,.18,.24),(.48*s,0,.42),pele,c,3)
        cil('aro',.208,.1,(x,-.40,.47),pt,c,g,seg=36); cil('esc',.176,.06,(x,-.425,.47),br,c,g,seg=36)
        p=vazio('pu',(x,-.46,.47),c); J['pup'].append(p)
        cil('iri',.112,.012,(0,0,0),ir,p,g); cil('pre',.066,.02,(0,0,0),pt,p,g); cil('bri',.028,.03,(.035,0,.042),br,p,g,seg=12)
        q=cil('plp',.19,.02,(x,-.482,.47),pele,c,g,seg=36); q.hide_render=True; J['palp'].append(q)
        w=macio('sob',(.27,.07,.065),(x,-.42,.75),cab,c,4); w.rotation_euler.y=R(-7*s); J['sob'].append(w)
    B=J['boca']=vazio('boca',(0,-.415,.17),c); bola('bf',.1,(0,0,0),mat('bocaF',(.16,.008,.012),.5),B,(1,.25,1),20,12)
    macio('den',(.12,.03,.035),(0,-.018,.055),br,B,8); macio('lin',(.1,.03,.05),(0,-.016,-.05),mat('lingua',(.7,.12,.12)),B,2.5); B.scale=(1.2,1,.35)
    if bigode:
        for s in(-1,1): macio('big',(.24,.1,.1),(.1*s,-.44,.255),bigode,c,3).rotation_euler.y=R(18*s)
    J['cab']=cabelo(tipo,cab,c,seed,cachos)
    # junta peças rígidas: menos objetos = quadro mais rápido
    for k in('tronco','cabeca','pernaE','pernaD','bracoE','bracoD','boca'):
        e=J[k]; fixos=[o for o in e.children if o.type=='MESH' and o not in J['palp'] and o not in J['sob']]
        por(fundir(fixos,k,e),(0,0,0),e)
    for p in J['pup']: por(fundir(list(p.children),'pu',p),(0,0,0),p)
    return J
def modelo_casa2(cor,vene,jan,seed,H=1.9):
    rnd=random.Random(seed); raiz=vazio('mc',(0,0,0)); A=lambda *a,**k: caixa(*a,**k)
    tel=[mat(f'telhaA{i}',c,.75) for i,c in enumerate([(.42,.08,.03),(.55,.14,.05),(.33,.055,.025)])]; mad=mat('madeira',(.16,.07,.03),.6); br=mat('caiado',(.8,.76,.68),.7); fol=mat('fol2',(.1,.28,.06),.8)
    A('b',(2.1,1.8,H),(0,0,H/2),cor,raiz,.02); A('rod',(2.16,1.86,.25),(0,0,.12),br,raiz,.02); A('cor',(2.2,1.9,.1),(0,0,H-.03),br,raiz,.02)
    for s in(-1,1):
        a=Vector((0,0,H+.72)); b=Vector((0,s*1.2,H-.02)); q=(a-b).to_track_quat('Z','X').to_euler()
        for i in range(11):
            for j in range(4):
                p=a.lerp(b,(j+.5)/4); o=cil('t',.14,.4,(-1.15+i*.23,p.y,p.z),rnd.choice(tel),raiz,q,.11,8)
    for z,y in((1,-1),(1,1)): pass
    me=bpy.data.meshes.new('ol'); me.from_pydata([(x,y,z) for x in(-1.05,1.05) for y,z in((-1.05,H),(1.05,H),(0,H+.7))],[],[(0,1,2),(3,4,5)]); me.materials.append(cor); por(me,(0,0,0),raiz)
    cil('cu',.13,2.55,(0,0,H+.76),tel[0],raiz,(0,R(90),0),seg=10)
    for fl in range(1 if H<2.5 else 2):
        z=1.2+fl*1.35
        for x in(-.62,.62):
            A('mo',(.56,.06,.72),(x,-.92,z),br,raiz,.015); A('ja',(.44,.08,.6),(x,-.925,z),jan,raiz,0); A('v',(.04,.1,.6),(x,-.93,z),mad,raiz,0); A('h',(.44,.1,.04),(x,-.93,z),mad,raiz,0)
            for s in(-1,1): A('ve',(.2,.05,.68),(x+s*.37,-.95,z),vene,raiz,.015)
            A('fl',(.6,.2,.13),(x,-1.02,z-.45),mad,raiz,.02)
            for i in range(6): bola('f',.07,(x-.25+i*.1,-1.04,z-.35),fol if i%2 else mat(f'flor{seed%3}',[(.9,.1,.25),(1,.6,.05),(.9,.3,.7)][seed%3]),raiz,u=7,v=5)
    A('po',(.42,.08,.95),(0,-.92,.5),mad,raiz,.03); A('pm',(.52,.05,1.02),(0,-.91,.52),br,raiz,.02); bola('mc',.035,(.14,-.98,.5),mat('ouro',(.8,.5,.1),.3),raiz,u=8,v=6); A('deg',(.7,.4,.12),(0,-1.1,.06),br,raiz,.02)
    if seed%2: cil('cx',.38,.5,(.5,.5,H+.85),mat('caixadagua',(.03,.2,.6),.4),raiz,r2=.42)
    else: A('ch',(.3,.3,.8),(-.6,.45,H+.75),mat('tijolo',(.35,.1,.05),.8),raiz,.02)
    fs=[o for o in desc(raiz) if o.type=='MESH']; me=fundir(fs,'casa',raiz); bpy.data.objects.remove(raiz); return me
