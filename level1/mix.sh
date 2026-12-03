#!/bin/bash
# Level 1 v2 mix: voices at the render2.py timeline, music bed, SFX, loudness -14 LUFS.
A=audio
ffmpeg -v error -y \
 -i $A/k1_t.wav -i $A/k2_t.wav -i $A/k3_t.wav -i $A/k4_t.wav -i $A/z1_t.wav -i $A/k5_t.wav -i $A/k6_t.wav \
 -i $A/music.mp3 -i $A/whoosh.mp3 -i $A/ding.mp3 -i $A/impact.mp3 -i $A/scratch.mp3 -i $A/whoosh.mp3 -i $A/ding.mp3 \
 -filter_complex "\
[0]adelay=300|300[v1];[1]adelay=4660|4660[v2];[2]adelay=8450|8450[v3];[3]adelay=11000|11000[v4];\
[4]volume=1.3,adelay=13700|13700[v5];[5]adelay=15450|15450[v6];[6]adelay=19700|19700[v7];\
[v1][v2][v3][v4][v5][v6][v7]amix=inputs=7:normalize=0,volume=1.6[vo];\
[7]atrim=0:22.4,volume=0.30,afade=t=out:st=21.4:d=1.0[mu];\
[8]volume=0.9,adelay=200|200[s1];[9]volume=0.7,adelay=1150|1150[s2];[10]volume=1.0,adelay=13650|13650[s3];\
[11]volume=0.8,adelay=18300|18300[s4];[12]volume=0.8,adelay=20950|20950[s5];[13]volume=0.8,adelay=21200|21200[s6];\
[vo][mu][s1][s2][s3][s4][s5][s6]amix=inputs=8:normalize=0,atrim=0:22.4,loudnorm=I=-14:TP=-1.0:LRA=9[out]" \
 -map "[out]" -ar 48000 -ac 2 mix.wav
