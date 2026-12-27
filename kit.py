"""Kit reutilizável: personagem de bloco, cidade em ladeira, olhos, materiais."""
import bpy, bmesh, math, random
from mathutils import Vector
R=math.radians
def novo():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    return bpy.context.scene
_m={}
def no(nt,t): return next(x for x in nt.nodes if x.type==t)
def mat(n,c,r=.45,emi=0,bump=0,escala=6):
    if n in _m: return _m[n]
    m=bpy.data.materials.new(n); m.use_nodes=True; nt=m.node_tree; b=no(nt,'BSDF_PRINCIPLED')
    b.inputs['Base Color'].default_value=(*c,1); b.inputs['Roughness'].default_value=r
    if emi: b.inputs['Emission Color'].default_value=(*c,1); b.inputs['Emission Strength'].default_value=emi
    if bump:
        t=nt.nodes.new('ShaderNodeTexNoise'); t.inputs['Scale'].default_value=escala
        k=nt.nodes.new('ShaderNodeBump'); k.inputs['Strength'].default_value=bump
        nt.links.new(t.outputs[0],k.inputs['Height']); nt.links.new(k.outputs[0],b.inputs['Normal'])
    _m[n]=m; return m
def pedras(n,c1,c2,escala):
    m=mat(n,c1,.55); nt=m.node_tree; b=no(nt,'BSDF_PRINCIPLED')
    g=nt.nodes.new('ShaderNodeTexCoord')
    v=nt.nodes.new('ShaderNodeTexVoronoi'); v.feature='DISTANCE_TO_EDGE'; v.inputs['Scale'].default_value=escala
    q=nt.nodes.new('ShaderNodeValToRGB'); e=q.color_ramp.elements
    e[0].position=.02; e[0].color=(*c2,1); e[1].position=.09; e[1].color=(*c1,1)
    k=nt.nodes.new('ShaderNodeBump'); k.inputs['Strength'].default_value=.5
    L=nt.links.new; L(g.outputs['Object'],v.inputs['Vector']); L(v.outputs[0],q.inputs[0])
    L(q.outputs[0],b.inputs['Base Color']); L(q.outputs[0],k.inputs['Height']); L(k.outputs[0],b.inputs['Normal'])
    return m
def _obj(n,bm,m,loc,pai,liso=True):
    me=bpy.data.meshes.new(n); bm.to_mesh(me); bm.free()
    if liso:
        for p in me.polygons: p.use_smooth=True
    o=bpy.data.objects.new(n,me); bpy.context.scene.collection.objects.link(o)
    if m: me.materials.append(m)
    o.location=loc; o.parent=pai; return o
def caixa(n,t,loc,m,pai=None,bis=.06):
    bm=bmesh.new(); bmesh.ops.create_cube(bm,size=1); bmesh.ops.scale(bm,vec=t,verts=bm.verts)
    if bis: bmesh.ops.bevel(bm,geom=bm.edges[:],offset=bis,segments=3,profile=.5,affect='EDGES')
    return _obj(n,bm,m,loc,pai,False)
def bola(n,r,loc,m,pai=None,esc=(1,1,1),u=24,v=14):
    bm=bmesh.new(); bmesh.ops.create_uvsphere(bm,u_segments=u,v_segments=v,radius=r)
    o=_obj(n,bm,m,loc,pai); o.scale=esc; return o
def cil(n,r,h,loc,m,pai=None,rot=(0,0,0),r2=None,seg=24):
    bm=bmesh.new(); bmesh.ops.create_cone(bm,cap_ends=True,segments=seg,radius1=r,radius2=r if r2 is None else r2,depth=h)
    o=_obj(n,bm,m,loc,pai,False); o.rotation_euler=rot; return o
def vazio(n,loc,pai=None):
    o=bpy.data.objects.new(n,None); bpy.context.scene.collection.objects.link(o); o.location=loc; o.parent=pai; return o
def tubo(n,pts,r,m):
    c=bpy.data.curves.new(n,'CURVE'); c.dimensions='3D'; c.bevel_depth=r; c.bevel_resolution=3
    s=c.splines.new('NURBS'); s.points.add(len(pts)-1); s.use_endpoint_u=True; s.order_u=4
    for p,q in zip(s.points,pts): p.co=(*q,1)
    o=bpy.data.objects.new(n,c); bpy.context.scene.collection.objects.link(o); c.materials.append(m); return o
def chave(o,f,**k):
    for a,v in k.items(): setattr(o,a,v); o.keyframe_insert(a,frame=f)

