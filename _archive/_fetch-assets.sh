#!/bin/bash
# Downloads jQuery, Font Awesome and the Google fonts so tresnabali.com serves them itself.
# Run once from Terminal:  cd ~/Documents/TresnaBaliClaude && bash _fetch-assets.sh
set -e
cd "$(dirname "$0")"
mkdir -p js css fonts
UA="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"

echo "1/3 jQuery 2.2.4 (minified)..."
curl -fsSL -o js/jquery.min.js https://cdnjs.cloudflare.com/ajax/libs/jquery/2.2.4/jquery.min.js

echo "2/3 Font Awesome 4.7.0..."
curl -fsSL -o css/font-awesome.min.css https://cdnjs.cloudflare.com/ajax/libs/font-awesome/4.7.0/css/font-awesome.min.css
for f in fontawesome-webfont.woff2 fontawesome-webfont.woff fontawesome-webfont.ttf fontawesome-webfont.eot fontawesome-webfont.svg FontAwesome.otf; do
  curl -fsSL -o "fonts/$f" "https://cdnjs.cloudflare.com/ajax/libs/font-awesome/4.7.0/fonts/$f"
done

echo "3/3 Allison + Inter fonts..."
GCSS=$(curl -fsSL -A "$UA" "https://fonts.googleapis.com/css2?family=Allison&family=Inter:wght@300;400;500&display=swap")
export GCSS
python3 - <<'PY'
import os, re, subprocess
css = os.environ["GCSS"]
out, seen = [], {}
for m in re.finditer(r'/\*\s*([a-z-]+)\s*\*/\s*(@font-face\s*\{[^}]*\})', css):
    subset, block = m.group(1), m.group(2)
    url = re.search(r'url\((https://[^)]+)\)', block).group(1)
    name = url.rsplit('/', 1)[-1]
    if name not in seen:
        subprocess.check_call(["curl", "-fsSL", "-o", "fonts/" + name, url])
        seen[name] = True
    out.append("/* %s */\n%s" % (subset, block.replace(url, "/fonts/" + name)))
open("css/fonts.css", "w").write("\n".join(out) + "\n")
print("   saved", len(seen), "font files")
PY
echo "Done. Files saved in js/, css/ and fonts/."
ls -la js/jquery.min.js css/font-awesome.min.css css/fonts.css | awk '{print $5, $9}'
