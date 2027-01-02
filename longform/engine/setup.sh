#!/usr/bin/env bash
# One-time tools for the long films. Safe to run every time.
set -e; cd "$(dirname "$0")"; bash ../../setup.sh
python3 -c "import cv2,scipy,onnxruntime" 2>/dev/null || pip install -q opencv-python-headless scipy onnxruntime
[ -s /usr/share/fonts/opentype/inter/Inter-Medium.otf ] || { apt-get install -y -q fonts-inter >/dev/null 2>&1 || { apt-get update -q >/dev/null 2>&1; apt-get install -y -q fonts-inter >/dev/null; }; }
[ -s /usr/share/fonts/opentype/inter/Inter-Medium.otf ] || { echo "Inter font missing"; exit 1; }
D="$HOME/.cache/jarvis/film"; mkdir -p "$D"; M="$D/isnet-general-use.onnx"; n=$(stat -c %s "$M" 2>/dev/null || echo 0)
[ "$n" = 178648008 ] || { curl -sSL -o "$M.part" https://github.com/danielgatis/rembg/releases/download/v0.0.0/isnet-general-use.onnx; mv "$M.part" "$M"; }
[ "$(stat -c %s "$M")" = 178648008 ] || { echo "cut-out model is incomplete"; exit 1; }
ffmpeg -hide_banner -encoders 2>/dev/null | grep -q libsvtav1 || { echo "ffmpeg has no libsvtav1"; exit 1; }
echo "film setup ok"
