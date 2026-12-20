import sys
from PIL import Image

img_path, svg_path, color = sys.argv[1], sys.argv[2], sys.argv[3]

W, H = 300, 340
X0, Y0 = 49 + (390 - W) // 2, 124 + (414 - H) // 2
BAYER = [[0, 8, 2, 10], [12, 4, 14, 6], [3, 11, 1, 9], [15, 7, 13, 5]]

img = Image.open(img_path).convert("RGBA")
img.thumbnail((W, H))
ox = (W - img.width) // 2
oy = (H - img.height) // 2

d = []
for y in range(img.height):
    for x in range(img.width):
        r, g, b, a = img.getpixel((x, y))
        lum = (0.299 * r + 0.587 * g + 0.114 * b) / 255
        v = (a / 255) * (1 - 0.6 * lum)
        if v > (BAYER[y % 4][x % 4] + 0.5) / 16:
            d.append(f"M{X0 + ox + x} {Y0 + oy + y}h1")

group = (
    '<!--logo--><g id="logo" clip-path="url(#visualClip)" shape-rendering="crispEdges">'
    f'<path d="{"".join(d)}" fill="none" stroke="{color}" stroke-width="1"/></g><!--/logo-->'
)

svg = open(svg_path, encoding="utf-8").read()
if "<!--logo-->" in svg:
    a = svg.index("<!--logo-->")
    b = svg.index("<!--/logo-->") + len("<!--/logo-->")
    svg = svg[:a] + svg[b:]
svg = svg.replace("</svg>", group + "</svg>")
open(svg_path, "w", encoding="utf-8").write(svg)
print("listo:", len(d), "puntos")
