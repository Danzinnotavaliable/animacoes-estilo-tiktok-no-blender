# Guia de estilo: histórias 3D de bloco (TikTok)

Base: 10 dos 12 vídeos enviados (kTor e 54buo estavam indisponíveis). Estudo por imagens; o áudio não foi transcrito.
Medidas marcadas com * são de contagem automática e aproximadas.

| Vídeo | Conta | Views | Duração | Cortes* | Média por plano* |
|---|---|---|---|---|---|
| kfq4 olho parte 1 | eco.geeral | 3,7 mi | 114 s | 78 | 1,4 s |
| uvFx portas | nerdom7 | 1,3 mi | 147 s | 81 | 1,8 s |
| 9Va3 Pregópolis | puserapp | 1,0 mi | 73 s | 26 | 2,7 s |
| DgNB olho parte 2 | eco.geeral | 655 mil | 109 s | 68 | 1,6 s |
| Cxr8 olho parte 3 | eco.geeral | 487 mil | 148 s | 97 | 1,5 s |
| BHDY fio vermelho (2D) | contos.de.palitoo | 425 mil | 139 s | 20 | 6,6 s |
| SWes cantor congelado | jacomino.guardian | 321 mil | 107 s | 68 | 1,5 s |
| uBoA porta fraca | nerdom7 | 287 mil | 132 s | 74 | 1,8 s |
| PFuy porta, sequência | nerdom7 | 126 mil | 132 s | 72 | 1,8 s |
| uA28 olho parte 4 | eco.geeral | 44 mil | 133 s | 70 | 1,9 s |

## História
1. Primeira frase = lugar + regra absurda, dita como normal ("Na minha cidade tem um olho gigante no chão").
2. A imagem do absurdo aparece no primeiro quadro, sem abertura nem logo.
3. Números concretos dão credibilidade (onze cordas, quatro mil pessoas).
4. Rotina cômica em volta do absurdo (senha para o banheiro, casamento na corda).
5. A regra quebra, vem a revelação, e o fim abre um mistério maior para a próxima parte.

## Imagem
- Vertical 9:16, 30 fps nos originais. Personagem de bloco, óculos/olhos enormes, cabelo e roupa com textura.
- Brasil reconhecível: ladeira de casinhas, telha, calçadão, bandeirinha, varal de luz.
- Contraste de escala: gente pequena diante de algo colossal e detalhado.
- Noite azul/roxa com luz laranja; dia com sol quente e sombra longa.

## Câmera e ritmo
- Quase todo plano se move (aproxima, afasta ou acompanha). Alternar geral, médio e detalhe.
- Um plano por ideia da narração, normalmente entre 1,5 e 2 s.

## Legenda e som
- Em quase todos, uma palavra por vez, maiúscula, grossa, amarela com contorno preto, a uns 75% da altura.
- Volume medido em 5 vídeos: entre -12 e -16 LUFS.

## Como produzir com este kit
1. `python -m venv v && v/bin/pip install bpy numpy` (Python 3.13)
2. `v/bin/python cena_lua.py 1,90,148 270 previa` : quadros de teste
3. `v/bin/python cena_lua.py todos 540 quadros` : render (retoma de onde parou)
4. `v/bin/python som_legenda.py && ./montar.sh /caminho/completo/quadros saida.mp4`
5. `v/bin/python cena_lua.py blend` : salva o .blend para abrir no Blender

Para história nova: copiar `cena_lua.py`, reaproveitar `kit.py`, trocar premissa, planos e FALAS.
