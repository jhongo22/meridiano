"""
Generate detailed monochrome deep forest green (#2b3a30) pen-and-ink engraving
illustrations on pure solid white (#ffffff) for Cerveceria Artesanal Meridiano,
rasterize via Headless Chrome at crisp resolution, and export optimized WebP
files to ../assets/.
"""
import math
import os
import subprocess
import time
from PIL import Image

BASE_DIR = r"D:\Jhongo\COSAS DE GCRISK\demos-autonomek\meridiano"
RAW_DIR = os.path.join(BASE_DIR, "_raw")
ASSETS_DIR = os.path.join(BASE_DIR, "assets")
CHROME = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
INK = "#2b3a30"
BG = "#ffffff"


def defs_common():
    return f"""
  <defs>
    <!-- Fine diagonal engraving hatching patterns -->
    <pattern id="hatch45" width="5" height="5" patternUnits="userSpaceOnUse" patternTransform="rotate(38)">
      <line x1="0" y1="0" x2="0" y2="5" stroke="{INK}" stroke-width="0.95" stroke-opacity="0.72"/>
    </pattern>
    <pattern id="hatch45Dense" width="3.4" height="3.4" patternUnits="userSpaceOnUse" patternTransform="rotate(38)">
      <line x1="0" y1="0" x2="0" y2="3.4" stroke="{INK}" stroke-width="1.05" stroke-opacity="0.88"/>
    </pattern>
    <pattern id="crossHatch" width="4.2" height="4.2" patternUnits="userSpaceOnUse">
      <line x1="0" y1="0" x2="4.2" y2="4.2" stroke="{INK}" stroke-width="0.95" stroke-opacity="0.82"/>
      <line x1="4.2" y1="0" x2="0" y2="4.2" stroke="{INK}" stroke-width="0.85" stroke-opacity="0.65"/>
    </pattern>
    <pattern id="crossHatchDense" width="3.2" height="3.2" patternUnits="userSpaceOnUse">
      <line x1="0" y1="0" x2="3.2" y2="3.2" stroke="{INK}" stroke-width="1.15" stroke-opacity="0.92"/>
      <line x1="3.2" y1="0" x2="0" y2="3.2" stroke="{INK}" stroke-width="1.05" stroke-opacity="0.82"/>
    </pattern>
    <pattern id="horizHatch" width="6" height="4" patternUnits="userSpaceOnUse">
      <line x1="0" y1="2" x2="6" y2="2" stroke="{INK}" stroke-width="0.85" stroke-opacity="0.55"/>
    </pattern>
    <pattern id="vertHatch" width="4.2" height="8" patternUnits="userSpaceOnUse">
      <line x1="2" y1="0" x2="2" y2="8" stroke="{INK}" stroke-width="0.9" stroke-opacity="0.65"/>
    </pattern>
    <pattern id="brickHatch" width="16" height="9" patternUnits="userSpaceOnUse">
      <rect width="16" height="9" fill="{BG}"/>
      <path d="M0 0 H16 M0 4.5 H16 M8 0 V4.5 M0 4.5 V9 M16 4.5 V9" stroke="{INK}" stroke-width="0.85" stroke-opacity="0.72" fill="none"/>
    </pattern>
    <pattern id="stipple" width="7" height="7" patternUnits="userSpaceOnUse">
      <circle cx="1.5" cy="2" r="0.7" fill="{INK}" fill-opacity="0.65"/>
      <circle cx="5" cy="5.2" r="0.6" fill="{INK}" fill-opacity="0.55"/>
      <circle cx="5.2" cy="1.2" r="0.5" fill="{INK}" fill-opacity="0.4"/>
    </pattern>
  </defs>
  <rect width="100%" height="100%" fill="{BG}"/>"""


def hop_cone(cx, cy, scale=1.0, rot=0.0):
    """Engraved layered hop cone with imbricated bracts."""
    parts = [f'<g transform="translate({cx:.1f},{cy:.1f}) rotate({rot:.1f}) scale({scale:.2f})">']
    # Stem
    parts.append(f'<path d="M0 -34 C-2 -42, 4 -48, 8 -52" fill="none" stroke="{INK}" stroke-width="1.8" stroke-linecap="round"/>')
    # Rows of scales from top to bottom
    rows = [
        (0, -24, 14, 16),
        (-9, -14, 14, 17), (9, -14, 14, 17),
        (-12, -2, 15, 18), (0, -4, 15, 18), (12, -2, 15, 18),
        (-10, 10, 14, 17), (0, 9, 14, 18), (10, 10, 14, 17),
        (-6, 20, 11, 15), (6, 20, 11, 15),
        (0, 29, 9, 13),
    ]
    for x, y, w, h in rows:
        d = f"M{x},{y-h/2:.1f} C{x+w:.1f},{y-h*0.15:.1f} {x+w*0.75:.1f},{y+h*0.75:.1f} {x},{y+h:.1f} C{x-w*0.75:.1f},{y+h*0.75:.1f} {x-w:.1f},{y-h*0.15:.1f} {x},{y-h/2:.1f} Z"
        parts.append(f'<path d="{d}" fill="{BG}" stroke="{INK}" stroke-width="1.35" stroke-linejoin="round"/>')
        parts.append(f'<path d="{d}" fill="url(#hatch45)" opacity="0.55"/>')
        parts.append(f'<path d="M{x},{y-h*0.2:.1f} Q{x+1.5},{y+h*0.35:.1f} {x},{y+h*0.78:.1f}" fill="none" stroke="{INK}" stroke-width="0.9" stroke-opacity="0.7"/>')
    parts.append('</g>')
    return "\n".join(parts)


def hop_leaf(cx, cy, scale=1.0, rot=0.0):
    """Engraved 3-lobed serrated hop leaf with veining."""
    return f"""
  <g transform="translate({cx:.1f},{cy:.1f}) rotate({rot:.1f}) scale({scale:.2f})">
    <path d="M0,34 C-6,22 -28,24 -36,10 C-29,4 -39,-4 -30,-11 C-20,-13 -22,-28 -12,-34 C-5,-30 0,-42 0,-42 C0,-42 5,-30 12,-34 C22,-28 20,-13 30,-11 C39,-4 29,4 36,10 C28,24 6,22 0,34 Z"
          fill="{BG}" stroke="{INK}" stroke-width="1.5" stroke-linejoin="round"/>
    <path d="M0,34 C-6,22 -28,24 -36,10 C-29,4 -39,-4 -30,-11 C-20,-13 -22,-28 -12,-34 C-5,-30 0,-42 0,-42 L0,34 Z"
          fill="url(#hatch45)" opacity="0.45"/>
    <path d="M0,44 L0,-39 M0,16 L-24,4 M0,6 L-20,-10 M0,16 L24,4 M0,6 L20,-10 M0,-6 L-12,-24 M0,-6 L12,-24"
          fill="none" stroke="{INK}" stroke-width="1.15" stroke-linecap="round"/>
  </g>"""


def barley_stalk(x0, y0, length=180, angle=-18, curve=22, grains=11, scale=1.0):
    """Engraved arching barley / wheat ear with awns and crosshatched kernels."""
    parts = [f'<g transform="translate({x0:.1f},{y0:.1f}) rotate({angle:.1f}) scale({scale:.2f})">']
    # Main stem
    parts.append(f'<path d="M0,0 Q{curve*0.5:.1f},{-length*0.5:.1f} {curve:.1f},{-length:.1f}" fill="none" stroke="{INK}" stroke-width="1.7"/>')
    parts.append(f'<path d="M2.2,0 Q{curve*0.5+2:.1f},{-length*0.5:.1f} {curve+1.6:.1f},{-length:.1f}" fill="none" stroke="{INK}" stroke-width="0.9" stroke-opacity="0.6"/>')
    # Alternating barley kernels along top 62%
    for i in range(grains):
        t = 0.36 + 0.62 * (i / max(1, grains - 1))
        px = (1 - t)**2 * 0 + 2 * (1 - t) * t * (curve * 0.5) + t**2 * curve
        py = -length * t
        for side in (-1, 1):
            ang = side * (24 + (i % 2) * 5) + (curve * 0.25)
            kx = px + side * 3.2
            ky = py - 2
            parts.append(f'<g transform="translate({kx:.1f},{ky:.1f}) rotate({ang:.1f})">')
            parts.append(f'<path d="M0,0 C{side*6:.1f},-5 {side*5:.1f},-15 0,-21 C{-side*4:.1f},-15 {-side*3:.1f},-5 0,0 Z" fill="{BG}" stroke="{INK}" stroke-width="1.25"/>')
            parts.append(f'<path d="M0,0 C{side*6:.1f},-5 {side*5:.1f},-15 0,-21 Z" fill="url(#hatch45Dense)" opacity="0.65"/>')
            # Long bristle awn
            parts.append(f'<path d="M0,-21 Q{side*3:.1f},-38 {side*1.5:.1f},-58" fill="none" stroke="{INK}" stroke-width="0.85" stroke-opacity="0.85"/>')
            parts.append('</g>')
    parts.append('</g>')
    return "\n".join(parts)


