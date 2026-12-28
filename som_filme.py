"""Legenda (filme.ass) e trilha com efeitos (filme.wav) sincronizadas pelo roteiro.py"""
import numpy as np, wave, subprocess
from dublagem import FALAS
from roteiro import *
t=lambda f:"0:%02d:%05.2f"%divmod(f/FPS,60)
FALA_LUA={'horas','atrasada'}
o=open('filme.ass','w'); o.write("""[Script Info]
PlayResX: 1080
PlayResY: 1920
[V4+ Styles]
Format: Name,Fontname,Fontsize,PrimaryColour,OutlineColour,BackColour,Bold,Italic,BorderStyle,Outline,Shadow,Alignment,MarginL,MarginR,MarginV
Style: P,Legenda,96,&H0022F0FF,&H00000000,&H64000000,0,0,1,7,4,5,40,40,0
Style: C,Legenda,96,&H00FFB4F0,&H00000000,&H64000000,0,0,1,7,4,5,40,40,0
Style: L,Legenda,112,&H00FFF2C8,&H00602010,&H64000000,0,0,1,8,4,5,40,40,0
[Events]
Format: Layer,Start,End,Style,Text
""")
lista=[]   # (segundo, palavra, quem)
for arq,ci,cf,pl,at,vel,quem,ps in FALAS:
    b=(INICIO[pl][0]-1)/FPS+at; lista+=[(b+max(0,t0-ci)/vel,p,quem,b+(cf-ci)/vel) for p,t0 in ps]
for k,(x,p,quem,fim) in enumerate(lista):
    y=min(fim+.1,lista[k+1][0]) if k+1<len(lista) else fim+.4
    T=lambda v:"0:%02d:%05.2f"%divmod(v,60)
    o.write("Dialogue: 0,%s,%s,%s,{\\pos(540,1430)\\fscx70\\fscy70\\t(0,70,\\fscx108\\fscy108)\\t(70,130,\\fscx100\\fscy100)}%s\n"%(T(x),T(y),{'lua':'L','cida':'C'}.get(quem,'P'),p))
o.close()
sr=48000; N=int(TOTAL/FPS*sr); mus=np.zeros(N); fx=np.zeros(N); g=np.random.default_rng(1)
P=lambda n,x=0: (INICIO[n][0]-1+INICIO[n][1]*x)/FPS     # segundo dentro do filme
def poe(b,s,x,v=1): i=int(s*sr); x=x[:max(0,N-i)]; b[i:i+len(x)]+=x*v
def lin(d): return np.arange(int(d*sr))/sr
def tom(f,d,k=5,a=.005): x=lin(d); return np.sin(2*np.pi*f*x)*np.minimum(x/a,1)*np.exp(-k*x/d)
def suave(x,n): return np.convolve(x,np.ones(n)/n,'same')
def ruido(d,n=24): return suave(g.normal(size=int(d*sr)),n)
def vento(d): r=ruido(d); return r*np.sin(np.linspace(0,np.pi,len(r)))**2*3
def pancada(f=50,d=.6): x=lin(d); return np.sin(2*np.pi*(f*x+f*.12*(1-np.exp(-x*18))))*np.exp(-6*x/d)+ruido(d,8)*np.exp(-30*x)*.6
def sobe(a,b,d): x=lin(d); return np.sin(2*np.pi*(a*x+(b-a)*x*x/2/d))*np.sin(np.pi*x/d)**1.2
# música por trecho: (início, fim, acordes, passo, caráter)
Hz=lambda m:440*2**((m-69)/12)
AM,F_,C_,G_=[57,60,64,69],[53,57,60,65],[48,55,60,64],[55,59,62,67]; DM,E_=[50,57,62,65],[52,56,59,64]
def musica(a,b,ac,passo,ch):
    s=a; i=0
    while s<b:
        c=ac[int((s-a)/2)%len(ac)]; h=c[[0,2,1,3,2,1][i%6]]
        if ch=='caixinha': poe(mus,s,tom(Hz(h+24),.9)+.35*tom(Hz(h+36),.9,9),.09)
        if ch=='festa': 
            poe(mus,s,tom(Hz(h+12),.35,6)+.3*tom(Hz(h+24),.35,9),.12)
            if i%2==0: poe(mus,s,tom(Hz(c[0]-12),.4,5),.16)
            poe(mus,s,ruido(.05,2)*np.exp(-90*lin(.05)),.05 if i%2 else .02)
        if ch=='tensao': 
            if i%4==0: poe(mus,s,pancada(46,.35),.3)
            if i%4==1: poe(mus,s,pancada(42,.3),.2)
        if ch=='corrida':
            poe(mus,s,tom(Hz(c[0]-12),.16,4)+.4*tom(Hz(c[0]),.16,5),.2); poe(mus,s,ruido(.05,2)*np.exp(-80*lin(.05)),.08)
            if i%4==0: poe(mus,s,pancada(52,.25),.35)
        s+=passo; i+=1
    if ch in('tensao','misterio'):
        x=lin(b-a); e=np.minimum(x/.6,1)*np.minimum((b-a-x)/.4,1); c=ac[0]
        poe(mus,a,sum(np.sin(2*np.pi*Hz(m-12)*x*(1+.0015*np.sin(2*np.pi*.7*x+j))) for j,m in enumerate(c))*e,.045)
