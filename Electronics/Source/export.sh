#!/bin/bash
# From the current KiCad designs, refresh checks, drawings and review packages.
set -eu
cd "$(dirname "$0")/.."
work="$(mktemp -d)"
trap 'rm -rf "$work"' EXIT
for name in Bridge Matrix; do
 (
 cd "$name"
 pcb="$name.kicad_pcb"
 sch="$name.kicad_sch"
 fab="$work/$name"
 mkdir "$fab"
 kicad-cli sch erc --exit-code-violations -o ERC.txt "$sch"
 kicad-cli pcb drc --refill-zones --save-board --schematic-parity --exit-code-violations -o DRC.txt "$pcb"
 kicad-cli sch export pdf -o "$name.pdf" "$sch"
 kicad-cli pcb export gerbers --layers F.Cu,In1.Cu,In2.Cu,B.Cu,F.Mask,B.Mask,F.Paste,B.Paste,F.Silkscreen,B.Silkscreen,Edge.Cuts -o "$fab/" "$pcb"
 kicad-cli pcb export drill --excellon-separate-th -o "$fab/" "$pcb"
 zip -jq "$work/$name-review.zip" "$fab"/*
 mv "$work/$name-review.zip" .
 kicad-cli pcb export pos --format csv --units mm --side both -o Positions.csv "$pcb"
 kicad-cli pcb export pdf --mode-multipage --layers F.Silkscreen,F.Cu,In1.Cu,In2.Cu,B.Cu --common-layers Edge.Cuts --scale 0 -o "$name-Layers.pdf" "$pcb"
 kicad-cli pcb export step -f --subst-models --include-pads -o "$name.step" "$pcb"
 if [ "$name" = Bridge ]; then h=1160; zoom=1.39; else h=1800; zoom=0.85; fi
 # Give the 3D loader a writable cache independent of user preferences.
 mkdir -p "$work/config/10.0/3d"
 HOME="$work/config" KICAD_CONFIG_HOME="$work/config" KICAD_CACHE_HOME="$work/config" XDG_CACHE_HOME="$work/config" kicad-cli pcb render --width 1800 --height "$h" --quality high --zoom "$zoom" --background opaque --rotate '336,0,354' -o "$name.png" "$pcb"
 )
done