def oak_barrel(cx, cy, w=116, h=144, horiz=False):
    """Engraved oak cask / barrel with staves, iron hoops, and dense shading."""
    parts = [f'<g transform="translate({cx:.1f},{cy:.1f})">']
    if not horiz:
        hw = w / 2
        hh = h / 2
        bow = w * 0.14
        outline = (
            f"M{-hw*0.82:.1f},{-hh:.1f} C{-hw-bow:.1f},{-hh*0.3:.1f} {-hw-bow:.1f},{hh*0.3:.1f} {-hw*0.82:.1f},{hh:.1f} "
            f"Q0,{hh+8:.1f} {hw*0.82:.1f},{hh:.1f} "
            f"C{hw+bow:.1f},{hh*0.3:.1f} {hw+bow:.1f},{-hh*0.3:.1f} {hw*0.82:.1f},{-hh:.1f} "
            f"Q0,{-hh-6:.1f} {-hw*0.82:.1f},{-hh:.1f} Z"
        )
        parts.append(f'<path d="{outline}" fill="{BG}" stroke="{INK}" stroke-width="1.8"/>')
        # Right-side cylindrical shading
        shade = (
            f"M{hw*0.18:.1f},{-hh-2:.1f} C{hw*0.35:.1f},{-hh*0.3:.1f} {hw*0.35:.1f},{hh*0.3:.1f} {hw*0.18:.1f},{hh+4:.1f} "
            f"L{hw*0.82:.1f},{hh:.1f} C{hw+bow:.1f},{hh*0.3:.1f} {hw+bow:.1f},{-hh*0.3:.1f} {hw*0.82:.1f},{-hh:.1f} Z"
        )
        parts.append(f'<path d="{shade}" fill="url(#crossHatch)" opacity="0.68"/>')
        parts.append(f'<path d="M{-hw*0.82:.1f},{-hh:.1f} Q0,{-hh+8:.1f} {hw*0.82:.1f},{-hh:.1f}" fill="none" stroke="{INK}" stroke-width="1.2"/>')
        # Stave lines
        for frac in (-0.55, -0.28, 0.0, 0.28, 0.55):
            x = hw * frac
            bx = x * 1.18
            parts.append(f'<path d="M{x:.1f},{-hh+2:.1f} Q{bx:.1f},0 {x:.1f},{hh+2:.1f}" fill="none" stroke="{INK}" stroke-width="0.9" stroke-opacity="0.72"/>')
        # Iron hoops
        for yfrac, band in [(-0.74, 9), (-0.34, 8), (0.34, 8), (0.74, 9)]:
            yy = hh * yfrac
            wband = hw * (1.06 if abs(yfrac) < 0.5 else 0.91)
            hoop = f"M{-wband:.1f},{yy-band/2:.1f} Q0,{yy-band/2+6:.1f} {wband:.1f},{yy-band/2:.1f} L{wband:.1f},{yy+band/2:.1f} Q0,{yy+band/2+6:.1f} {-wband:.1f},{yy+band/2:.1f} Z"
            parts.append(f'<path d="{hoop}" fill="url(#crossHatchDense)" stroke="{INK}" stroke-width="1.35"/>')
        # Bung
        parts.append(f'<ellipse cx="-6" cy="2" rx="5.5" ry="7" fill="{INK}" fill-opacity="0.2" stroke="{INK}" stroke-width="1.4"/>')
    else:
        # Horizontal barrel on rack, front circular face + receding body
        r = h * 0.44
        parts.append(f'<path d="M{-w*0.2:.1f},{-r:.1f} L{w*0.34:.1f},{-r*0.9:.1f} A{r*0.55:.1f},{r*0.9:.1f} 0 0 1 {w*0.34:.1f},{r*0.9:.1f} L{-w*0.2:.1f},{r:.1f} Z" fill="{BG}" stroke="{INK}" stroke-width="1.7"/>')
        parts.append(f'<path d="M{-w*0.18:.1f},{r*0.15:.1f} L{w*0.38:.1f},{r*0.15:.1f} A{r*0.55:.1f},{r*0.9:.1f} 0 0 1 {w*0.34:.1f},{r*0.9:.1f} L{-w*0.2:.1f},{r:.1f} Z" fill="url(#crossHatch)" opacity="0.72"/>')
        for yfrac in (-0.55, -0.2, 0.2, 0.55):
            parts.append(f'<line x1="{-w*0.1:.1f}" y1="{r*yfrac:.1f}" x2="{w*0.42:.1f}" y2="{r*yfrac*0.92:.1f}" stroke="{INK}" stroke-width="0.9" stroke-opacity="0.68"/>')
        for xh in (0.04, 0.24):
            parts.append(f'<path d="M{w*xh:.1f},{-r*0.94:.1f} A{r*0.5:.1f},{r*0.94:.1f} 0 0 1 {w*xh:.1f},{r*0.94:.1f}" fill="none" stroke="{INK}" stroke-width="4.2"/>')
        # Front head
        parts.append(f'<ellipse cx="{-w*0.22:.1f}" cy="0" rx="{r*0.58:.1f}" ry="{r:.1f}" fill="{BG}" stroke="{INK}" stroke-width="2"/>')
        parts.append(f'<ellipse cx="{-w*0.22:.1f}" cy="0" rx="{r*0.48:.1f}" ry="{r*0.85:.1f}" fill="url(#vertHatch)" stroke="{INK}" stroke-width="1.2"/>')
        # Spigot
        parts.append(f'<circle cx="{-w*0.22:.1f}" cy="{r*0.46:.1f}" r="5.5" fill="{BG}" stroke="{INK}" stroke-width="1.4"/>')
        parts.append(f'<path d="M{-w*0.22-2:.1f},{r*0.46:.1f} h-12 v8" fill="none" stroke="{INK}" stroke-width="2.2" stroke-linecap="round"/>')
    parts.append('</g>')
    return "\n".join(parts)


