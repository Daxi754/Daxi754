import re
import sys

ruta = sys.argv[1]
s = open(ruta, encoding="utf-8").read()

logo = ""
a = s.find("<!--logo-->")
b = s.find("<!--/logo-->")
if a != -1 and b != -1:
    b += len("<!--/logo-->")
    logo = s[a:b]
    s = s[:a] + "@@LOGO@@" + s[b:]

patron = re.compile(r'<g[^>]*clip-path="url\(#visualClip\)"[^>]*>')
quitados = 0
while True:
    m = patron.search(s)
    if not m:
        break
    i = m.start()
    profundidad = 0
    fin = i
    for t in re.finditer(r'<g\b|</g>', s[i:]):
        profundidad += -1 if t.group() == "</g>" else 1
        if profundidad == 0:
            fin = i + t.end()
            break
    s = s[:i] + s[fin:]
    quitados += 1

s = s.replace("@@LOGO@@", logo)
open(ruta, "w", encoding="utf-8").write(s)
print("retratos quitados:", quitados, "| logo conservado:", bool(logo))
