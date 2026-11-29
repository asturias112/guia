"""Genera el mapa SVG de repetidores y canales del SEPA (dibujo, sin ortofoto).
Datos: «Infraestructura de red de radiocomunicaciones del SEPA» (2-7-2026), apdos. 2 y 2.1."""
import json, math, sys

geo = json.load(open(sys.argv[1]))
out = sys.argv[2]

# num, nombre, zona, lat, lon, semidúplex, simplex, (dx, dy) posición de la etiqueta respecto al punto
REP = [
    (1, 'P. Manteca', 'Belmonte', 43.235842, -6.305450, '10-14', '15-18', (0, 70)),
    (2, 'Turbina', 'Llanes', 43.354214, -4.770228, '20-24', '25-28', (-20, 95)),
    (3, 'Sueve', 'Colunga', 43.431872, -5.242072, '30-34', '35-38', (40, -95)),
    (4, 'Panchón', 'Allande', 43.255814, -6.665928, '40-44', '45-48', (-30, 75)),
    (4, 'Linares', 'Proaza', 43.272786, -6.026872, '40-44', '45-48', (25, -85)),
    (5, 'Fario', 'Siero', 43.429425, -5.597603, '50-54', '55-58', (-10, -95)),
    (6, 'Taranes', 'Ponga', 43.212794, -5.250622, '60-64', '65-68', (70, 70)),
    (7, 'Estoupo', 'Valdés', 43.459953, -6.558375, '70-74', '75-78', (-30, -90)),
    (7, 'Campusas', 'Mieres', 43.195222, -5.835783, '70-74', '75-78', (-60, 85)),
    (8, 'Bobia', 'Vegadeo', 43.378456, -6.946494, '80-84', '85-88', (10, -100)),
    (8, 'Peña Mea', 'Laviana', 43.175242, -5.561219, '80-84', '85-88', (40, 95)),
    (9, 'Peña Cuervo', 'C. de Narcea', 43.091433, -6.567186, '90-94', '95-98', (60, 60)),
    (11, 'Gorfoli', 'Avilés', 43.491628, -5.941744, '110-114', '115-118', (-15, -95)),
    (12, 'Abedul', 'Cudillero', 43.535936, -6.198372, '120-124', '125-128', (-70, -80)),
]

# Colores fuertes, uno por grupo de canales (los repetidores que comparten canales comparten color)
COL = {1: '#C8102E', 2: '#1565C0', 3: '#2E7D32', 4: '#E65100', 5: '#6A1B9A', 6: '#00838F',
       7: '#AD1457', 8: '#283593', 9: '#5D4037', 11: '#00695C', 12: '#827717'}

LON0, LON1, LAT0, LAT1 = -7.22, -4.48, 42.86, 43.70
K = math.cos(math.radians(43.3))
W = 1600
SX = W / ((LON1 - LON0) * K)
H = round((LAT1 - LAT0) * SX)
PAD_TOP, PAD_BOT = 70, 120
HT = H + PAD_TOP + PAD_BOT

def xy(lon, lat):
    return ((lon - LON0) * K * SX, PAD_TOP + (LAT1 - lat) * SX)

def path(pts, close=True):
    s = 'M' + 'L'.join(f'{x:.1f},{y:.1f}' for x, y in (xy(*p) for p in pts))
    return s + ('Z' if close else '')

def centroide(polys):
    # centroide del anillo exterior más grande
    r = max((p[0] for p in polys), key=len)
    a = cx = cy = 0
    for (x1, y1), (x2, y2) in zip(r, r[1:] + r[:1]):
        c = x1 * y2 - x2 * y1
        a += c; cx += (x1 + x2) * c; cy += (y1 + y2) * c
    return (cx / (3 * a), cy / (3 * a)) if a else r[0]