musica(0,P('corre'),[AM,F_,C_,E_],.24,'caixinha'); musica(P('corre'),P('acende'),[AM],.14,'corrida'); musica(P('acende'),P('ninguem'),[C_,G_,F_,G_],.2,'festa')
musica(P('ninguem'),P('abreolho'),[AM,DM,E_],.3,'caixinha'); musica(P('abreolho'),P('atrasada'),[[57,60,63,68]],.32,'tensao'); musica(P('atrasada'),P('apagou'),[AM,F_,DM,E_],.14,'corrida')
musica(P('embora'),P('outra'),[AM,F_],.36,'caixinha'); musica(P('outra'),P('escala2'),[[45,52,57,61]],.5,'misterio'); musica(P('escala2'),P('vez',.55),[AM,E_],.24,'caixinha')
# efeitos
for n,_,_ in PLANOS[1:]: poe(fx,max(0,P(n)-.12),vento(.28),.28)
poe(fx,.2,vento(2.4),.12)
for i in range(6): poe(fx,P('relogio')+.1+i*.4,tom(2400 if i%2 else 1900,.05,6),.12)
for i in range(3): poe(fx,P('relogio',.5)+i*.55,tom(523,1.4,4)+.5*tom(1318,1.4,7)+.3*tom(784,1.4,5.4),.2)
c0,cd=P('corre'),INICIO['corre'][1]/FPS
for i in range(5): poe(fx,c0+cd*(.2+.1*i),pancada(90,.13),.35)
x=lin(.5); poe(fx,c0+cd*.72,np.sign(np.sin(2*np.pi*60*x))*np.exp(-6*x)*g.uniform(.2,1,len(x)),.4); poe(fx,c0+cd*.72,pancada(55),.8)
poe(fx,P('acende'),sobe(180,760,1.1),.18)
for i in range(8): poe(fx,P('acende')+.1+i*.06,tom(Hz(72+[0,4,7,12,16,19,24,28][i]),.8,6),.08)
def palmas(s,d,v):
    for k in range(int(d*90)): poe(fx,s+g.uniform(0,d),ruido(.03,3)*np.exp(-160*lin(.03)),v*g.uniform(.3,1))
