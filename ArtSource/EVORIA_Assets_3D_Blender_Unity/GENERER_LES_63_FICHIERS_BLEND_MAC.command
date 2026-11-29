#!/bin/bash
cd "$(dirname "$0")"

echo "================================================================="
echo "  EVORIA - Creation automatique des 63 fichiers Blender (.blend) "
echo "================================================================="

BLENDER_BIN=""
CANDIDATES=(
    "/Applications/Blender.app/Contents/MacOS/Blender"
    "$HOME/Applications/Blender.app/Contents/MacOS/Blender"
    "$HOME/Library/Application Support/Steam/steamapps/common/Blender/Blender.app/Contents/MacOS/Blender"
    "$(command -v blender 2>/dev/null)"
)

for c in "${CANDIDATES[@]}"; do
    if [ -n "$c" ] && [ -x "$c" ]; then
        BLENDER_BIN="$c"
        break
    fi
done

if [ -z "$BLENDER_BIN" ]; then
    echo ""
    echo "[INFO] Blender n'a pas ete detecte dans /Applications/Blender.app."
    echo "-> Installez Blender gratuitement depuis https://www.blender.org/download/"
    echo "   puis relancez ce fichier d'un double-clic pour creer les 63 fichiers .blend."
    echo ""
    echo "[BONNE NOUVELLE] Les 63 modeles .fbx et .glb sont DEJA presents dans chaque"
    echo "sous-dossier et peuvent etre glisses immediatement dans Unity !"
    echo ""
    read -p "Appuyez sur Entree pour fermer..."
    exit 1
fi

echo "Blender detecte : $BLENDER_BIN"
echo "Generation des 63 fichiers .blend en cours (environ 15 secondes)..."
echo ""

"$BLENDER_BIN" --background --python generer_tous_les_blend.py

echo ""
echo "SUCCES ! Vos 63 fichiers .blend individuels sont prets dans chaque dossier."
read -p "Appuyez sur Entree pour fermer..."
