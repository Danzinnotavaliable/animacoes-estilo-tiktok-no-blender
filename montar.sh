#!/bin/bash
# uso: ./montar.sh pasta_dos_quadros saida.mp4
cd "$(dirname "$0")"; . ./post.sh
ffmpeg -y -loglevel error -framerate 24 -i "$1/f_%04d.png" -i som.wav -filter_complex "[0:v]$BLOOM,scale=1080:1920:flags=lanczos,unsharp=5:5:0.5,ass=legenda.ass:fontsdir=.,format=yuv420p[v];[1:a]loudnorm=I=-16:TP=-1.5[a]" -map "[v]" -map "[a]" -c:v libx264 -crf 18 -preset medium -c:a aac -b:a 160k -ar 48000 -shortest -movflags +faststart "$2"
