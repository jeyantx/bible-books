# Ezekiel 1 map: Jerusalem -> Babylon (617 B.C.E.), the exiles by the river Chebar at Tel-abib (613 vision).
# Same approach and CSS classes as tools/galatians1_map.py. Prints the inline <svg>.
# Coordinates: approximate lon/lat. Chebar = probably the canal past Nippur (it-1 "Chebar"; exact place unknown);
# Tel-abib's exact location is unknown (it-2 "Tel-abib") — drawn with a "?".
LON0, LON1, LAT0, LAT1 = 33.6, 48.3, 29.75, 37.35
W = 880
SX = W / (LON1 - LON0)
SY = SX / 0.84            # rough cos(33°) correction
H = round((LAT1 - LAT0) * SY)
def P(lon, lat): return (round((lon - LON0) * SX, 1), round((LAT1 - lat) * SY, 1))
def pts(l): return ' '.join(f'{x},{y}' for x, y in (P(*p) for p in l))
def path(l): return 'M' + ' L'.join(f'{x},{y}' for x, y in (P(*p) for p in l))

# Mediterranean (everything west of the Levant coast)
med = [(LON0, 37.35), (36.2, 37.35), (36.17, 36.6), (35.95, 36.85), (35.6, 36.6), (35.9, 36.2), (35.8, 35.85), (35.78, 35.52),
       (35.9, 35.2), (35.84, 34.43), (35.5, 33.9), (35.37, 33.56), (35.2, 33.27), (35.0, 32.85), (34.9, 32.5), (34.75, 32.05),
       (34.55, 31.65), (34.45, 31.5), (34.2, 31.3), (33.8, 31.13), (LON0, 31.08)]
gulf = [(47.9, 29.75), (48.0, 29.95), (48.3, 29.95), (48.3, 29.75)]
euphrates = [(37.9, 37.35), (38.0, 36.83), (38.2, 36.3), (39.0, 35.95), (40.14, 35.33), (40.9, 34.45), (41.9, 34.15), (42.83, 33.64),
             (43.78, 33.35), (44.1, 33.0), (44.42, 32.54), (44.6, 32.05), (45.2, 31.6), (45.9, 31.3), (46.26, 31.04), (46.9, 30.95), (47.43, 31.0), (47.9, 30.4), (48.05, 29.95)]
tigris = [(42.3, 37.35), (42.7, 37.0), (43.15, 36.36), (43.4, 35.5), (43.68, 34.6), (44.2, 33.9), (44.37, 33.31), (45.0, 32.9), (45.83, 32.5),
          (46.6, 32.2), (47.15, 31.83), (47.43, 31.0)]
# "river Chebar": most geographers connect it with the canal that branches off the Euphrates above Babylon, passes near Nippur
# and rejoins the Euphrates below Ur (it-1 "Chebar") — drawn dashed, as uncertain.
chebar = [(44.25, 32.9), (44.75, 32.45), (45.23, 32.13), (45.7, 31.65), (46.2, 31.2), (46.7, 30.85)]

o = []
o.append('<defs><marker id="ar" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" style="fill:var(--accent)"/></marker><marker id="ar2" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" style="fill:var(--warn)"/></marker></defs>')
o.append(f'<rect x="0" y="0" width="{W}" height="{H}" class="land" stroke="none"/>')
o.append(f'<polygon class="sea" points="{pts(med)}" style="fill:var(--map-sea);stroke:var(--map-line);stroke-width:1.2"/>')
o.append(f'<polygon class="sea" points="{pts(gulf)}" style="fill:var(--map-sea);stroke:var(--map-line);stroke-width:1.2"/>')
gx, gy = P(35.58, 32.82); dx, dy = P(35.5, 31.45)
o.append(f'<ellipse cx="{gx}" cy="{gy}" rx="3" ry="5" style="fill:var(--map-sea);stroke:var(--map-line)"/>')
o.append(f'<ellipse cx="{dx}" cy="{dy}" rx="3" ry="14" style="fill:var(--map-sea);stroke:var(--map-line)"/>')
for r in (euphrates, tigris):
    o.append(f'<path d="{path(r)}" style="fill:none;stroke:var(--map-line);stroke-width:3.5;stroke-linecap:round;stroke-linejoin:round;opacity:.9"/>')
o.append(f'<path d="{path(chebar)}" style="fill:none;stroke:var(--accent);stroke-width:3;stroke-dasharray:2 5;stroke-linecap:round"/>')

def lab(t, lon, lat, size=18, italic=False, anchor='middle', rot=0):
    x, y = P(lon, lat)
    st = f'font:{"italic " if italic else ""}500 {size}px var(--sans);fill:var(--muted);letter-spacing:.06em'
    tr = f' transform="rotate({rot} {x} {y})"' if rot else ''
    o.append(f'<text x="{x}" y="{y}" text-anchor="{anchor}" style="{st}"{tr}>{t}</text>')
