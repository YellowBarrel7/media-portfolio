# Writes final_page_storyboard.html: the Spectrophobia storyboard (sketched frames) + the shot list,
# both from the SHOTS list below, so they always match the script.   python make_storyboard.py
import os, html
HERE = os.path.dirname(os.path.abspath(__file__))

L = '#d9c8ff'; G = '#8ef13c'; R = '#e2232a'; C = '#5ee6ff'; O = '#ff7a1a'
def s(d, col=L, w=1.4, fill='none'): return f'<path d="{d}" fill="{fill}" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
def txt(x, y, t, col=L, size=7, anchor='middle', font='serif'): return f'<text x="{x}" y="{y}" fill="{col}" font-size="{size}" font-family="{font}" text-anchor="{anchor}">{html.escape(t)}</text>'
def rect(x, y, w, h, col=L, fill='none', sw=1.2): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fill}" stroke="{col}" stroke-width="{sw}"/>'
def circ(x, y, r, col=L, fill='none', sw=1.3): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{col}" stroke-width="{sw}"/>'
def thirds(): return ''.join(s(d, 'rgba(217,200,255,.18)', .6) for d in ('M53 0V90', 'M107 0V90', 'M0 30H160', 'M0 60H160'))
def head(x, y, r=9): return circ(x, y, r) + s(f'M{x-r*1.9} 90 C{x-r*1.7} {y+r*1.5} {x+r*1.7} {y+r*1.5} {x+r*1.9} 90')
def car_side(x, y, k=1, col=L):
    return s(f'M{x} {y} h{48*k} l{-4*k} -9 h{-10*k} l-6 -8 h{-16*k} l-8 8 h{-6*k} z', col) + circ(x+10*k, y+1, 4*k, col) + circ(x+38*k, y+1, 4*k, col)
def mountains(): return s('M0 62 L28 34 L44 48 L70 20 L98 50 L118 36 L160 64', L, 1.1)
def handprint(x, y, k=1, col=R):
    p = f'M{x} {y} q{-6*k} {-2*k} {-6*k} {-10*k} q0 {-6*k} {5*k} {-7*k} q{5*k} 0 {6*k} {5*k} q{1*k} {8*k} {-5*k} {12*k} z'
    fingers = ''.join(s(f'M{x+dx*k} {y-12*k} l{fx*k} {-8*k}', col, 1.6) for dx, fx in ((-6, -1), (-3, -0.3), (0, 0.4), (3, 1.2)))
    return s(p, col, 1.2, col) + fingers + s(f'M{x-6*k} {y-6*k} l{-6*k} {-3*k}', col, 1.6)