def personagem(n,loc,pele,camisa,calca,cabelo,sapato,faixa=None,seed=1):
    """Olha para -Y. Devolve juntas p/ animar: raiz,tronco,cabeca,bracoE/D,pernaE/D,pupilas,palpebras"""
    J={}; r=J['raiz']=vazio(n,loc); t=J['tronco']=vazio(n+'t',(0,0,.92),r)
    caixa('tor',(1,.55,.95),(0,0,.46),camisa,t,.09)
    if faixa: caixa('fx',(1.012,.562,.2),(0,0,.5),faixa,t,.05)
    for s,k in((-1,'E'),(1,'D')):
        p=J['perna'+k]=vazio('p'+k,(.26*s,0,.95),r)
        caixa('per',(.47,.5,.8),(0,0,-.42),calca,p,.07); caixa('sap',(.49,.64,.2),(0,-.06,-.85),sapato,p,.07)
        b=J['braco'+k]=vazio('b'+k,(.72*s,0,.82),t)
        caixa('man',(.4,.46,.46),(0,0,-.12),camisa,b,.09); caixa('ant',(.36,.4,.45),(0,0,-.5),pele,b,.08)
        bola('mao',.21,(0,0,-.78),pele,b,(1,.95,.9))
    c=J['cabeca']=vazio(n+'c',(0,0,.98),t)
    caixa('cab',(.92,.82,.82),(0,0,.42),pele,c,.2)
    pt=mat('pretoF',(.008,.008,.01),.75); br=mat('branco',(.95,.95,.95),.6); ir=mat('iris',(.3,.1,.02),.75)
    J['pup']=[];J['palp']=[]
    for s in(-1,1):
        x=.215*s; g=(R(90),0,0)
        cil('aro',.205,.05,(x,-.42,.46),pt,c,g,seg=40); cil('esc',.172,.06,(x,-.425,.46),br,c,g,seg=40)
        p=vazio('pu',(x,-.46,.46),c); J['pup'].append(p)
        cil('iri',.115,.012,(0,0,0),ir,p,g); cil('pre',.068,.02,(0,0,0),pt,p,g); cil('bri',.026,.03,(.035,0,.04),br,p,g)
        q=cil('plp',.19,.02,(x,-.482,.46),pele,c,g,seg=40); q.hide_render=True; J['palp'].append(q)
        caixa('sob',(.24,.05,.05),(x,-.42,.73),cabelo,c,.02).rotation_euler.y=R(-8*s)
    J['boca']=bola('boca',.09,(0,-.41,.17),mat('boca',(.25,.02,.03),.4),c,(1.2,.25,.55))
    rnd=random.Random(seed)
    for i in range(95):
        a=rnd.uniform(0,2*math.pi); h=rnd.uniform(.0,1)
        x=.47*math.cos(a)*(1-.35*h*h); y=.42*math.sin(a)*(1-.35*h*h)+.05; z=.55+.4*h
        if y<-.2 and z<.8: continue
        bola('cac',rnd.uniform(.1,.16),(x,y,z),cabelo,c,u=10,v=7)
    return J
def piscar(J,f):
    for q in J['palp']:
        for ff,h in((f-1,True),(f,False),(f+3,True)): q.hide_render=h; q.keyframe_insert('hide_render',frame=ff)

def casa(modelos,loc,rot=0,esc=1):
    r=vazio('casa',loc); r.rotation_euler.z=rot; r.scale=(esc,)*3
    for me,l,ro in modelos:
        o=bpy.data.objects.new('c',me); bpy.context.scene.collection.objects.link(o); o.parent=r; o.location=l; o.rotation_euler=ro
def modelo_casa(cor,janela,seed):
    rnd=random.Random(seed); p=[]
    def add(o): p.append((o.data,tuple(o.location),tuple(o.rotation_euler))); bpy.data.objects.remove(o)
    tel=mat('telha',(.42,.075,.03),.7); tel2=mat('telha2',(.55,.13,.05),.7); mad=mat('madeira',(.16,.07,.03),.6); br=mat('cal',(.8,.76,.68),.7)
    add(caixa('b',(2.1,1.8,1.9),(0,0,.95),cor,bis=.03)); add(caixa('rod',(2.16,1.86,.25),(0,0,.12),br,bis=.02))
    for s in(-1,1):
        for i in range(5):
            add(caixa('t',(2.45,.3,.09),(0,s*(1.05-i*.235),1.93+i*.15),tel if (i+s)%2 else tel2,bis=.03))
            p[-1]=(p[-1][0],p[-1][1],(R(-32*s),0,0))
    add(caixa('cu',(2.5,.2,.14),(0,0,2.68),tel,bis=.05))
    for x in(-.62,.62):
        add(caixa('mo',(.6,.06,.72),(x,-.92,1.2),br,bis=.02)); add(caixa('ja',(.46,.08,.58),(x,-.925,1.2),janela,bis=0))
        add(caixa('v',(.04,.1,.58),(x,-.93,1.2),mad,bis=0)); add(caixa('h',(.46,.1,.04),(x,-.93,1.2),mad,bis=0))
    add(caixa('po',(.42,.08,.95),(0,-.92,.5),mad,bis=.03))
    return p
