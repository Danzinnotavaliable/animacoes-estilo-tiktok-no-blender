#!/bin/bash
# uso: ./montar_filme.sh /caminho/quadros saida.mp4
D="$(realpath "$1")"; cd "$(dirname "$0")"
V="format=gbrp,split[a][b];[b]curves=all='0/0 0.66/0 1/1',gblur=sigma=12[g];[a][g]blend=all_mode=screen:all_opacity=0.6,eq=saturation=1.22:contrast=1.05,vignette=PI/7"
ffmpeg -y -loglevel error -framerate 24 -i "$D/f_%04d.png" -i filme.wav -filter_complex "[0:v]$V,scale=1080:1920:flags=lanczos,unsharp=5:5:0.5,ass=filme.ass:fontsdir=.,format=yuv420p[v];[1:a]loudnorm=I=-16:TP=-1.5[a]" -map "[v]" -map "[a]" -c:v libx264 -crf 19 -preset medium -c:a aac -b:a 160k -ar 48000 -shortest -movflags +faststart "$2"