F = {}  # frame drawings
F['ident'] = txt(80, 50, 'M&M', '#fff', 22) + s('M80 58 q-3 6 0 9 q3 -3 0 -9', R, 1, R) + txt(80, 78, 'PRODUCTIONS', L, 5.5, font='sans-serif')
F['title'] = txt(80, 36, 'presents…', L, 7) + txt(80, 56, 'SPECTROPHOBIA', '#fff', 14) + s('M30 64 H130', L, .5)
F['asleep'] = thirds() + rect(4, 8, 152, 40, 'rgba(217,200,255,.35)') + s('M8 46 Q80 30 152 46', 'rgba(217,200,255,.35)', 1) + head(107, 52, 11) + s('M100 50 q3 2 6 0', L, 1) + txt(124, 36, 'z z', L, 8) + s('M10 82 h40', C, 2.2) + s('M10 88 h28', C, 2.2) + s('M18 64 a8 6 0 1 0 1 0', L) + txt(30, 76, 'coffee', L, 4.5, font='sans-serif')
F['ring'] = rect(52, 14, 56, 64) + rect(58, 20, 44, 26, L) + txt(80, 37, '04:00', G, 10, font='monospace') + ''.join(s(f'M{x} 54 h8 v6 h-8 z', L, .9) for x in (60, 76, 92)) + ''.join(s(f'M{x} 64 h8 v6 h-8 z', L, .9) for x in (60, 76, 92)) + s('M44 22 l-8 -4 M44 32 h-10 M116 22 l8 -4 M116 32 h10', G, 1.4)
F['answer'] = thirds() + head(60, 50, 13) + s('M70 44 q10 -2 14 8 l-4 6 q-6 -4 -10 -2', L, 1.3) + rect(96, 10, 60, 36, 'rgba(217,200,255,.3)') + txt(126, 30, 'window', 'rgba(217,200,255,.45)', 5, font='sans-serif')
F['write'] = s('M20 20 L140 14 L146 80 L16 86 Z', L, 1) + s('M40 54 c6 -10 10 6 16 -4 s8 6 14 -2 s8 4 14 -2 s8 4 12 0', G, 1.3) + txt(82, 70, '13 Willow Street', '#fff', 7.5) + s('M112 44 l24 -24 l6 6 l-24 24 z', L, 1.2) + s('M112 44 l-3 9 l9 -3', L, 1.2)
F['hangup'] = thirds() + head(100, 50, 12) + rect(20, 30, 46, 36) + circ(43, 48, 12) + s('M43 48 l7 -6', L, 1) + s('M114 36 l12 -12', L, 1.3) + txt(120, 84, 'engine starts', G, 5.5, font='sans-serif')
F['drone'] = mountains() + s('M10 90 C40 70 70 66 82 56 S120 40 150 38', L, 1) + s('M18 90 C46 72 74 70 86 60 S122 44 150 44', L, 1) + car_side(76, 60, .28, '#fff') + s('M86 58 l14 -2', 'rgba(255,230,170,.9)', 1.5) + txt(150, 12, 'DUSK', O, 6, 'end', 'sans-serif')
F['backseat'] = s('M0 90 V56 H38 V90 M122 90 V56 H160 V90', 'rgba(217,200,255,.35)', 1) + rect(30, 10, 100, 40, 'rgba(217,200,255,.4)') + s('M62 50 L80 26 L98 50', 'rgba(255,230,170,.9)', 1) + head(60, 64, 9) + s('M46 60 q14 -4 30 0', L, 1) + txt(124, 82, 'V.O.', G, 7, font='sans-serif')
F['site'] = s('M0 70 H160', L, 1) + s('M20 70 V28 H60 V70 M20 42 H60 M20 56 H60 M40 28 V70', 'rgba(217,200,255,.5)', 1) + s('M96 70 V20 M96 22 H140 M136 22 V36', O, 1.2) + car_side(64, 72, .5)
F['gate'] = s('M0 74 H160', L, 1) + ''.join(s(f'M{x} 74 V24', L, 1.2) for x in range(84, 152, 8)) + s('M80 30 H156 M80 66 H156', L, 1) + circ(76, 50, 2, G, G) + head(54, 60, 8) + s('M50 34 q-4 -8 4 -10', 'rgba(217,200,255,.5)', .8) + txt(40, 20, '"Hello?"', '#fff', 7)
F['doorcam'] = circ(80, 45, 58, 'rgba(94,230,255,.35)') + head(80, 52, 15) + car_side(16, 80, .6, 'rgba(217,200,255,.5)') + txt(6, 10, 'CAM 01  04:23', C, 6, 'start', 'monospace') + circ(152, 8, 2.5, R, R)
F['gateopen'] = s('M0 74 H160', L, 1) + s('M40 74 V24 L70 30 V74 M120 74 V30 L150 24 V74', L, 1.2) + s('M58 50 l-10 0 M132 50 l10 0', G, 1.2) + s('M64 46 l-6 4 6 4 M126 46 l6 4 -6 4', G, 1.2) + car_side(56, 78, 1)
F['driveway'] = s('M0 80 L60 46 H100 L160 80', L, 1) + s('M50 46 V20 L80 6 L110 20 V46', L, 1.2) + rect(74, 30, 12, 16) + car_side(20, 72, .55) + s('M28 70 l10 -4', 'rgba(255,230,170,.8)', 1)
F['reveal'] = s('M8 86 Q80 70 152 86', L, 1) + rect(12, 6, 136, 64, 'rgba(217,200,255,.45)') + s('M30 70 L68 20 H92 L130 70', 'rgba(255,230,170,.25)', 1, 'rgba(255,230,170,.08)') + rect(68, 22, 24, 34, '#fff', 'none', 1.2) + handprint(76, 46, .8) + handprint(88, 38, .7) + handprint(112, 34, .6) + head(26, 84, 10)
F['crucifix'] = s('M18 70 h60 q10 0 10 10 v10 h-80 v-10 q0 -10 10 -10', L, 1) + s('M48 20 V64 M36 32 H60', '#fff', 2.4) + s('M56 58 q14 -14 34 -10 q16 4 30 -6', L, 1.4) + s('M120 42 l12 -4 l6 6', L, 1.4) + txt(130, 84, 'cut to black', R, 6, font='sans-serif')