regions = [('யூதா', 35.15, 31.0), ('சீரியா', 38.3, 34.2), ('அரேபிய பாலைவனம்', 39.6, 31.6), ('கல்தேயர்களின் தேசம் (பாபிலோனியா)', 43.9, 30.35), ('அசீரியா', 44.6, 36.75)]
for t, lo, la in regions:
    x, y = P(lo, la); o.append(f'<text class="region" x="{x}" y="{y}" text-anchor="middle">{t}</text>')
lab('மத்தியதரைக் கடல்', 34.35, 34.6, 17, True, rot=-90)
lab('யூப்ரடிஸ் ஆறு', 40.75, 35.15, 16, True, rot=-38)
lab('டைகிரீஸ் ஆறு', 43.95, 34.55, 16, True, rot=-62)
lab('கேபார் ஆறு (?)', 46.75, 31.55, 16, True, rot=40)

C = {'jer': (35.23, 31.78), 'bab': (44.42, 32.54), 'tel': (45.35, 32.0), 'car': (38.0, 36.83), 'dam': (36.3, 33.51), 'tyr': (35.2, 33.27),
     'nin': (43.15, 36.36), 'ur': (46.1, 30.96)}
def q(a, b, bend):
    (x1, y1), (x2, y2) = P(*a), P(*b); mx, my = (x1 + x2) / 2, (y1 + y2) / 2; nx, ny = -(y2 - y1), (x2 - x1); L = (nx * nx + ny * ny) ** .5 or 1
    return f'M{x1},{y1} Q{round(mx + nx / L * bend, 1)},{round(my + ny / L * bend, 1)} {x2},{y2}'
def shorten(a, b, k=0.05):
    return (a[0] + (b[0] - a[0]) * k, a[1] + (b[1] - a[1]) * k), (b[0] - (b[0] - a[0]) * k, b[1] - (b[1] - a[1]) * k)
# 1. Jerusalem -> north past Damascus -> near Carchemish -> down the Euphrates -> Babylon (the route rr box 3A shows as possible)
leg1 = [(35.35, 32.1), (36.0, 33.2), (36.9, 34.6), (37.7, 36.2), (38.5, 36.45), (39.3, 35.85), (40.2, 35.15), (41.0, 34.25),
        (42.4, 33.85), (43.5, 33.3), (44.25, 32.7)]
o.append(f'<path class="route" d="M{P(*leg1[0])[0]},{P(*leg1[0])[1]} ' + ' '.join(f'L{P(*p)[0]},{P(*p)[1]}' for p in leg1[1:]) + '" style="stroke-linejoin:round" marker-end="url(#ar)"/>')
# 2. Babylon -> by the Chebar (Tel-abib)
a2, b2 = shorten(C['bab'], C['tel'], 0.12)
o.append(f'<path class="route" d="{q(a2, b2, -18)}" marker-end="url(#ar)"/>')
# 4. 537: the return (route not known — a thin arrow only to show direction)
o.append(f'<path class="route r2" d="{q((43.6, 31.95), (36.05, 32.15), 45)}" marker-end="url(#ar2)" style="opacity:.75"/>')

cities = [('எருசலேம்', *C['jer'], 'start', 10, 22, ''), ('பாபிலோன்', *C['bab'], 'end', -11, -6, ''), ('தெல்-ஆபீப் (?)', *C['tel'], 'start', 11, 18, ''),
          ('கர்கேமிஸ்', *C['car'], 'start', 10, 2, ' later'), ('தமஸ்கு', *C['dam'], 'start', 10, 5, ' later'), ('தீரு', *C['tyr'], 'end', -10, 5, ' later sea'),
          ('நினிவே', *C['nin'], 'start', 10, 5, ' later'), ('ஊர்', *C['ur'], 'end', -10, 6, ' later')]
for t, lo, la, anc, dx_, dy_, c in cities:
    x, y = P(lo, la); o.append(f'<g class="city{c}"><circle cx="{x}" cy="{y}" r="5"/><text x="{x + dx_}" y="{y + dy_}" text-anchor="{anc}">{t}</text></g>')
steps = [(1, 38.75, 35.55, ''), (2, 45.25, 32.75, ''), (3, 35.95, 31.25, ' r2'), (4, 39.8, 32.55, ' r2')]
for n, lo, la, c in steps:
    x, y = P(lo, la); o.append(f'<g class="step{c}"><circle cx="{x}" cy="{y}" r="11"/><text x="{x}" y="{y}">{n}</text></g>')
x, y = P(33.85, 29.95); o.append(f'<text x="{x}" y="{y}" style="font:500 15px var(--sans);fill:var(--muted)">எளிமைப்படுத்தப்பட்ட வரைபடம் · அளவுக்கு ஏற்றதல்ல</text>')
print(f'<svg class="map-svg" viewBox="0 0 {W} {H}" role="img" aria-label="எசேக்கியேல் 1 — எருசலேமிலிருந்து பாபிலோனுக்கு, கேபார் ஆற்றுப் பக்கம்">' + ''.join(o) + '</svg>')
