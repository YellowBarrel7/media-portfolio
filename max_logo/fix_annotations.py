# Redraws the label boxes on the annotated film stills (The Shining x2, Halloween).
# The original boxes had text spilling outside them and Halloween's last label was cut off.
# The still and the red arrows are kept; the right-hand label column is painted over and redrawn
# at 2x so the text is crisp. Originals are kept in max_final_media/originals/.
#   python max_logo/fix_annotations.py
import os, shutil
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
MEDIA = os.path.join(os.path.dirname(HERE), 'max_final_media')
ORIG = os.path.join(MEDIA, 'originals')
FONT_B = r'C:\Windows\Fonts\segoeuib.ttf'
FONT_R = r'C:\Windows\Fonts\segoeui.ttf'
CREAM, BORDER, RED, INK, BODY = (239, 228, 209), (192, 69, 58), (196, 58, 48), (30, 26, 24), (60, 54, 50)
K = 2  # work at 2x

# name: (x where the label column starts, new canvas height or None, background, [(n, top, bottom, title, text)])
JOBS = {
    'halloween_house': (705, 470, (18, 19, 23), [
        (1, 10, 96, 'Low-key lighting', 'Darkness surrounds the house and hides much of the exterior, creating uncertainty about what may be outside.'),
        (2, 104, 190, 'Lighting contrast', 'The lit windows and doorway stand out against the cool, dark exterior, contrasting domestic comfort with the night.'),
        (3, 198, 270, 'Restricted visibility', 'The bushes hide part of the foreground, limiting what the audience can see and adding suspense.'),
        (4, 278, 350, 'Establishing shot', 'The wide view introduces the house as an important location before the action moves inside.'),
        (5, 358, 462, 'Unclear shadow', 'The dark shape on the wall is hard to identify, adding an unsettling detail without confirming what it is.'),
    ]),
    'shining_aerial': (715, None, (16, 17, 20), [
        (4, 56, 152, 'High-angle aerial view', 'The overhead view makes the car look small and exposed within the forest.'),
        (5, 162, 278, 'Tracking / following movement', 'The camera follows the car along the winding road, guiding the audience deeper into the isolated setting.'),
        (6, 288, 404, 'Contrast and visual focus', 'The pale road and tiny yellow car stand out against the dark green trees, drawing attention to the journey.'),
    ]),
    'shining_lake': (737, None, (16, 17, 20), [
        (1, 2, 104, 'Extreme long shot', 'The vast landscape dwarfs the small island, establishing scale and isolation.'),
        (2, 112, 214, 'Mise-en-scène: setting', 'Mountains, forest and water create a remote natural environment, far from busy civilisation.'),
        (3, 222, 344, 'Reflection and composition', 'The lake mirrors the mountains, creating visual calm and symmetry that contrasts with the unsettling mood.'),
    ]),
}

def wrap(draw, text, font, width):
    lines, line = [], ''
    for w in text.split():
        t = (line + ' ' + w).strip()
        if draw.textlength(t, font=font) <= width: line = t
        else: lines.append(line); line = w
    lines.append(line)
    return lines

os.makedirs(ORIG, exist_ok=True)
for name, (x0, new_h, bg, boxes) in JOBS.items():
    src = os.path.join(ORIG, name + '.png')
    if not os.path.exists(src):
        shutil.copy(os.path.join(MEDIA, name + '.png'), src)
    im = Image.open(src).convert('RGB')
    W, H = im.size
    im = im.resize((W * K, H * K), Image.LANCZOS)
    canvas = Image.new('RGB', (W * K, (new_h or H) * K), bg)
    canvas.paste(im, (0, 0))
    d = ImageDraw.Draw(canvas)
    d.rectangle([x0 * K, 0, W * K, (new_h or H) * K], fill=bg)
    if name == 'halloween_house':   # the original was cut off at the bottom: clear the stray grey edge line
        d.rectangle([560 * K, 414 * K, x0 * K, H * K + K], fill=bg)
        d.rectangle([636 * K, 379 * K, 680 * K, 386 * K], fill=bg)   # stray red stub left of label 5
    right = W - 6
    def fits(ts):
        bs = round(ts * 0.74); ft, fb = ImageFont.truetype(FONT_B, ts), ImageFont.truetype(FONT_R, bs); badge = ts + 4
        for n, top, bot, title, text in boxes:
            inner = (right - x0) * K - 2 * 10 * K
            if d.textlength(title, font=ft) > inner - badge - 8: return False
            if 10 * K * 2 + badge + 6 + round(bs * 1.3) * len(wrap(d, text, fb, inner)) > (bot - top) * K: return False
        return True
    best = next(ts for ts in range(38, 14, -1) if fits(ts))
    for n, top, bot, title, text in boxes:
        bx0, by0, bx1, by1 = x0 * K, top * K, right * K, bot * K
        d.rounded_rectangle([bx0, by0, bx1, by1], radius=8 * K, fill=CREAM, outline=BORDER, width=2 * K)
        pad = 10 * K
        inner = bx1 - bx0 - 2 * pad
        # shrink fonts until title fits one line and the body fits the box
        for ts in (best,):
            bs = round(ts * 0.74)
            ft, fb = ImageFont.truetype(FONT_B, ts), ImageFont.truetype(FONT_R, bs)
            badge = ts + 4
            if d.textlength(title, font=ft) > inner - badge - 8: continue
            lines = wrap(d, text, fb, inner)
            lh = round(bs * 1.3)
            if pad + badge + 6 + lh * len(lines) + pad <= by1 - by0: break
        used = pad + badge + 6 + lh * len(lines) + pad
        by0 += max(0, (by1 - by0 - used) // 2)   # centre the text block in its box
        cy = by0 + pad + badge // 2
        d.ellipse([bx0 + pad, cy - badge // 2, bx0 + pad + badge, cy + badge // 2], fill=RED)
        d.text((bx0 + pad + badge / 2, cy), str(n), font=ImageFont.truetype(FONT_B, round(ts * 0.72)), fill='white', anchor='mm')
        d.text((bx0 + pad + badge + 8, cy), title, font=ft, fill=INK, anchor='lm')
        y = by0 + pad + badge + 6
        for ln in lines:
            d.text((bx0 + pad, y), ln, font=fb, fill=BODY); y += lh
    canvas.save(os.path.join(MEDIA, name + '.png'))
    print(name, canvas.size)