# (scene, frame, shot size, angle / movement, what happens, sound, seconds, location, kit)
SHOTS = [
 ('Titles', 'ident', 'Logo ident', 'Static', 'M&M Productions logo on black, the blood drop falls.', 'Logo sting', '5–8', 'Edit (After Effects)', 'Logo file'),
 ('Titles', 'title', 'Title card', 'Static, slow fade', '"presents… Spectrophobia" in a white, scary font.', 'Music starts', '4', 'Edit', '—'),
 ('Scene 1 · Inside the car · night', 'asleep', 'Mid shot', 'Static, rule of thirds', 'Asleep in the messy car: coffee, radios, UV lights, open mirrors. Credits roll in cyan.', 'Snoring, crickets', '7', 'My car (parked)', 'Tripod, LED panel (low)'),
 ('Scene 1 · Inside the car · night', 'ring', 'Close-up', 'Static', 'The old phone lights up and rings: 4:00 AM.', 'Ringtone (diegetic)', '3', 'My car', 'Tripod'),
 ('Scene 1 · Inside the car · night', 'answer', 'Mid close-up', 'Static, from the other side', 'I gasp, breathe out and answer: "M&M Express Ghost Hunting…"', 'Dialogue; caller mumble added later', '12', 'My car', 'Tripod, lav mic'),
 ('Scene 1 · Inside the car · night', 'write', 'Insert / POV', 'High angle, handheld', 'I write 13 Willow Street on a notepad.', '"Uh huh, 13 Willow Street."', '3', 'My car', 'Phone or camera handheld'),
 ('Scene 1 · Inside the car · night', 'hangup', 'Mid shot', 'Side view, static', 'I hang up, sigh and start the engine. Fade to black.', 'Sigh, engine', '5', 'My car', 'Tripod'),
 ('Scene 2 · Mountain road · dusk', 'drone', 'Extreme long shot', 'Aerial, slow track', 'High, wide drone shot of the car alone on a narrow mountain road as it gets dark.', 'Light-hearted music', '10–15', 'Mountain road', 'Drone'),
 ('Scene 2 · Mountain road · dusk', 'backseat', 'Mid shot (from behind)', 'Static, back seat', 'Headlights on the road ahead while I drive.', 'Voice-over: "Everyone thinks they have ghosts…"', '15', 'My car (moving)', 'Car mount / back-seat tripod'),
 ('Scene 3 · The gate', 'site', 'Long shot', 'Static, pan with car', 'The car passes an abandoned construction site.', 'Engine, wind', '5', 'Construction site', 'Tripod'),
 ('Scene 3 · The gate', 'gate', 'Mid shot', 'Static', 'I pull up to a dark house gate, get out: "Hello? Anybody home?"', 'Dialogue, silence', '8', 'House gate', 'Tripod, lav mic'),
 ('Scene 3 · The gate', 'doorcam', 'Close-up', 'High angle, fisheye (doorbell camera)', 'Doorbell-camera view: "Hello, I\'m the ghost hunter…"', 'Doorbell beep', '6', 'House gate', 'Action cam / phone, wide lens'),
 ('Scene 3 · The gate', 'gateopen', 'Long shot', 'Static', 'Nobody answers, but the gate opens. "Finally." I drive in.', 'Gate motor', '4', 'House gate', 'Tripod'),
 ('Scene 4 · The driveway', 'driveway', 'Wide shot', 'Static, from inside the driveway', 'The car arrives and parks in front of the house.', 'Gravel, engine stops', '5', 'Driveway', 'Tripod'),
 ('Scene 4 · The driveway', 'reveal', 'Over-the-shoulder', 'Static, through the windscreen', 'Full-beam headlights reveal bloody handprints on the door and windows.', 'Sound motif (low drone)', '5', 'Driveway', 'Tripod in back seat, fake blood'),
 ('Scene 4 · The driveway', 'crucifix', 'Close-up', 'Static', 'I unbuckle, grab the crucifix from the cup holder and get out. Cut to black.', 'Seatbelt click, door', '4', 'Driveway', 'Tripod'),
]

