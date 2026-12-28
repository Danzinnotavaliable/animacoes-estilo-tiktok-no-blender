FPS=24
# (id, legenda, segundos)
PLANOS=[("abre","NA MINHA CIDADE A LUA FUNCIONA NA TOMADA",3.2),("relogio","TODA NOITE ÀS SEIS EM PONTO ALGUÉM TEM QUE LIGAR",3.0),
("escala","TEM ATÉ ESCALA NA PRAÇA",1.9),("leo","E HOJE ERA A MINHA VEZ",2.0),("corre","EU CORRI ENFIEI O PLUGUE",2.0),
("acende","E A CIDADE ACENDEU INTEIRA",2.3),("palmas","TODO MUNDO BATEU PALMA",1.8),("ninguem","MAS NINGUÉM OLHOU PRA CIMA",2.1),
("cida","PERGUNTEI PRA DONA CIDA POR QUÊ",2.1),("regra","ELA FALOU LIGA MAS NÃO OLHA",2.4),("olhei","AÍ EU OLHEI",1.8),
("abreolho","E A LUA ABRIU O OLHO",2.1),("lados","OLHOU PRUM LADO OLHOU PRO OUTRO E OLHOU PRA MIM",3.4),("congela","A PRAÇA INTEIRA CONGELOU",1.8),
("baixinho","ELA PERGUNTOU BEM BAIXINHO",1.8),("horas","QUE HORAS SÃO?",1.6),("seisedois","EU FALEI SEIS E DOIS",1.8),
("atrasada","ENTÃO EU TÔ ATRASADA!",1.9),("puxa","E COMEÇOU A PUXAR O CABO",2.0),("segura","A CIDADE INTEIRA SEGUROU",2.2),
("arranca","MAS A TOMADA SAIU DO CHÃO",2.0),("apagou","E TUDO APAGOU",1.6),("embora","A LUA FOI EMBORA",2.0),
("outra","E ATRÁS DELA TINHA OUTRA TOMADA",3.0),("maior","MUITO MAIOR",1.5),("bilhete","COM UM BILHETE NÃO LIGAR O SOL",2.8),
("escala2","AÍ EU OLHEI A ESCALA",1.8),("vez","ADIVINHA DE QUEM É A VEZ AMANHÃ",3.0)]
INICIO={};_f=1
for i,_,s in PLANOS: INICIO[i]=(_f,round(s*FPS)); _f+=round(s*FPS)
TOTAL=_f-1
