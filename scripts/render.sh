cat > scripts/render.sh << 'EOF'
#!/usr/bin/env bash
set -euo pipefail
BLENDER_VERSION="4.2.2"
OS_NAME="linux"
TAR="blender-${BLENDER_VERSION}-${OS_NAME}-x64.tar.xz"
URL="https://download.blender.org/release/Blender${BLENDER_VERSION%.*}/${TAR}"
mkdir -p .cache/blender out
if [ ! -d ".cache/blender/blender-${BLENDER_VERSION}-${OS_NAME}-x64" ]; then
  curl -L "$URL" -o ".cache/blender/${TAR}"
  tar -xJf ".cache/blender/${TAR}" -C ".cache/blender/"
fi
BLENDER_BIN=".cache/blender/blender-${BLENDER_VERSION}-${OS_NAME}-x64/blender"
if [ -f "blender/lente.blend" ]; then
  "$BLENDER_BIN" -b blender/lente.blend -noaudio -f 1 --render-output //out/render_
else
  "$BLENDER_BIN" -b -noaudio -P scripts/ci_check.py -- --output out/render_
fi
echo "Listo. Salida en out/"