out = ['<div class="sb">']
scene = None
for i, (sc, fr, size, ang, what, snd, secs, loc, kit) in enumerate(SHOTS, 1):
    if sc != scene:
        out.append(f'  <div class="sb-scene">{html.escape(sc)}</div>'); scene = sc
    svg = f'<svg viewBox="0 0 160 90" aria-hidden="true">{F[fr]}</svg>'
    out.append(f'  <figure class="rv"><div class="pane">{svg}<span class="n">{i:02d}</span><span class="t">{secs}s</span></div>'
               f'<figcaption><b>{html.escape(size)} · {html.escape(ang)}</b>{html.escape(what)}<span class="snd">{html.escape(snd)}</span></figcaption></figure>')
out.append('</div>')
storyboard = '\n'.join(out)

# shot list: grouped by location, in the order I'll film them (not story order)
order = ['My car (parked)', 'My car', 'My car (moving)', 'Mountain road', 'Construction site', 'House gate', 'Driveway', 'Edit (After Effects)', 'Edit']
groups = {'Day 1 · in the car (night)': ['My car (parked)', 'My car'],
          'Day 1 · on the road (dusk)': ['Mountain road', 'My car (moving)', 'Construction site'],
          'Day 2 · the house (night)': ['House gate', 'Driveway'],
          'In the edit': ['Edit (After Effects)', 'Edit']}
rows = []
for g, locs in groups.items():
    rows.append(f'<tr class="grp"><th colspan="6">{g}</th></tr>')
    for i, (sc, fr, size, ang, what, snd, secs, loc, kit) in enumerate(SHOTS, 1):
        if loc in locs:
            rows.append(f'<tr><td><b>{i:02d}</b></td><th>{html.escape(size)}</th><td>{html.escape(ang)}</td><td>{html.escape(loc)}</td><td>{html.escape(kit)}</td><td>{secs}s</td></tr>')
shotlist = ('<div class="tablewrap rv"><table class="shots"><thead><tr><th>Shot</th><th>Size</th><th>Angle / movement</th><th>Location</th><th>Kit</th><th>Length</th></tr></thead>\n<tbody>\n'
            + '\n'.join(rows) + '\n</tbody></table></div>')
assert sum(1 for r in rows if not r.startswith('<tr class="grp"')) == len(SHOTS), 'a shot is missing from the shot list'

total_lo = sum(int(x[6].split('–')[0]) for x in SHOTS); total_hi = sum(int(x[6].split('–')[-1]) for x in SHOTS)
open(os.path.join(HERE, 'final_page_storyboard.html'), 'w', encoding='utf-8').write(storyboard)
open(os.path.join(HERE, 'final_page_shotlist.html'), 'w', encoding='utf-8').write(shotlist)
print(len(SHOTS), 'shots, about', total_lo, '-', total_hi, 'seconds')