def make_hero():
    """Hero engraving: two copper brewing kettles/tuns, swan-neck pipes, botanical hop/barley frame."""
    W, H = 900, 760
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">']
    s.append(defs_common())

    # Background faint latitude & meridian engraving lines
    s.append(f'<g stroke="{INK}" stroke-opacity="0.22" fill="none">')
    s.append(f'<circle cx="450" cy="365" r="295" stroke-width="1" stroke-dasharray="4 5"/>')
    s.append(f'<circle cx="450" cy="365" r="268" stroke-width="0.9"/>')
    s.append(f'<ellipse cx="450" cy="365" rx="145" ry="268" stroke-width="0.8"/>')
    s.append(f'<line x1="120" y1="365" x2="780" y2="365" stroke-width="0.8" stroke-dasharray="3 4"/>')
    s.append('</g>')

    # Floor & cellar platform base with stippling + horizontal hatch
    s.append(f'<ellipse cx="450" cy="618" rx="320" ry="26" fill="url(#horizHatch)" stroke="{INK}" stroke-width="1.2" stroke-opacity="0.55"/>')
    s.append(f'<path d="M165,612 H735 M195,624 H705 M250,636 H650" stroke="{INK}" stroke-width="1" stroke-opacity="0.5"/>')

    # Rear swan-neck copper pipe connecting kettle 1 (left) and kettle 2 (right)
    s.append(f'<clipPath id="kettleBottomClip"><path d="M196,472 C196,558 408,558 408,472 Z"/></clipPath>')
    s.append(f'<path d="M312,212 C312,130 568,125 568,242 L588,242 C588,104 292,108 292,212 Z" fill="{BG}" stroke="{INK}" stroke-width="1.8"/>')
    s.append(f'<path d="M302,212 C302,120 578,116 578,242" fill="none" stroke="{INK}" stroke-width="0.95" stroke-dasharray="2 3"/>')
    s.append(f'<rect x="556" y="232" width="44" height="14" rx="2" fill="url(#hatch45)" stroke="{INK}" stroke-width="1.5"/>')

    # Left Main Copper Mash Tun / Kettle (cx=302)
    s.append('<g id="kettle-left">')
    # Legs
    for lx in (212, 294, 376):
        s.append(f'<path d="M{lx},535 L{lx-6},606 L{lx+14},606 L{lx+16},535 Z" fill="url(#crossHatch)" stroke="{INK}" stroke-width="1.6"/>')
    # Kettle lower hemispherical bottom
    s.append(f'<path d="M196,472 C196,558 408,558 408,472 Z" fill="{BG}" stroke="{INK}" stroke-width="1.9"/>')
    s.append(f'<path d="M310,472 C318,522 302,554 275,556 L408,556 L408,472 Z" clip-path="url(#kettleBottomClip)" fill="url(#crossHatchDense)" opacity="0.82"/>')
    s.append(f'<path d="M196,472 C196,558 408,558 408,472 Z" fill="none" stroke="{INK}" stroke-width="1.9"/>')
    # Cylindrical drum body
    s.append(f'<rect x="196" y="330" width="212" height="142" fill="{BG}" stroke="{INK}" stroke-width="1.9"/>')
    s.append(f'<rect x="310" y="330" width="98" height="142" fill="url(#hatch45Dense)" opacity="0.72"/>')
    s.append(f'<rect x="352" y="330" width="56" height="142" fill="url(#crossHatchDense)" opacity="0.78"/>')
    # Vertical copper paneling & rivet bands
    for vx in (238, 286, 336, 374):
        s.append(f'<line x1="{vx}" y1="330" x2="{vx}" y2="472" stroke="{INK}" stroke-width="0.95" stroke-opacity="0.7"/>')
    s.append(f'<rect x="194" y="326" width="216" height="11" rx="2" fill="url(#crossHatch)" stroke="{INK}" stroke-width="1.5"/>')
    s.append(f'<rect x="194" y="466" width="216" height="11" rx="2" fill="url(#crossHatch)" stroke="{INK}" stroke-width="1.5"/>')
    for rx in range(204, 405, 18):
        s.append(f'<circle cx="{rx}" cy="331.5" r="1.4" fill="{INK}"/>')
        s.append(f'<circle cx="{rx}" cy="471.5" r="1.4" fill="{INK}"/>')
    # Conical copper dome
    s.append(f'<path d="M196,326 C196,262 252,226 302,226 C352,226 408,262 408,326 Z" fill="{BG}" stroke="{INK}" stroke-width="1.9"/>')
    s.append(f'<path d="M302,226 C352,226 408,262 408,326 L312,326 C318,278 310,248 302,226 Z" fill="url(#hatch45Dense)" opacity="0.75"/>')
    # Neck collar
    s.append(f'<rect x="280" y="210" width="44" height="20" rx="2" fill="url(#hatch45)" stroke="{INK}" stroke-width="1.6"/>')
    # Circular bolted manway door on front
    s.append(f'<circle cx="272" cy="402" r="36" fill="{BG}" stroke="{INK}" stroke-width="1.8"/>')
    s.append(f'<circle cx="272" cy="402" r="28" fill="url(#vertHatch)" stroke="{INK}" stroke-width="1.3"/>')
    s.append(f'<rect x="268" y="396" width="38" height="12" rx="3" fill="{BG}" stroke="{INK}" stroke-width="1.4"/>')
    for a in range(0, 360, 45):
        bx = 272 + 32 * math.cos(math.radians(a))
        by = 402 + 32 * math.sin(math.radians(a))
        s.append(f'<circle cx="{bx:.1f}" cy="{by:.1f}" r="1.6" fill="{INK}"/>')
    # Thermometer & gauge on side
    s.append(f'<circle cx="348" cy="368" r="13" fill="{BG}" stroke="{INK}" stroke-width="1.5"/>')
    s.append(f'<line x1="348" y1="368" x2="355" y2="361" stroke="{INK}" stroke-width="1.4"/>')
    s.append('</g>')

    # Right Fermentation Tank / Tun (cx=580)
    s.append('<g id="tank-right">')
    for lx in (494, 572, 650):
        s.append(f'<path d="M{lx},542 L{lx-5},606 L{lx+13},606 L{lx+15},542 Z" fill="url(#crossHatch)" stroke="{INK}" stroke-width="1.6"/>')
    # Conical bottom
    s.append(f'<path d="M482,504 L578,582 L674,504 Z" fill="{BG}" stroke="{INK}" stroke-width="1.9"/>')
    s.append(f'<path d="M578,504 L578,582 L674,504 Z" fill="url(#crossHatchDense)" opacity="0.82"/>')
    # Body
    s.append(f'<rect x="482" y="302" width="192" height="202" fill="{BG}" stroke="{INK}" stroke-width="1.9"/>')
    s.append(f'<rect x="586" y="302" width="88" height="202" fill="url(#hatch45Dense)" opacity="0.72"/>')
    s.append(f'<rect x="628" y="302" width="46" height="202" fill="url(#crossHatchDense)" opacity="0.8"/>')
    # Domed top
    s.append(f'<path d="M482,302 C482,250 532,238 578,238 C624,238 674,250 674,302 Z" fill="{BG}" stroke="{INK}" stroke-width="1.9"/>')
    s.append(f'<path d="M578,238 C624,238 674,250 674,302 L588,302 C594,270 586,250 578,238 Z" fill="url(#hatch45Dense)" opacity="0.75"/>')
    # Sight glass tube on front
    s.append(f'<rect x="536" y="330" width="10" height="144" rx="4" fill="{BG}" stroke="{INK}" stroke-width="1.4"/>')
    s.append(f'<rect x="538" y="366" width="6" height="104" fill="url(#horizHatch)" stroke="{INK}" stroke-width="0.9"/>')
    # Valve wheel & spout
    s.append(f'<path d="M578,582 V598 H618" fill="none" stroke="{INK}" stroke-width="2.4"/>')
    s.append(f'<circle cx="516" cy="466" r="15" fill="{BG}" stroke="{INK}" stroke-width="1.6"/>')
    s.append(f'<circle cx="516" cy="466" r="5" fill="{INK}"/>')
    s.append('</g>')

    # Small resting oak barrel foreground right
    s.append(oak_barrel(716, 560, w=88, h=110, horiz=False))

    # Botanical framing: barley stalks sweeping from bottom left and right
    s.append(barley_stalk(156, 614, length=245, angle=-26, curve=-26, grains=12, scale=1.08))
    s.append(barley_stalk(178, 616, length=210, angle=-10, curve=-18, grains=10, scale=0.95))
    s.append(barley_stalk(136, 610, length=185, angle=-38, curve=-18, grains=9, scale=0.9))

    s.append(barley_stalk(748, 614, length=230, angle=24, curve=24, grains=11, scale=1.02))
    s.append(barley_stalk(768, 610, length=185, angle=36, curve=20, grains=9, scale=0.92))

    # Sweeping hop vines top-left and top-right
    s.append(f'<path d="M98,295 C120,210 175,155 245,148" fill="none" stroke="{INK}" stroke-width="1.7"/>')
    s.append(hop_leaf(134, 240, 1.05, -45))
    s.append(hop_leaf(194, 178, 0.92, -18))
    s.append(hop_cone(164, 212, 1.05, -14))
    s.append(hop_cone(226, 172, 0.9, 12))
    s.append(hop_cone(112, 286, 0.85, -24))

    s.append(f'<path d="M792,285 C770,205 715,152 645,148" fill="none" stroke="{INK}" stroke-width="1.7"/>')
    s.append(hop_leaf(752, 234, 1.02, 42))
    s.append(hop_leaf(692, 174, 0.9, 16))
    s.append(hop_cone(726, 208, 1.05, 16))
    s.append(hop_cone(660, 174, 0.88, -10))
    s.append(hop_cone(778, 284, 0.84, 22))

    # Center small hop emblem crest under pipes
    s.append(hop_cone(448, 280, 0.78, 0))
    s.append('</svg>')
    return "\n".join(s)


