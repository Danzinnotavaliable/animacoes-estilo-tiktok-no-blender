"""Gera legenda.ass (uma palavra por vez, com 'pop') e som.wav (efeitos sintetizados)."""
import numpy as np, wave
FPS=24
# (texto, quadro inicial, quadro final)
FALAS=[("NA MINHA CIDADE",3,24),("A LUA FUNCIONA NA TOMADA",26,62),("HOJE ERA MINHA VEZ",64,86),("DE LIGAR ELA",88,109),("SÓ QUE NINGUÉM ME AVISOU",112,152),("QUE ELA ACORDA",156,186),("E OLHA PRA GENTE",192,222)]
t=lambda f:"0:%02d:%05.2f"%divmod((f-1)/FPS,60)
o=open('legenda.ass','w')
o.write("""[Script Info]
PlayResX: 1080
PlayResY: 1920
[V4+ Styles]
Format: Name,Fontname,Fontsize,PrimaryColour,OutlineColour,BackColour,Bold,Italic,BorderStyle,Outline,Shadow,Alignment,MarginL,MarginR,MarginV
Style: P,Legenda,92,&H0022F0FF,&H00000000,&H64000000,0,0,1,7,4,5,40,40,0
[Events]
Format: Layer,Start,End,Style,Text
""")
for txt,a,b in FALAS:
    ps=txt.split(); peso=[len(p)+2 for p in ps]; x=a
    for p,w in zip(ps,peso):
        y=x+(b-a)*w/sum(peso)
        o.write("Dialogue: 0,%s,%s,P,{\\pos(540,1400)\\fscx70\\fscy70\\t(0,70,\\fscx108\\fscy108)\\t(70,130,\\fscx100\\fscy100)}%s\n"%(t(x),t(y),p)); x=y
o.close()
sr=48000; N=int(222/FPS*sr); m=np.zeros(N); g=np.random.default_rng(1); T=np.arange(N)/sr
def poe(f,s,v=1):
    i=int((f-1)/FPS*sr); s=s[:max(0,N-i)]; m[i:i+len(s)]+=s*v
def env(d,a=.005,k=5): x=np.arange(int(d*sr))/sr; return x,np.minimum(x/a,1)*np.exp(-k*x/d)
def tom(f,d,k=5): x,e=env(d,k=k); return np.sin(2*np.pi*f*x)*e
def suave(x,n): return np.convolve(x,np.ones(n)/n,'same')
def vento(d): n=int(d*sr); return suave(g.normal(size=n),24)*np.sin(np.linspace(0,np.pi,n))**2*3
# cama musical: caixinha de música em lá menor; vira maior/cheia depois que liga
for i,f in enumerate(range(1,146,9)): 
    h=[440,523.25,659.25,523.25,392,523.25,659.25,783.99][i%8]; poe(f,tom(h,.9)+.3*tom(h*2,.9,8),.10)
for i,f in enumerate(range(156,222,6)):
    h=[523.25,659.25,783.99,1046.5][i%4]; poe(f,tom(h,.9)+.3*tom(h*2,.9,8),.12)
m+=.05*np.sin(2*np.pi*110*T)*(T<145/FPS)+.05*(np.sin(2*np.pi*130.8*T)+np.sin(2*np.pi*196*T))*(T>150/FPS)
poe(1,vento(2.4),.12); poe(60,vento(.3),.35); poe(107,vento(.3),.35); poe(150,vento(.3),.3); poe(185,vento(.3),.35)
for f in(118,124,130,136,142): poe(f,tom(95,.12)+suave(g.normal(size=int(.12*sr)),6)*env(.12)[1]*.5,.4)   # passos
x,e=env(.5,k=4); poe(146,np.sign(np.sin(2*np.pi*60*x))*e*g.uniform(.2,1,len(x)),.45); poe(146,tom(55,.5),.9)  # choque + encaixe
x=np.arange(int(1.1*sr))/sr; poe(149,np.sin(2*np.pi*(180*x+260*x*x))*np.sin(np.pi*x/1.1)**1.5,.22)              # lua ligando
for f in(166,189,198,203): poe(f,tom(1400,.12)+tom(2100,.12),.22)                                             # olhos
poe(203,tom(49,1.2,3),.9)
m=np.tanh(m*1.3); m/=abs(m).max()/.85; m[-1200:]*=np.linspace(1,0,1200)
w=wave.open('som.wav','wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes((m*32767).astype('<i2').tobytes()); w.close()
