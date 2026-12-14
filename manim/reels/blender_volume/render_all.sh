#!/bin/bash
# Render the toon reel in chunks (resumable): media/parts/p_<start>.mp4
cd "$(dirname "$0")"
B=~/apps/blender-4.5.17-linux-x64/blender
N=$(python3 -c "import json;print(int(round(json.load(open('vo_timings.json'))['total']*30))+1)")
CH=600
mkdir -p media/parts
for ((s=1; s<=N; s+=CH)); do
  e=$((s+CH-1)); [ $e -gt $N ] && e=$N
  out=media/parts/p_$(printf %05d $s).mp4
  [ -s "$out" ] && continue
  $B -b media/volume_toon.blend --python-expr "import bpy; s=bpy.context.scene; s.render.image_settings.file_format='FFMPEG'; s.render.ffmpeg.format='MPEG4'; s.render.ffmpeg.codec='H264'; s.render.ffmpeg.constant_rate_factor='HIGH'; s.render.ffmpeg.audio_codec='NONE'; s.render.filepath='//parts/tmp_'" -s $s -e $e -a > media/render_$s.txt 2>&1
  f=$(ls -t media/parts/tmp_* 2>/dev/null | head -1)
  [ -n "$f" ] && mv "$f" "$out"
  echo "done $s-$e $(date +%T)"
done
echo ALLDONE

