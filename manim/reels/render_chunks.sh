#!/bin/bash
# Dựng một reel song song theo đoạn hoạt cảnh rồi nối lại (không mã hoá lại).
# usage: render_chunks.sh file.py Scene out.mp4 "0,12 13,23 ..."   (chỉ số hoạt cảnh của manim -n, gồm cả hai đầu)
# Lấy ranh giới từ log bản nháp: python3 chunk_bounds.py nhap.log 6
set -e
f="$1"; scene="$2"; out="$3"; ranges="$4"; fps="${FPS:-30}"
tmp=$(mktemp -d /tmp/chunks_XXXX); i=0; pids=()
for r in $ranges; do
  manim -qh --frame_rate "$fps" --disable_caching -n "$r" --media_dir "$tmp/m$i" "$f" "$scene" > "$tmp/log$i" 2>&1 &
  pids+=($!); i=$((i+1))
done
for p in "${pids[@]}"; do wait "$p"; done
: > "$tmp/list.txt"
for k in $(seq 0 $((i-1))); do
  v=$(ls "$tmp/m$k"/videos/*/*/"$scene".mp4); echo "file '$v'" >> "$tmp/list.txt"
done
ffmpeg -v error -y -f concat -safe 0 -i "$tmp/list.txt" -c copy "$out"
grep -h "^BEAT" "$tmp"/log* || true
echo "chunks in $tmp"
