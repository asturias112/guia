"""Mapa SVG de los 19 parques del SEPA con su número de indicativo y las 5 zonas.
Asignación concejo → zona hecha a mano a partir del mapa de parques del SEPA (orientativa).
Gijón y Oviedo quedan en blanco, como en el mapa de referencia."""
import json, math, sys

geo = json.load(open(sys.argv[1]))
out = sys.argv[2]

ZONAS = {  # id: (nombre, color relleno, color fuerte, indicativos de jefe de zona)
    'OR': ('Oriental', '#8EE6F2', '#0E8FA3', 'Z-1 · Z-2'),
    'CO': ('Centro-oriental', '#F8B9C6', '#C2416A', 'Z-3 · Z-4'),
    'CC': ('Centro-occidental', '#E6A2F2', '#8E2DA8', 'Z-5 · Z-6'),
    'NO': ('Noroccidental', '#F9B45A', '#C46A00', 'Z-7 · Z-8'),
    'SO': ('Suroccidental', '#A6E58F', '#3D8F22', 'Z-9 · Z-10'),
}
CONCEJO_ZONA = {
    'OR': ['Llanes', 'Ribadedeva', 'Peñamellera Alta', 'Peñamellera Baja', 'Cabrales', 'Onís', 'Cangas de Onís',
           'Amieva', 'Ponga', 'Parres', 'Ribadesella', 'Caravia', 'Colunga', 'Villaviciosa', 'Cabranes', 'Piloña',
           'Nava', 'Sariego'],
    'CO': ['Siero', 'Noreña', 'Llanera', 'Bimenes', 'Langreo', 'San Martín del Rey Aurelio', 'Laviana', 'Sobrescobio',
           'Caso', 'Aller', 'Lena', 'Mieres', 'Riosa', 'Morcín', 'Ribera de Arriba'],
    'CC': ['Avilés', 'Castrillón', 'Corvera de Asturias', 'Gozón', 'Carreño', 'Illas', 'Las Regueras', 'Candamo',
           'Soto del Barco', 'Muros de Nalón', 'Pravia', 'Cudillero', 'Salas', 'Grado', 'Yernes y Tameza',
           'Santo Adriano', 'Proaza', 'Teverga', 'Quirós', 'Belmonte de Miranda', 'Somiedo'],
    'NO': ['Valdés', 'Navia', 'Coaña', 'El Franco', 'Tapia de Casariego', 'Castropol', 'Vegadeo', 'San Tirso de Abres',
           'Taramundi', 'Santa Eulalia de Oscos', 'Villanueva de Oscos', 'San Martín de Oscos', 'Boal', 'Illano',
           'Villayón', 'Pesoz', 'Grandas de Salime'],
    'SO': ['Tineo', 'Allande', 'Cangas del Narcea', 'Ibias', 'Degaña'],
}
ZONA_DE = {c: z for z, cs in CONCEJO_ZONA.items() for c in cs}

# n, nombre, zona, lat, lon (ubicación aproximada del parque), (dx, dy) del rótulo
PARQUES = [
    (1, 'Llanes', 'OR', 43.420, -4.755, (0, -62)),
    (2, 'Cangas de Onís', 'OR', 43.351, -5.129, (0, 66)),
    (3, 'Piloña', 'OR', 43.347, -5.365, (0, 66)),
    (4, 'Villaviciosa', 'OR', 43.481, -5.435, (0, -62)),
    (5, 'La Morgal', 'CO', 43.432, -5.830, (0, -62)),
    (6, 'Mieres', 'CO', 43.250, -5.776, (-62, 58)),
    (7, 'SMRA', 'CO', 43.276, -5.635, (40, 62)),
    (8, 'Caso', 'CO', 43.190, -5.370, (0, 66)),
    (9, 'Avilés', 'CC', 43.556, -5.924, (0, -62)),
    (10, 'Pravia', 'CC', 43.492, -6.110, (-30, -62)),
    (11, 'Grado', 'CC', 43.388, -6.072, (0, 66)),
    (12, 'Proaza', 'CC', 43.250, -6.020, (0, 66)),
    (13, 'Somiedo', 'CC', 43.095, -6.255, (0, 66)),
    (14, 'Valdés', 'NO', 43.540, -6.535, (0, -62)),
    (15, 'Barres', 'NO', 43.525, -7.030, (0, -62)),
    (16, 'Grandas', 'NO', 43.215, -6.877, (-100, 0)),
    (17, 'Tineo', 'SO', 43.335, -6.415, (0, 66)),
    (18, 'Cangas del Narcea', 'SO', 43.177, -6.550, (0, 66)),
    (19, 'Ibias', 'SO', 43.035, -6.875, (0, 66)),
]

