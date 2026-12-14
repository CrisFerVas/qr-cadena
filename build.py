# Genera index.html a partir de src.html, insertando las librerías de libs/.
from pathlib import Path
d = Path(__file__).parent
s = (d / 'src.html').read_text()
s = s.replace('/*QRGEN*/', (d / 'libs/qr.min.js').read_text()).replace('/*JSQR*/', (d / 'libs/jsqr.min.js').read_text())
(d / 'index.html').write_text(s)
print(len(s), 'bytes')
