#!/usr/bin/env bash
# Renders brand/src/*.html to brand/out/*.png (headless Chrome), then the finals and concept sheets.
set -e; cd "$(dirname "$0")"; mkdir -p out final
CH="/c/Program Files/Google/Chrome/Application/chrome.exe"; W="$(pwd -W)"
r(){ "$CH" --headless=new --disable-gpu --hide-scrollbars --force-device-scale-factor=$4 --window-size=$2,$3 --virtual-time-budget=8000 --screenshot="$W/$5/$1.png" "file:///$W/src/$1.html" >/dev/null 2>&1; echo "$1 ok"; }
for n in icon-a icon-b icon-c icon-fav; do r $n 1024 1024 1 out; done
for n in poster-1 poster-2 poster-3; do r $n 1240 1754 2 out; done
r sheet-icons 1120 560 1 out; r sheet-posters 1280 740 1 out
# finals
cp out/poster-2.png final/pog-poster-A4.png
cp out/icon-c.png final/pog-icon-1024.png
for s in 512 180; do ffmpeg -hide_banner -loglevel error -y -i out/icon-c.png -vf scale=$s:$s:flags=lanczos final/pog-icon-$s.png; done
ffmpeg -hide_banner -loglevel error -y -i out/icon-fav.png -vf scale=32:32:flags=lanczos final/pog-favicon-32.png
ffmpeg -hide_banner -loglevel error -y -i out/poster-2.png -vf "scale=-1:1350:flags=lanczos,pad=1080:1350:(ow-iw)/2:0:color=0xEDEDED" final/pog-poster-instagram.png
ls -la final
# site icons = concept A (chosen by the user), rendered at 2x for sharp edges
"$CH" --headless=new --disable-gpu --hide-scrollbars --force-device-scale-factor=2 --window-size=1024,1024 --virtual-time-budget=8000 --screenshot="$W/out/icon-a@2x.png" "file:///$W/src/icon-a.html" >/dev/null 2>&1
for s in 1080 400 320; do ffmpeg -hide_banner -loglevel error -y -i out/icon-a@2x.png -vf scale=$s:$s:flags=lanczos final/pog-pfp-$s.png; done
ffmpeg -hide_banner -loglevel error -y -i out/icon-a@2x.png -vf scale=32:32:flags=lanczos ../assets/favicon-32.png
ffmpeg -hide_banner -loglevel error -y -i out/icon-a@2x.png -vf scale=180:180:flags=lanczos ../assets/apple-touch-icon.png
ffmpeg -hide_banner -loglevel error -y -i out/icon-a@2x.png -vf scale=512:512:flags=lanczos ../assets/icon-512.png