LON0, LON1, LAT0, LAT1 = -7.22, -4.48, 42.86, 43.70
K = math.cos(math.radians(43.3))
W = 1600
SX = W / ((LON1 - LON0) * K)
H = round((LAT1 - LAT0) * SX)
TOP, BOT = 80, 150
HT = H + TOP + BOT

def xy(lon, lat):
    return ((lon - LON0) * K * SX, TOP + (LAT1 - lat) * SX)

def path(pts, close=True):
    s = 'M' + 'L'.join(f'{x:.1f},{y:.1f}' for x, y in (xy(*p) for p in pts))
    return s + ('Z' if close else '')

o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {HT}" font-family="Verdana, DejaVu Sans, sans-serif">',
     '<rect width="100%" height="100%" fill="#FFFFFF"/>',
     '<text x="800" y="50" text-anchor="middle" font-size="32" font-weight="700" fill="#2F4A68">Parques del SEPA · número de indicativo y zonas</text>']

sin_zona = []
o.append('<g stroke="#FFFFFF" stroke-width="1.4" stroke-linejoin="round">')
for c in geo['concejos']:
    z = ZONA_DE.get(c['nombre'])
    if z is None:
        sin_zona.append(c['nombre'])
    fill = ZONAS[z][1] if z else '#FFFFFF'
    d = ''.join(path(r) for p in c['polys'] for r in p)
    o.append(f'<path d="{d}" fill="{fill}"/>')
o.append('</g>')
o.append('<g fill="none" stroke="#2B2B2B" stroke-width="2.6" stroke-linejoin="round">')
for a in geo['borde']:
    o.append(f'<path d="{path(a, False)}"/>')
o.append('</g>')

# Rótulos (línea + caja con nombre)
for n, nom, z, lat, lon, (dx, dy) in PARQUES:
    x, y = xy(lon, lat)
    lx, ly = x + dx, y + dy
    o.append(f'<line x1="{x:.0f}" y1="{y:.0f}" x2="{lx:.0f}" y2="{ly:.0f}" stroke="#2F4A68" stroke-width="2"/>')
for n, nom, z, lat, lon, (dx, dy) in PARQUES:
    x, y = xy(lon, lat)
    lx, ly = x + dx, y + dy
    w = max(70, len(nom) * 11.5 + 22)
    o.append(f'<g transform="translate({lx:.0f},{ly:.0f})"><rect x="{-w/2:.0f}" y="-15" width="{w:.0f}" height="30" rx="7" '
             f'fill="#2F4A68"/><text y="6" text-anchor="middle" font-size="16" font-weight="700" fill="#fff">'
             f'{nom.upper()}</text></g>')
# Número del parque
for n, nom, z, lat, lon, _ in PARQUES:
    x, y = xy(lon, lat)
    col = ZONAS[z][2]
    o.append(f'<g transform="translate({x:.0f},{y:.0f})"><circle r="27" fill="#FFE600" stroke="{col}" stroke-width="5"/>'
             f'<text y="10" text-anchor="middle" font-size="28" font-weight="700" fill="#1F2933">{n}</text></g>')

# Leyenda de zonas
ly = TOP + H + 30
bw = (W - 80) / 5
for i, zid in enumerate(['OR', 'CO', 'CC', 'NO', 'SO']):
    nom, fill, fuerte, zz = ZONAS[zid]
    nums = [p[0] for p in PARQUES if p[2] == zid]
    x = 40 + i * bw
    o.append(f'<g transform="translate({x:.0f},{ly})">'
             f'<rect width="{bw-14:.0f}" height="96" rx="12" fill="{fill}" stroke="{fuerte}" stroke-width="3"/>'
             f'<text x="{(bw-14)/2:.0f}" y="28" text-anchor="middle" font-size="18" font-weight="700" fill="#1F2933">{nom}</text>'
             f'<text x="{(bw-14)/2:.0f}" y="58" text-anchor="middle" font-size="24" font-weight="700" fill="{fuerte}">{zz}</text>'
             f'<text x="{(bw-14)/2:.0f}" y="84" text-anchor="middle" font-size="15" fill="#1F2933">Parques {nums[0]} a {nums[-1]}</text>'
             f'</g>')
o.append('</svg>')
open(out, 'w').write('\n'.join(o))
print('sin zona:', sin_zona)