def make_historia():
    """Historia illustration: Cellar stone arch, stacked oak barrels, malt sack, paddle, kettle."""
    W, H = 860, 640
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">']
    s.append(defs_common())

    # Background stone vault arch
    s.append(f'<path d="M95,545 V260 C95,120 245,75 430,75 C615,75 765,120 765,260 V545" fill="none" stroke="{INK}" stroke-width="2"/>')
    s.append(f'<path d="M122,545 V265 C122,145 260,104 430,104 C600,104 738,145 738,265 V545" fill="url(#horizHatch)" fill-opacity="0.25" stroke="{INK}" stroke-width="1.3"/>')
    # Arch stones voussoirs
    for deg in range(18, 165, 14):
        rad = math.radians(deg)
        x1 = 430 - 308 * math.cos(rad)
        y1 = 262 - 158 * math.sin(rad)
        x2 = 430 - 335 * math.cos(rad)
        y2 = 262 - 187 * math.sin(rad)
        s.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{INK}" stroke-width="1.15" stroke-opacity="0.7"/>')

    # Stone flagstone cellar floor
    s.append(f'<path d="M68,545 H792 M98,564 H762 M148,582 H712" stroke="{INK}" stroke-width="1.2" stroke-opacity="0.65"/>')
    s.append(f'<rect x="90" y="545" width="680" height="40" fill="url(#stipple)" opacity="0.65"/>')

    # Wooden cask timber rack & 3 horizontal aging barrels (left-center)
    s.append(f'<rect x="148" y="492" width="286" height="53" fill="url(#hatch45)" stroke="{INK}" stroke-width="1.7"/>')
    s.append(oak_barrel(218, 444, w=155, h=110, horiz=True))
    s.append(oak_barrel(372, 444, w=155, h=110, horiz=True))
    s.append(oak_barrel(296, 344, w=155, h=110, horiz=True))

    # Tall standing oak barrel + resting wooden mash paddle (center-right)
    s.append(oak_barrel(565, 458, w=122, h=162, horiz=False))
    # Wooden mash paddle leaning against barrel
    s.append('<g transform="translate(492,430) rotate(-14)">')
    s.append(f'<rect x="-5" y="-165" width="10" height="225" rx="3" fill="{BG}" stroke="{INK}" stroke-width="1.5"/>')
    s.append(f'<path d="M-16,42 L16,42 L13,124 L-13,124 Z" fill="url(#hatch45)" stroke="{INK}" stroke-width="1.6"/>')
    s.append(f'<circle cx="-5" cy="70" r="3.5" fill="{BG}" stroke="{INK}" stroke-width="1.1"/>')
    s.append(f'<circle cx="5" cy="96" r="3.5" fill="{BG}" stroke="{INK}" stroke-width="1.1"/>')
    s.append('</g>')

    # Burlap grain sack with overflowing barley (far right)
    s.append(f'<path d="M636,545 C626,500 634,452 652,438 L698,438 C716,452 724,500 714,545 Z" fill="{BG}" stroke="{INK}" stroke-width="1.8"/>')
    s.append(f'<path d="M675,438 L698,438 C716,452 724,500 714,545 L675,545 Z" fill="url(#crossHatch)" opacity="0.68"/>')
    s.append(f'<path d="M645,438 C640,420 658,412 675,418 C692,412 710,420 705,438" fill="{BG}" stroke="{INK}" stroke-width="1.5"/>')
    s.append(barley_stalk(680, 424, length=130, angle=14, curve=12, grains=8, scale=0.82))
    s.append(barley_stalk(666, 426, length=115, angle=-8, curve=-10, grains=7, scale=0.76))

    # Hanging botanical hop garland across top of cellar arch
    s.append(f'<path d="M180,192 Q430,255 680,192" fill="none" stroke="{INK}" stroke-width="1.5"/>')
    for cx, cy, rot in [(240, 214, -18), (330, 232, -8), (430, 240, 0), (530, 232, 8), (620, 214, 18)]:
        s.append(hop_cone(cx, cy, 0.72, rot))
    s.append(hop_leaf(285, 216, 0.72, -30))
    s.append(hop_leaf(575, 216, 0.72, 30))

    s.append('</svg>')
    return "\n".join(s)


