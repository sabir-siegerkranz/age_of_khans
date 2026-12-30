"""SVG в PNG без Chrome (resvg).  python3 rast.py вход.svg выход.png масштаб ..."""
import sys, re, resvg_py
for i in range(1, len(sys.argv), 3):
    s = open(sys.argv[i]).read(); w = float(re.search(r'<svg[^>]* width="([\d.]+)"', s)[1]); b = resvg_py.svg_to_bytes(svg_string=s, width=round(w*float(sys.argv[i+2]))); open(sys.argv[i+1], 'wb').write(bytes(b))
