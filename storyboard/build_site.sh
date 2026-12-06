#!/bin/bash
# Assemble storyboard/site from index.html and assets, then deploy to Vercel.
#   bash storyboard/build_site.sh
set -e
cd "$(dirname "$0")"
mkdir -p site/thumbs site/look
cp web/animatic.mp4 shots.json site/
cp thumbs/*.jpg site/thumbs/
cp look/*.jpg site/look/
{
  printf '<!doctype html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n'
  printf '<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">\n'
  printf '<meta property="og:title" content="Störtebeker &amp; Co. — Trailer storyboard">\n'
  printf '<meta property="og:image" content="thumbs/KF-8H-2.jpg">\n'
  sed -n '1,/^<\/style>/p' index.html
  printf '</head>\n<body>\n'
  sed -n '/^<\/style>/,$p' index.html | sed 1d
  printf '</body>\n</html>\n'
} > site/index.html
cd site && vercel deploy --prod --yes