def make_footer_paisaje():
    """
    Wide panoramic woodcut/pen-and-ink landscape (1600x760):
    Upper 32% completely pure #ffffff for centered header/nav/copyright above it.
    Lower 68%: calm river, 3-arch stone bridge, traditional horse-drawn barrel cart,
    heritage stone/brick brewery facade with chimney & steam, distant hills & pine/willow trees.
    """
    W, H = 1600, 760
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">']
    s.append(defs_common())

    # Subtle distant Andean mountain ridge & fine engraving clouds (starting below y=250)
    s.append(f'<path d="M0,415 Q160,340 310,388 T640,370 T980,392 T1320,345 L1600,395 V460 H0 Z" fill="{BG}" stroke="{INK}" stroke-width="1.25" stroke-opacity="0.72"/>')
    s.append(f'<path d="M150,375 Q220,350 300,388 M640,370 Q740,345 830,382 M1220,362 Q1320,345 1410,380" fill="none" stroke="{INK}" stroke-width="0.9" stroke-opacity="0.5"/>')
    # Gentle hillside contour lines
    for y0 in (405, 422, 438):
        s.append(f'<path d="M0,{y0} Q280,{y0-18} 560,{y0+6} T1120,{y0-10} T1600,{y0+8}" fill="none" stroke="{INK}" stroke-width="0.8" stroke-opacity="0.45"/>')

    # Heritage Brewery House (Right side: x=930..1410, base y=525)
    s.append('<g id="brewery-building">')
    # Tall chimney with subtle engraved steam curls
    s.append(f'<rect x="1310" y="255" width="38" height="160" fill="url(#brickHatch)" stroke="{INK}" stroke-width="1.7"/>')
    s.append(f'<rect x="1332" y="255" width="16" height="160" fill="url(#crossHatch)" opacity="0.55"/>')
    s.append(f'<rect x="1305" y="248" width="48" height="10" fill="{BG}" stroke="{INK}" stroke-width="1.6"/>')
    # Wispy engraved steam curls rising softly
    s.append(f'<path d="M1329,244 C1324,225 1344,215 1336,198 C1329,182 1352,172 1346,156" fill="none" stroke="{INK}" stroke-width="1.2" stroke-opacity="0.55" stroke-dasharray="5 3"/>')
    s.append(f'<path d="M1338,242 C1348,228 1356,216 1350,196" fill="none" stroke="{INK}" stroke-width="1" stroke-opacity="0.42"/>')

    # Main 2-story brick & stone facade
    s.append(f'<rect x="970" y="388" width="350" height="138" fill="url(#brickHatch)" stroke="{INK}" stroke-width="1.9"/>')
    s.append(f'<rect x="1220" y="388" width="100" height="138" fill="url(#crossHatch)" opacity="0.45"/>')
    # Pitched tiled roof + gable wing
    s.append(f'<polygon points="948,388 1145,305 1342,388" fill="url(#hatch45Dense)" stroke="{INK}" stroke-width="2"/>')
    for rx in range(980, 1320, 22):
        s.append(f'<line x1="{rx}" y1="388" x2="1145" y2="305" stroke="{INK}" stroke-width="0.7" stroke-opacity="0.45"/>')
    # Front stone gable bay
    s.append(f'<polygon points="1030,388 1110,322 1190,388" fill="{BG}" stroke="{INK}" stroke-width="1.8"/>')
    s.append(f'<rect x="1030" y="388" width="160" height="138" fill="{BG}" stroke="{INK}" stroke-width="1.8"/>')
    # Arched barn/cellar double wooden doors
    s.append(f'<path d="M1076,526 V462 C1076,438 1144,438 1144,462 V526 Z" fill="url(#vertHatch)" stroke="{INK}" stroke-width="1.8"/>')
    s.append(f'<line x1="1110" y1="444" x2="1110" y2="526" stroke="{INK}" stroke-width="1.5"/>')
    # Arched upper window + rose vent
    s.append(f'<circle cx="1110" cy="364" r="14" fill="url(#crossHatch)" stroke="{INK}" stroke-width="1.5"/>')
    for wx in (992, 1218, 1268):
        s.append(f'<path d="M{wx},465 V422 C{wx},410 {wx+26},410 {wx+26},422 V465 Z" fill="url(#crossHatch)" stroke="{INK}" stroke-width="1.5"/>')
        s.append(f'<line x1="{wx+13}" y1="412" x2="{wx+13}" y2="465" stroke="{BG}" stroke-width="1.2"/>')
        s.append(f'<line x1="{wx}" y1="440" x2="{wx+26}" y2="440" stroke="{BG}" stroke-width="1.2"/>')
    # Side porch lean-to with stacked barrels (shifted cleanly right of bridge end)
    s.append(f'<polygon points="910,458 972,428 972,526 910,526" fill="url(#hatch45)" stroke="{INK}" stroke-width="1.7"/>')
    s.append(oak_barrel(934, 498, w=36, h=46, horiz=False))
    s.append(oak_barrel(962, 498, w=36, h=46, horiz=False))
    s.append('</g>')

    # Rolling hillside trees behind bridge & brewery (Left & Right)
    def pine_tree(cx, base_y, h=110):
        parts = [f'<g transform="translate({cx},{base_y})">']
        parts.append(f'<line x1="0" y1="0" x2="0" y2="{-h}" stroke="{INK}" stroke-width="2"/>')
        for step in range(5):
            y = -h * (0.2 + step * 0.16)
            w = (5 - step) * (h * 0.085)
            parts.append(f'<path d="M0,{y-18:.1f} L{-w:.1f},{y:.1f} L{w:.1f},{y:.1f} Z" fill="url(#crossHatchDense)" stroke="{INK}" stroke-width="1.2"/>')
        parts.append('</g>')
        return "\n".join(parts)

    def broadleaf_tree(cx, base_y, r=42):
        return (
            f'<g transform="translate({cx},{base_y})">'
            f'<path d="M-4,0 L-2,-{r*0.9:.1f} L4,-{r*0.9:.1f} L6,0 Z" fill="url(#vertHatch)" stroke="{INK}" stroke-width="1.5"/>'
            f'<path d="M{-r*0.9:.1f},-{r*0.95:.1f} C{-r*1.2:.1f},-{r*1.5:.1f} {-r*0.6:.1f},-{r*2.1:.1f} 0,-{r*2.0:.1f} C{r*0.7:.1f},-{r*2.1:.1f} {r*1.2:.1f},-{r*1.5:.1f} {r*0.9:.1f},-{r*0.95:.1f} C{r*0.5:.1f},-{r*0.7:.1f} {-r*0.5:.1f},-{r*0.7:.1f} {-r*0.9:.1f},-{r*0.95:.1f} Z" fill="url(#crossHatch)" stroke="{INK}" stroke-width="1.6"/>'
            f'</g>'
        )

    for tx, ty, th in [(115, 495, 118), (165, 492, 95), (210, 498, 128), (1440, 520, 130), (1492, 524, 105), (1545, 518, 118)]:
        s.append(pine_tree(tx, ty, th))
    s.append(broadleaf_tree(78, 510, 44))
    s.append(broadleaf_tree(825, 515, 38))

    # Calm river plane (y=525..760)
    s.append(f'<rect x="0" y="525" width="1600" height="235" fill="{BG}"/>')

    # Three-Arch Stone Bridge spanning x=230..850 across river, road level y=506
    s.append('<g id="stone-bridge">')
    bridge_path = (
        "M140,518 C200,502 250,492 310,492 L790,492 C850,492 910,506 960,524 "
        "L960,582 L820,582 A64,58 0 0 0 692,582 "
        "L650,582 A68,62 0 0 0 514,582 "
        "L470,582 A64,58 0 0 0 342,582 "
        "L140,582 Z"
    )
    s.append(f'<path d="{bridge_path}" fill="{BG}" stroke="{INK}" stroke-width="2"/>')
    # Stone masonry shading on bridge spandrels & piers
    s.append(f'<path d="{bridge_path}" fill="url(#horizHatch)" opacity="0.48"/>')
    # Bridge parapet wall & coping stones
    s.append(f'<path d="M160,504 C220,486 260,478 310,478 H790 C845,478 890,488 945,508" fill="none" stroke="{INK}" stroke-width="2.2"/>')
    s.append(f'<path d="M160,492 C220,474 260,466 310,466 H790 C845,466 890,476 945,496" fill="none" stroke="{INK}" stroke-width="1.3"/>')
    for px in range(280, 810, 48):
        s.append(f'<line x1="{px}" y1="466" x2="{px}" y2="492" stroke="{INK}" stroke-width="1.1"/>')
    # Cutwaters / arch undersides darkened with crosshatch
    for cx_a, rx_a in [(406, 64), (582, 68), (756, 64)]:
        s.append(f'<path d="M{cx_a-rx_a},582 A{rx_a},{rx_a*0.9:.0f} 0 0 1 {cx_a+rx_a},582 A{rx_a},{rx_a*0.7:.0f} 0 0 0 {cx_a-rx_a},582 Z" fill="url(#crossHatchDense)" stroke="{INK}" stroke-width="1.4"/>')
    s.append('</g>')

    # Vintage Horse-Drawn Barrel Delivery Wagon on Bridge (x=470..640)
    s.append('<g id="delivery-wagon" transform="translate(475,466)">')
    # Cart bed
    s.append(f'<rect x="65" y="-26" width="88" height="16" fill="url(#hatch45)" stroke="{INK}" stroke-width="1.6"/>')
    # Barrels stacked on cart
    s.append(f'<circle cx="88" cy="-37" r="12" fill="url(#crossHatch)" stroke="{INK}" stroke-width="1.5"/>')
    s.append(f'<circle cx="114" cy="-37" r="12" fill="url(#crossHatch)" stroke="{INK}" stroke-width="1.5"/>')
    s.append(f'<circle cx="138" cy="-35" r="11" fill="url(#crossHatch)" stroke="{INK}" stroke-width="1.5"/>')
    s.append(f'<circle cx="101" cy="-54" r="11" fill="url(#hatch45)" stroke="{INK}" stroke-width="1.4"/>')
    # Coach driver silhouette seated front
    s.append(f'<path d="M58,-26 L56,-46 L68,-44 L70,-26 Z" fill="{INK}"/>')
    s.append(f'<circle cx="62" cy="-52" r="5" fill="{INK}"/>')
    s.append(f'<path d="M54,-54 H72 L67,-59 H59 Z" fill="{INK}"/>')
    # Spoked wooden wagon wheels
    for wx, wr in [(82, 16), (138, 19)]:
        s.append(f'<circle cx="{wx}" cy="-10" r="{wr}" fill="{BG}" stroke="{INK}" stroke-width="2.2"/>')
        s.append(f'<circle cx="{wx}" cy="-10" r="3" fill="{INK}"/>')
        for a in range(0, 180, 30):
            dx = wr * math.cos(math.radians(a))
            dy = wr * math.sin(math.radians(a))
            s.append(f'<line x1="{wx-dx:.1f}" y1="{-10-dy:.1f}" x2="{wx+dx:.1f}" y2="{-10+dy:.1f}" stroke="{INK}" stroke-width="1"/>')
    # Graceful engraving draft horse pulling left
    s.append(f'<path d="M40,-27 C47,-27 52,-21 53,-14 C55,-20 58,-24 61,-19 C60,-11 54,-8 50,-11 L49,0 H45 L44,-14 C35,-12 24,-13 18,-15 L15,0 H11 L13,-16 L5,-2 L1,-3 L10,-22 C5,-25 0,-30 -6,-33 L-16,-29 L-17,-34 L-8,-43 C-5,-48 -1,-49 2,-45 C4,-42 6,-36 14,-31 C22,-31 32,-30 40,-27 Z" fill="{INK}"/>')
    s.append(f'<path d="M2,-45 L6,-49 M4,-43 L8,-47" stroke="{INK}" stroke-width="1.4" stroke-linecap="round"/>')
    s.append(f'<line x1="16" y1="-21" x2="65" y2="-20" stroke="{INK}" stroke-width="1.2"/>')
    s.append(f'<path d="M48,-24 Q55,-18 62,-24" fill="none" stroke="{INK}" stroke-width="1"/>')
    s.append('</g>')

    # Foreground grassy banks left & right
    s.append(f'<path d="M0,506 Q130,516 250,564 T0,625 Z" fill="url(#crossHatch)" stroke="{INK}" stroke-width="1.5"/>')
    s.append(f'<path d="M1600,518 Q1380,528 1180,572 L1600,635 Z" fill="url(#crossHatch)" stroke="{INK}" stroke-width="1.5"/>')

    # Water reflections and ripples in the river
    for i in range(42):
        ry = 588 + i * 3.8
        rx = 180 + (i * 53) % 780
        rw = 48 + (i * 37) % 145
        s.append(f'<line x1="{rx}" y1="{ry:.1f}" x2="{min(1560, rx+rw)}" y2="{ry:.1f}" stroke="{INK}" stroke-width="{0.7 + (i%2)*0.45:.2f}" stroke-opacity="{0.25 + (i%5)*0.11:.2f}"/>')

    # Reeds along foreground river edges
    for rcx in (195, 208, 224, 1280, 1300, 1322):
        s.append(f'<path d="M{rcx},635 Q{rcx-8},595 {rcx-4},566 M{rcx+4},635 Q{rcx+10},600 {rcx+14},574" fill="none" stroke="{INK}" stroke-width="1.25"/>')
        s.append(f'<ellipse cx="{rcx-4}" cy="574" rx="2.2" ry="7" fill="{INK}"/>')

    s.append('</svg>')
    return "\n".join(s)


