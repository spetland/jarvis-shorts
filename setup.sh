#!/usr/bin/env bash
# Installs the free voice (Kokoro, open source) and Python deps. Safe to run every time.
set -e
pip install -q pocketsphinx onnx kokoro-onnx soundfile numpy pillow 2>&1 | grep -v -i "warning" || true
D="$HOME/.cache/jarvis/tts"; mkdir -p "$D"
B=https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0
[ -s "$D/kokoro-v1.0.onnx" ] || curl -sSL -o "$D/kokoro-v1.0.onnx" "$B/kokoro-v1.0.onnx"
[ -s "$D/voices-v1.0.bin" ]  || curl -sSL -o "$D/voices-v1.0.bin"  "$B/voices-v1.0.bin"
command -v ffmpeg >/dev/null || { echo "ffmpeg missing"; exit 1; }
echo "setup ok"
