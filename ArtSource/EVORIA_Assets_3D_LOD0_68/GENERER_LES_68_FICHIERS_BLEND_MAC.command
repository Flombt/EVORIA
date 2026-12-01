#!/bin/bash
cd "$(dirname "$0")"
BLENDER_BIN=""
for c in "/Applications/Blender.app/Contents/MacOS/Blender" "$HOME/Applications/Blender.app/Contents/MacOS/Blender" "$(command -v blender 2>/dev/null)"; do
    if [ -n "$c" ] && [ -x "$c" ]; then BLENDER_BIN="$c"; break; fi
done
if [ -z "$BLENDER_BIN" ]; then
    echo "Blender non detecte dans /Applications/Blender.app. Installez Blender (https://www.blender.org/download/) ou glissez directement les 68 fichiers .fbx dans Unity !"
    read -p "Entree pour fermer..."
    exit 1
fi
"$BLENDER_BIN" --background --python generer_tous_les_blend.py
echo "SUCCES ! Vos 68 fichiers .blend individuels (avec LODGroup Unity) sont prets."
read -p "Entree pour fermer..."