def make_beer(kind: str):
    """Square 620x620 engraved botanical & glassware illustration for each of the 6 styles."""
    W, H = 620, 620
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">']
    s.append(defs_common())

    # Subtle engraved elliptical specimen plate shadow beneath glass
    s.append(f'<ellipse cx="310" cy="522" rx="165" ry="20" fill="url(#horizHatch)" stroke="{INK}" stroke-width="1" stroke-opacity="0.45"/>')

    if kind == "ipa":
        # Tulip IPA glass + 3 hop cones + citrus peel twist + hop leaf
        s.append(hop_leaf(205, 365, 1.35, -35))
        s.append(hop_cone(195, 452, 1.35, -18))
        s.append(hop_cone(428, 435, 1.25, 22))
        s.append(hop_cone(410, 345, 1.05, 10))
        # Citrus peel curl right side
        s.append(f'<path d="M430,485 C468,465 485,432 456,412 C432,398 418,424 442,434 C460,440 460,456 444,468" fill="{BG}" stroke="{INK}" stroke-width="2.2" stroke-linecap="round"/>')
        # Glass base & ribbed stem
        s.append(f'<ellipse cx="310" cy="508" rx="68" ry="12" fill="url(#hatch45)" stroke="{INK}" stroke-width="2"/>')
        s.append(f'<path d="M294,405 L298,498 Q310,504 322,498 L326,405 Z" fill="{BG}" stroke="{INK}" stroke-width="2"/>')
        for ry in (428, 444, 460, 476):
            s.append(f'<ellipse cx="310" cy="{ry}" rx="15" ry="4" fill="url(#crossHatch)" stroke="{INK}" stroke-width="1.2"/>')
        # Tulip bowl
        s.append(f'<path d="M242,148 C236,225 224,295 232,350 C242,398 282,412 310,412 C338,412 378,398 388,350 C396,295 384,225 378,148 Z" fill="{BG}" stroke="{INK}" stroke-width="2.2"/>')
        # Liquid fill (golden-amber medium crosshatch)
        s.append(f'<path d="M241,208 C235,260 227,308 235,350 C244,394 282,406 310,406 C338,406 376,394 385,350 C393,308 385,260 379,208 Z" fill="url(#hatch45)" opacity="0.72"/>')
        s.append(f'<path d="M332,208 C335,280 330,365 310,406 C338,406 376,394 385,350 C393,308 385,260 379,208 Z" fill="url(#crossHatch)" opacity="0.58"/>')
        # Rim & creamy foam head
        s.append(f'<path d="M241,208 C258,218 282,216 310,214 C342,212 364,218 379,208 C380,178 368,142 345,138 C332,126 294,126 278,138 C252,140 242,175 241,208 Z" fill="{BG}" stroke="{INK}" stroke-width="1.8"/>')
        s.append(f'<ellipse cx="310" cy="148" rx="68" ry="11" fill="none" stroke="{INK}" stroke-width="1.6"/>')
        # Vertical glass reflection + bubbles
        s.append(f'<path d="M258,232 C254,280 250,330 264,376" fill="none" stroke="{BG}" stroke-width="6" stroke-linecap="round"/>')
        for bx, by, br in [(295, 290, 2.2), (312, 260, 2.8), (305, 338, 1.8), (324, 315, 2.1)]:
            s.append(f'<circle cx="{bx}" cy="{by}" r="{br}" fill="{BG}" stroke="{INK}" stroke-width="1"/>')

    elif kind == "stout":
        # Heavy snifter glass + charred oak stave + cacao pod + coffee beans
        # Oak stave behind-right
        s.append(f'<path d="M392,250 C425,290 448,370 434,492 L468,484 C478,365 456,282 422,240 Z" fill="url(#vertHatch)" stroke="{INK}" stroke-width="2"/>')
        s.append(f'<path d="M402,262 C432,305 450,382 440,485" fill="none" stroke="{INK}" stroke-width="1.1"/>')
        # Snifter foot & short thick stem
        s.append(f'<ellipse cx="290" cy="508" rx="66" ry="12" fill="url(#hatch45)" stroke="{INK}" stroke-width="2"/>')
        s.append(f'<rect x="278" y="425" width="24" height="78" fill="{BG}" stroke="{INK}" stroke-width="2"/>')
        # Wide rounded snifter bowl
        s.append(f'<path d="M226,188 C206,245 196,320 218,378 C236,420 266,432 290,432 C314,432 344,420 362,378 C384,320 374,245 354,188 Z" fill="{BG}" stroke="{INK}" stroke-width="2.2"/>')
        # Dark crosshatched stout body
        s.append(f'<path d="M217,246 C203,294 202,340 220,378 C238,415 266,426 290,426 C314,426 342,415 360,378 C378,340 377,294 363,246 Z" fill="url(#crossHatchDense)" opacity="0.92"/>')
        # Creamy tan nitro foam head
        s.append(f'<path d="M217,246 C248,258 332,258 363,246 C362,216 355,196 348,186 C322,194 258,194 232,186 C225,196 218,216 217,246 Z" fill="url(#stipple)" stroke="{INK}" stroke-width="1.8"/>')
        s.append(f'<ellipse cx="290" cy="188" rx="64" ry="11" fill="{BG}" stroke="{INK}" stroke-width="1.8"/>')
        # Curved reflection arc
        s.append(f'<path d="M236,265 C224,308 228,348 248,386" fill="none" stroke="{BG}" stroke-width="6.5" stroke-linecap="round"/>')
        # Cacao pod + coffee beans foreground left & right
        s.append(f'<g transform="translate(178,472) rotate(-25)">')
        s.append(f'<path d="M-42,0 C-22,-22 22,-22 44,0 C22,22 -22,22 -42,0 Z" fill="{BG}" stroke="{INK}" stroke-width="2"/>')
        s.append(f'<path d="M-36,0 Q0,-10 36,0 M-32,4 Q0,12 32,4" fill="none" stroke="{INK}" stroke-width="1.2"/>')
        for sx in (-16, 0, 16):
            s.append(f'<ellipse cx="{sx}" cy="0" rx="6" ry="4.5" fill="url(#crossHatch)" stroke="{INK}" stroke-width="1.1"/>')
        s.append('</g>')
        for bx, by, rot in [(385, 495, 20), (412, 505, -35), (432, 488, 12)]:
            s.append(f'<g transform="translate({bx},{by}) rotate({rot})"><ellipse rx="11" ry="8" fill="url(#crossHatchDense)" stroke="{INK}" stroke-width="1.5"/><path d="M-9,0 Q0,3 9,0" stroke="{BG}" stroke-width="1.2" fill="none"/></g>')

    elif kind == "pilsner":
        # Tall slender pilsner flute + Andean mountain contour linework + tall barley stalks
        # Mountain ridges behind
        s.append(f'<path d="M118,415 L195,310 L248,365 L335,280 L418,358 L498,395" fill="none" stroke="{INK}" stroke-width="1.5" stroke-opacity="0.72"/>')
        s.append(f'<path d="M150,415 L220,340 L270,382 M335,280 L368,362 L392,340" fill="none" stroke="{INK}" stroke-width="0.95" stroke-opacity="0.5"/>')
        s.append(barley_stalk(175, 515, length=240, angle=-14, curve=-20, grains=11, scale=1.0))
        s.append(barley_stalk(445, 515, length=230, angle=14, curve=18, grains=10, scale=0.96))
        # Tall conical Pilsner flute
        s.append(f'<ellipse cx="310" cy="512" rx="56" ry="10" fill="url(#hatch45)" stroke="{INK}" stroke-width="2"/>')
        s.append(f'<path d="M292,475 L298,508 H322 L328,475 Z" fill="{BG}" stroke="{INK}" stroke-width="2"/>')
        s.append(f'<path d="M250,122 L286,476 Q310,484 334,476 L370,122 Z" fill="{BG}" stroke="{INK}" stroke-width="2.2"/>')
        # Crisp golden lager hatch
        s.append(f'<path d="M258,195 L288,472 Q310,479 332,472 L362,195 Z" fill="url(#vertHatch)" opacity="0.58"/>')
        s.append(f'<path d="M326,195 L312,475 Q324,476 332,472 L362,195 Z" fill="url(#hatch45)" opacity="0.55"/>')
        # Thick crisp foam collar
        s.append(f'<path d="M257,195 Q310,204 363,195 L370,122 Q310,132 250,122 Z" fill="{BG}" stroke="{INK}" stroke-width="1.8"/>')
        s.append(f'<path d="M250,122 C265,104 295,100 312,106 C334,98 362,108 370,122" fill="{BG}" stroke="{INK}" stroke-width="1.8"/>')
        s.append(f'<ellipse cx="310" cy="122" rx="60" ry="8" fill="none" stroke="{INK}" stroke-width="1.3"/>')
        s.append(f'<line x1="274" y1="210" x2="296" y2="452" stroke="{BG}" stroke-width="5.5" stroke-linecap="round"/>')

    elif kind == "amber":
        # Nonic pint glass + caramelized malt scoop + toasted barley & oak leaves
        s.append(barley_stalk(175, 510, length=210, angle=-22, curve=-16, grains=9, scale=0.95))
        # Oak/autumn botanical leaves right
        for cx, cy, rot in [(438, 390, 28), (455, 455, 52)]:
            s.append(f'<g transform="translate({cx},{cy}) rotate({rot})">')
            s.append(f'<path d="M0,45 C-20,30 -24,0 -10,-32 C-4,-45 0,-52 0,-52 C0,-52 4,-45 10,-32 C24,0 20,30 0,45 Z" fill="url(#hatch45)" stroke="{INK}" stroke-width="1.7"/>')
            s.append(f'<path d="M0,45 V-50 M0,15 L-13,2 M0,15 L13,2 M0,-10 L-10,-22 M0,-10 L10,-22" stroke="{INK}" stroke-width="1.2" fill="none"/>')
            s.append('</g>')
        # Nonic pint glass silhouette (distinct bulge near top)
        s.append(f'<path d="M244,142 L238,205 C234,226 248,242 252,265 L268,498 Q310,510 352,498 L368,265 C372,242 386,226 382,205 L376,142 Z" fill="{BG}" stroke="{INK}" stroke-width="2.2"/>')
        # Toasted amber hatch
        s.append(f'<path d="M241,208 C236,226 248,242 252,265 L268,494 Q310,505 352,494 L368,265 C372,242 384,226 379,208 Z" fill="url(#hatch45Dense)" opacity="0.78"/>')
        s.append(f'<path d="M326,208 L314,499 Q336,499 352,494 L368,265 C372,242 384,226 379,208 Z" fill="url(#crossHatch)" opacity="0.62"/>')
        # Foam crown
        s.append(f'<path d="M240,208 Q310,218 380,208 L376,142 Q310,152 244,142 Z" fill="{BG}" stroke="{INK}" stroke-width="1.8"/>')
        s.append(f'<ellipse cx="310" cy="142" rx="66" ry="10" fill="{BG}" stroke="{INK}" stroke-width="1.8"/>')
        s.append(f'<path d="M262,226 L282,474" stroke="{BG}" stroke-width="6" stroke-linecap="round"/>')
        # Foreground malt grains pile left
        for gx, gy, gr in [(198, 502, 20), (218, 510, -15), (236, 504, 35), (212, 492, -40)]:
            s.append(f'<ellipse cx="{gx}" cy="{gy}" rx="10" ry="5.5" transform="rotate({gr} {gx} {gy})" fill="url(#crossHatch)" stroke="{INK}" stroke-width="1.4"/>')

    elif kind == "blonde":
        # Stemmed Belgian goblet + hexagonal honeycomb + chamomile blossoms + wheat ears
        s.append(barley_stalk(176, 506, length=210, angle=-18, curve=-18, grains=9, scale=0.92))
        # Chamomile flowers bottom left & top right
        for fx, fy, fr in [(208, 456, 26), (434, 358, 22)]:
            s.append(f'<g transform="translate({fx},{fy})">')
            for a in range(0, 360, 30):
                px = (fr * 0.72) * math.cos(math.radians(a))
                py = (fr * 0.72) * math.sin(math.radians(a))
                s.append(f'<ellipse cx="{px:.1f}" cy="{py:.1f}" rx="{fr*0.42:.1f}" ry="{fr*0.18:.1f}" transform="rotate({a} {px:.1f} {py:.1f})" fill="{BG}" stroke="{INK}" stroke-width="1.3"/>')
            s.append(f'<circle r="{fr*0.32:.1f}" fill="url(#crossHatch)" stroke="{INK}" stroke-width="1.5"/>')
            s.append('</g>')
        # Honeycomb hexagonal plate bottom right
        s.append('<g transform="translate(425,470) rotate(12)">')
        s.append(f'<path d="M-44,-22 L0,-44 L44,-22 L44,22 L0,44 L-44,22 Z" fill="{BG}" stroke="{INK}" stroke-width="2"/>')
        for hx, hy in [(-18, -10), (0, -20), (18, -10), (-18, 12), (0, 2), (18, 12), (0, 24)]:
            pts = " ".join(f"{hx + 10*math.cos(math.radians(60*k+30)):.1f},{hy + 10*math.sin(math.radians(60*k+30)):.1f}" for k in range(6))
            s.append(f'<polygon points="{pts}" fill="url(#hatch45)" stroke="{INK}" stroke-width="1.3"/>')
        s.append('</g>')
        # Chalice / goblet
        s.append(f'<ellipse cx="305" cy="508" rx="64" ry="12" fill="url(#hatch45)" stroke="{INK}" stroke-width="2"/>')
        s.append(f'<path d="M294,358 C297,418 297,462 290,504 H320 C313,462 313,418 316,358 Z" fill="{BG}" stroke="{INK}" stroke-width="2"/>')
        s.append(f'<path d="M222,162 C214,260 226,356 305,362 C384,356 396,260 388,162 Z" fill="{BG}" stroke="{INK}" stroke-width="2.2"/>')
        s.append(f'<path d="M220,214 C222,285 242,350 305,356 C368,350 388,285 390,214 Z" fill="url(#vertHatch)" opacity="0.52"/>')
        s.append(f'<path d="M335,214 C338,275 330,335 305,356 C368,350 388,285 390,214 Z" fill="url(#hatch45)" opacity="0.5"/>')
        s.append(f'<path d="M220,214 Q305,226 390,214 L388,162 Q305,174 222,162 Z" fill="{BG}" stroke="{INK}" stroke-width="1.8"/>')
        s.append(f'<ellipse cx="305" cy="162" rx="83" ry="12" fill="none" stroke="{INK}" stroke-width="1.8"/>')
        s.append(f'<path d="M242,235 C242,276 254,316 276,336" fill="none" stroke="{BG}" stroke-width="5.5" stroke-linecap="round"/>')

    elif kind == "porter":
        # Heavy dimpled/faceted beer stein (jarra) + split oak firewood logs + juniper sprigs + subtle smoke curl
        # Subtle smoked oak aroma curls
        s.append(f'<path d="M168,425 C154,395 182,370 166,340 M184,412 C172,388 194,365 182,340" fill="none" stroke="{INK}" stroke-width="1.2" stroke-opacity="0.45" stroke-dasharray="4 3"/>')
        # Firewood logs stacked bottom-left
        s.append(f'<g transform="translate(178,488) rotate(-14)">')
        s.append(f'<rect x="-72" y="-20" width="142" height="40" rx="6" fill="url(#vertHatch)" stroke="{INK}" stroke-width="1.9"/>')
        s.append(f'<ellipse cx="-69" cy="0" rx="11" ry="20" fill="{BG}" stroke="{INK}" stroke-width="1.9"/>')
        s.append(f'<ellipse cx="-69" cy="0" rx="6" ry="11" fill="none" stroke="{INK}" stroke-width="1.1"/>')
        s.append('</g>')
        s.append(f'<g transform="translate(198,452) rotate(8)">')
        s.append(f'<rect x="-56" y="-15" width="110" height="30" rx="5" fill="url(#crossHatch)" stroke="{INK}" stroke-width="1.8"/>')
        s.append(f'<ellipse cx="-53" cy="0" rx="9" ry="15" fill="{BG}" stroke="{INK}" stroke-width="1.8"/>')
        s.append('</g>')
        # Juniper sprigs right
        s.append(f'<path d="M405,498 C440,462 465,412 460,360" fill="none" stroke="{INK}" stroke-width="1.8"/>')
        for jx, jy in [(428, 465), (446, 432), (455, 396)]:
            s.append(f'<circle cx="{jx}" cy="{jy}" r="6.5" fill="url(#crossHatchDense)" stroke="{INK}" stroke-width="1.4"/>')
            s.append(f'<circle cx="{jx+10}" cy="{jy+6}" r="5.5" fill="url(#crossHatch)" stroke="{INK}" stroke-width="1.3"/>')
            s.append(f'<path d="M{jx-10},{jy-12} L{jx-2},{jy-2} M{jx+14},{jy-12} L{jx+6},{jy-2}" stroke="{INK}" stroke-width="1.3"/>')
        # Handle on right of tankard
        s.append(f'<path d="M368,238 C422,238 424,424 368,424" fill="none" stroke="{INK}" stroke-width="18" stroke-linecap="round"/>')
        s.append(f'<path d="M368,238 C422,238 424,424 368,424" fill="none" stroke="{BG}" stroke-width="13" stroke-linecap="round"/>')
        s.append(f'<path d="M368,238 C422,238 424,424 368,424" fill="none" stroke="{INK}" stroke-width="1.8"/>')
        # Heavy glass tankard body
        s.append(f'<path d="M214,174 L222,492 C222,508 358,508 358,492 L366,174 Z" fill="{BG}" stroke="{INK}" stroke-width="2.3"/>')
        s.append(f'<path d="M216,232 L223,490 C223,504 357,504 357,490 L364,232 Z" fill="url(#crossHatchDense)" opacity="0.9"/>')
        # Dimple facet grid overlaid on dark porter
        for dy in (272, 336, 400):
            for dx in (244, 290, 336):
                s.append(f'<ellipse cx="{dx}" cy="{dy}" rx="18" ry="24" fill="{BG}" fill-opacity="0.16" stroke="{INK}" stroke-width="1.4"/>')
                s.append(f'<path d="M{dx-11},{dy-14} A14,18 0 0 0 {dx-11},{dy+14}" fill="none" stroke="{BG}" stroke-width="2.2" stroke-opacity="0.72"/>')
        # Thick base & rim
        s.append(f'<path d="M221,458 Q290,468 359,458 L358,492 C358,508 222,508 222,492 Z" fill="url(#vertHatch)" stroke="{INK}" stroke-width="2"/>')
        s.append(f'<path d="M215,232 Q290,242 365,232 L366,174 Q290,184 214,174 Z" fill="{BG}" stroke="{INK}" stroke-width="1.9"/>')
        s.append(f'<ellipse cx="290" cy="174" rx="76" ry="10" fill="{BG}" stroke="{INK}" stroke-width="1.9"/>')

    s.append('</svg>')
    return "\n".join(s)


