# animacoes-estilo-tiktok-no-blender

Animações verticais 3D em estilo de bloco, feitas no Blender por código.

- `GUIA_DE_ESTILO.md`: o que os vídeos de referência têm em comum e como produzir
- `kit.py`: personagem, casas e materiais reutilizáveis
- `cena_lua.py`: primeira animação, "A lua funciona na tomada"
- `lua_na_tomada.blend`: a mesma cena, para abrir no Blender
- `som_legenda.py`, `montar.sh`, `post.sh`: som, legenda e montagem final
- `legenda.ttf`: Montserrat Black Italic, licença em `legenda-OFL.txt`

## Curta completo (1 minuto)

- `roteiro.py`: falas e duração de cada plano
- `kit2.py`, `filme.py`: cidade, multidão, lua, 28 planos. `python filme.py todos 540 /caminho/quadros` (com placa de vídeo: variável `GPU=OPTIX`, `CUDA`, `HIP` ou `ONEAPI`, ainda não testado)
- `som_filme.py` e depois `./montar_filme.sh /caminho/quadros saida.mp4`: som, legenda e montagem