o = []
o.append(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {HT}" font-family="Verdana, DejaVu Sans, sans-serif">')
o.append('<rect width="100%" height="100%" fill="#DCEAF5"/>')
o.append('<text x="800" y="44" text-anchor="middle" font-size="30" font-weight="700" fill="#2F4A68">Repetidores de radio del SEPA · canales por zona</text>')

# Concejos
o.append('<g fill="#F7F4EC" stroke="#C9C2B0" stroke-width="1">')
for c in geo['concejos']:
    d = ''.join(path(r) for p in c['polys'] for r in p)
    o.append(f'<path d="{d}"/>')
o.append('</g>')
# Borde de Asturias
o.append('<g fill="none" stroke="#6D6E71" stroke-width="2.2" stroke-linejoin="round">')
for a in geo['borde']:
    o.append(f'<path d="{path(a, False)}"/>')
o.append('</g>')
# Nombres de concejo, discretos
o.append('<g font-size="11" fill="#9A9486" text-anchor="middle">')
for c in geo['concejos']:
    x, y = xy(*centroide(c['polys']))
    o.append(f'<text x="{x:.0f}" y="{y:.0f}">{c["nombre"]}</text>')
o.append('</g>')

# Repetidores: líneas guía, puntos y etiquetas
for n, nom, zona, lat, lon, sd, sx, (dx, dy) in REP:
    x, y = xy(lon, lat)
    lx, ly = x + dx, y + dy
    col = COL[n]
    o.append(f'<line x1="{x:.0f}" y1="{y:.0f}" x2="{lx:.0f}" y2="{ly:.0f}" stroke="{col}" stroke-width="3"/>')
for n, nom, zona, lat, lon, sd, sx, (dx, dy) in REP:
    x, y = xy(lon, lat)
    col = COL[n]
    # torre: triángulo con punto
    o.append(f'<g transform="translate({x:.0f},{y:.0f})">'
             f'<circle r="13" fill="#fff" stroke="{col}" stroke-width="4"/>'
             f'<path d="M0,-7 L5,6 L-5,6Z" fill="{col}"/></g>')
for n, nom, zona, lat, lon, sd, sx, (dx, dy) in REP:
    x, y = xy(lon, lat)
    lx, ly = x + dx, y + dy
    col = COL[n]
    base = int(sd.split('-')[0])          # canal x0
    c0, c1, c5 = base, base + 1, base + 5  # x0 grande; x1 semidúplex y x5 simplex debajo
    w = 150 if base >= 100 else 136
    o.append(f'<g transform="translate({lx:.0f},{ly:.0f})">'
             f'<rect x="{-w/2}" y="-44" width="{w}" height="92" rx="12" fill="{col}" stroke="#fff" stroke-width="3"/>'
             f'<text y="-24" text-anchor="middle" font-size="14" fill="#fff" opacity=".95">{n} · {nom}</text>'
             f'<text y="18" text-anchor="middle" font-size="44" font-weight="700" fill="#fff">{c0}</text>'
             f'<text y="39" text-anchor="middle" font-size="14" fill="#fff"><tspan font-weight="700">{c1}</tspan> SD · <tspan font-weight="700">{c5}</tspan> S</text>'
             f'</g>')

# Leyenda
ly = PAD_TOP + H + 30
o.append(f'<g transform="translate(40,{ly})" font-size="17" fill="#1F2933">'
         f'<rect x="0" y="0" width="110" height="64" rx="10" fill="#2F4A68"/>'
         f'<text x="55" y="34" text-anchor="middle" font-size="30" font-weight="700" fill="#fff">10</text>'
         f'<text x="55" y="54" text-anchor="middle" font-size="12" fill="#fff">11 SD · 15 S</text>'
         f'<text x="130" y="26">Número grande: canal <tspan font-weight="700">CECOP</tspan> (acabado en 0).</text>'
         f'<text x="130" y="52">Debajo: <tspan font-weight="700">semidúplex</tspan> (en 1, SD) y <tspan font-weight="700">simplex</tspan> (en 5, S). Mismo color = mismos canales.</text>'
         f'</g>')
o.append(f'<text x="{W-30}" y="{HT-18}" text-anchor="end" font-size="13" fill="#6D6E71">Fuente: Infraestructura de red de radiocomunicaciones del SEPA (2-7-2026). Límites: es-atlas (IGN).</text>')
o.append('</svg>')
open(out, 'w').write('\n'.join(o))
print(W, HT)