ITEMS = [
    ("hero-cerveceria", make_hero(), (760, 642), 78),
    ("historia-proceso", make_historia(), (760, 566), 78),
    ("footer-paisaje", make_footer_paisaje(), (1440, 684), 78),
    ("beer-ipa", make_beer("ipa"), (440, 440), 80),
    ("beer-stout", make_beer("stout"), (440, 440), 80),
    ("beer-pilsner", make_beer("pilsner"), (440, 440), 80),
    ("beer-amber", make_beer("amber"), (440, 440), 80),
    ("beer-blonde", make_beer("blonde"), (440, 440), 80),
    ("beer-porter", make_beer("porter"), (440, 440), 80),
]

os.makedirs(RAW_DIR, exist_ok=True)
os.makedirs(ASSETS_DIR, exist_ok=True)

for name, svg_str, size, quality in ITEMS:
    svg_path = os.path.join(RAW_DIR, f"{name}.svg")
    html_path = os.path.join(RAW_DIR, f"{name}.html")
    png_path = os.path.join(RAW_DIR, f"{name}.png")
    webp_path = os.path.join(ASSETS_DIR, f"{name}.webp")

    with open(svg_path, "w", encoding="utf-8") as f:
        f.write(svg_str)

    # Render via HTML wrapper in headless Chrome for crisp target pixel size
    w, h = size
    html = f"""<!doctype html><html><body style="margin:0;background:#ffffff;overflow:hidden;">
    <img src="{name}.svg" width="{w}" height="{h}" style="display:block;width:{w}px;height:{h}px;">
    </body></html>"""
    with open(html_path, "w", encoding="utf-8") as f:
        f.write(html)

    if os.path.exists(png_path):
        os.remove(png_path)

    cmd = [
        CHROME,
        "--headless=new",
        "--disable-gpu",
        f"--window-size={w},{h}",
        "--hide-scrollbars",
        f"--screenshot={png_path}",
        f"file:///{html_path.replace(os.sep, '/')}",
    ]
    subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    for _ in range(30):
        if os.path.exists(png_path) and os.path.getsize(png_path) > 1000:
            break
        time.sleep(0.1)

    with Image.open(png_path) as im:
        rgb = im.convert("RGB")
        rgb.save(webp_path, format="WEBP", quality=quality, method=6)
    print(f"Built {name}.webp ({os.path.getsize(webp_path)} bytes)")
