# brilho (bloom) + cor + leve nitidez: filtro usado na montagem final
BLOOM="format=gbrp,split[a][b];[b]curves=all='0/0 0.62/0 1/1',gblur=sigma=14[g];[a][g]blend=all_mode=screen:all_opacity=0.75,eq=saturation=1.22:contrast=1.07,vignette=PI/5.5"