palmas(P('acende',.35),1.4,.22); palmas(P('palmas'),1.7,.35)
poe(fx,P('regra',.55),tom(1500,.15,5),.15); poe(fx,P('olhei',.25),sobe(300,620,.7),.1)
poe(fx,P('abreolho',.42),sobe(90,60,.4),.35); poe(fx,P('abreolho',.68),pancada(40,1.4),.9); poe(fx,P('abreolho',.68),tom(1760,.6)+tom(1865,.6),.1)
for u in(.05,.35,.6,.65,.68): poe(fx,P('lados',u),sobe(500,900,.12)+tom(1400,.12),.2)
poe(fx,P('lados',.74),pancada(38,1.2),.9)
def voz_lua(n,ini,silabas,v=.5):  # murmúrio grave, sem palavras
    for k,(f,d) in enumerate(silabas):
        x=lin(d); e=np.sin(np.pi*x/d)**.6; p=2*np.pi*(f*x+3*np.sin(2*np.pi*5*x)/6)
        poe(fx,P(n,ini)+sum(q[1]*1.05 for q in silabas[:k]),(np.sin(p)+.6*np.sin(2*p)+.35*np.sin(3*p+1)+.2*np.sin(5*p))*e,v*.35)
# (a lua agora tem voz gravada)
def range_(s,d,v): x=lin(d); poe(fx,s,np.sign(np.sin(2*np.pi*(55+18*np.sin(2*np.pi*2.3*x))*x))*suave(np.abs(g.normal(size=len(x))),200)*np.sin(np.pi*x/d),v)
range_(P('puxa',.1),1.7,.14); range_(P('segura'),2.1,.18)
A=P('arranca')+.55; poe(fx,A,pancada(36,1.6),1.1); poe(fx,A,ruido(1.0,12)*np.exp(-5*lin(1.0)),1.2); poe(fx,A+.05,sobe(200,900,1.0),.16)
poe(fx,P('apagou',.12),sobe(700,60,.5),.3); poe(fx,P('apagou',.28),ruido(.08,2),.2); poe(fx,P('apagou',.45),pancada(34,1.0),.8)
poe(fx,P('embora'),sobe(260,520,1.8),.08); poe(fx,P('outra',.1),sobe(60,130,2.3),.3); poe(fx,P('outra',.7),pancada(32,1.8),.9); poe(fx,P('maior'),sobe(50,170,.9),.4); poe(fx,P('maior',.6),pancada(30,1.6),1.1)
poe(fx,P('bilhete',.5),ruido(.18,3)*np.exp(-20*lin(.18)),.3); poe(fx,P('bilhete',.6),tom(196,.9)+tom(207,.9),.25)
poe(fx,P('vez',.55),pancada(60,.5),.9)
for i,m in enumerate((67,66,65,59)): poe(fx,P('vez',.6)+i*.17,sum(tom(Hz(m-12)*k,.5 if i==3 else .17,3)/k for k in(1,2,3)),.22)
vz=np.zeros(N)
for arq,ci,cf,pl,at,vel,quem,ps in FALAS:
    af=f"atrim={ci}:{cf},asetpts=PTS-STARTPTS,"
    if quem=='lua': af+=f"aresample=48000,asetrate={int(48000*.8)},aresample=48000,atempo={vel/.8:.4f},bass=g=5:f=140,aecho=0.8:0.6:70|150:0.3|0.18,apad=pad_dur=0.5"
    else: af+=f"aresample=48000,atempo={vel},highpass=f=80"
    a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'voz/{arq:02d}.mp3','-af',af,'-ac','1','-ar','48000','-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).astype(float)
    f=min(300,len(a)//4); a[:f]*=np.linspace(0,1,f); a[-f:]*=np.linspace(1,0,f)
    viva=a[np.abs(a)>.02]; a=a*(.13/np.sqrt((viva**2).mean())); poe(vz,(INICIO[pl][0]-1)/FPS+at,a)
import os
if os.environ.get('SEM_VOZ'): vz[:]=0      # SEM_VOZ=1: só música, efeitos e legenda
e=suave((np.abs(vz)>.01).astype(float),9600); e=np.minimum(e*1.6,1)       # abaixa a trilha sob a voz
m=np.tanh(vz*2.6)*.9+np.tanh((mus*1.7*(1-.55*e)+fx*.8*(1-.45*e))*1.1)*.62; m/=abs(m).max()/.88; m[-2400:]*=np.linspace(1,0,2400)
w=wave.open('filme.wav','wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes((m*32767).astype('<i2').tobytes()); w.close(); print('ok',N/sr)
