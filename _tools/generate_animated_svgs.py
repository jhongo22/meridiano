"""
Build crisp, self-contained, animated pen-and-ink SVG illustrations in deep forest green (#2b3a30)
for Cerveceria Artesanal Meridiano so every illustration blends seamlessly via mix-blend-mode: multiply
and has authentic, organic motion (bubbles, steam, swaying botanicals, manometer dial, trotting horses,
rotating spoked wheels, trailing dust, and rippling river).
"""
import json
import math
import os

INK = "#2b3a30"
PAPER = "#ebeee7"
RAW_DIR = r"D:\Jhongo\COSAS DE GCRISK\demos-autonomek\meridiano\_raw"


def shared_svg_defs() -> str:
    """Global hidden SVG defining reusable engraving hatching patterns for inline SVGs."""
    return f"""<svg class="svg-defs" width="0" height="0" aria-hidden="true" focusable="false" style="position:absolute;width:0;height:0;overflow:hidden;">
  <defs>
    <pattern id="eng-hatch" width="5" height="5" patternUnits="userSpaceOnUse" patternTransform="rotate(38)">
      <line x1="0" y1="0" x2="0" y2="5" stroke="{INK}" stroke-width="0.95" stroke-opacity="0.72"/>
    </pattern>
    <pattern id="eng-hatch-dense" width="3.4" height="3.4" patternUnits="userSpaceOnUse" patternTransform="rotate(38)">
      <line x1="0" y1="0" x2="0" y2="3.4" stroke="{INK}" stroke-width="1.05" stroke-opacity="0.88"/>
    </pattern>
    <pattern id="eng-cross" width="4.2" height="4.2" patternUnits="userSpaceOnUse">
      <line x1="0" y1="0" x2="4.2" y2="4.2" stroke="{INK}" stroke-width="0.95" stroke-opacity="0.82"/>
      <line x1="4.2" y1="0" x2="0" y2="4.2" stroke="{INK}" stroke-width="0.85" stroke-opacity="0.65"/>
    </pattern>
    <pattern id="eng-cross-dense" width="3.2" height="3.2" patternUnits="userSpaceOnUse">
      <line x1="0" y1="0" x2="3.2" y2="3.2" stroke="{INK}" stroke-width="1.15" stroke-opacity="0.92"/>
      <line x1="3.2" y1="0" x2="0" y2="3.2" stroke="{INK}" stroke-width="1.05" stroke-opacity="0.82"/>
    </pattern>
    <pattern id="eng-horiz" width="6" height="4" patternUnits="userSpaceOnUse">
      <line x1="0" y1="2" x2="6" y2="2" stroke="{INK}" stroke-width="0.85" stroke-opacity="0.55"/>
    </pattern>
    <pattern id="eng-vert" width="4.2" height="8" patternUnits="userSpaceOnUse">
      <line x1="2" y1="0" x2="2" y2="8" stroke="{INK}" stroke-width="0.9" stroke-opacity="0.65"/>
    </pattern>
    <pattern id="eng-brick" width="16" height="9" patternUnits="userSpaceOnUse">
      <path d="M0 0 H16 M0 4.5 H16 M8 0 V4.5 M0 4.5 V9 M16 4.5 V9" stroke="{INK}" stroke-width="0.85" stroke-opacity="0.72" fill="none"/>
    </pattern>
    <pattern id="eng-stipple" width="7" height="7" patternUnits="userSpaceOnUse">
      <circle cx="1.5" cy="2" r="0.7" fill="{INK}" fill-opacity="0.65"/>
      <circle cx="5" cy="5.2" r="0.6" fill="{INK}" fill-opacity="0.55"/>
      <circle cx="5.2" cy="1.2" r="0.5" fill="{INK}" fill-opacity="0.4"/>
    </pattern>
  </defs>
</svg>"""


def hop_cone(cx, cy, scale=1.0, rot=0.0):
    rows = [
        (0, -24, 14, 16), (-9, -14, 14, 17), (9, -14, 14, 17),
        (-12, -2, 15, 18), (0, -4, 15, 18), (12, -2, 15, 18),
        (-10, 10, 14, 17), (0, 9, 14, 18), (10, 10, 14, 17),
        (-6, 20, 11, 15), (6, 20, 11, 15), (0, 29, 9, 13),
    ]
    d_all = " ".join(
        f"M{x},{y-h/2:.1f} C{x+w:.1f},{y-h*0.15:.1f} {x+w*0.75:.1f},{y+h*0.75:.1f} {x},{y+h:.1f} C{x-w*0.75:.1f},{y+h*0.75:.1f} {x-w:.1f},{y-h*0.15:.1f} {x},{y-h/2:.1f} Z"
        for x, y, w, h in rows
    )
    return (
        f'<g transform="translate({cx:.1f},{cy:.1f}) rotate({rot:.1f}) scale({scale:.2f})">'
        f'<path d="M0 -34 C-2 -42, 4 -48, 8 -52" fill="none" stroke="{INK}" stroke-width="1.8" stroke-linecap="round"/>'
        f'<path d="{d_all}" fill="{PAPER}" stroke="{INK}" stroke-width="1.35" stroke-linejoin="round"/>'
        f'<path d="{d_all}" fill="url(#eng-hatch)" opacity="0.55" pointer-events="none"/>'
        f"</g>"
    )


def hop_leaf(cx, cy, scale=1.0, rot=0.0):
    return (
        f'<g transform="translate({cx:.1f},{cy:.1f}) rotate({rot:.1f}) scale({scale:.2f})">'
        f'<path d="M0,34 C-6,22 -28,24 -36,10 C-29,4 -39,-4 -30,-11 C-20,-13 -22,-28 -12,-34 C-5,-30 0,-42 0,-42 C0,-42 5,-30 12,-34 C22,-28 20,-13 30,-11 C39,-4 29,4 36,10 C28,24 6,22 0,34 Z" fill="{PAPER}" stroke="{INK}" stroke-width="1.5" stroke-linejoin="round"/>'
        f'<path d="M0,34 C-6,22 -28,24 -36,10 C-29,4 -39,-4 -30,-11 C-20,-13 -22,-28 -12,-34 C-5,-30 0,-42 0,-42 L0,34 Z" fill="url(#eng-hatch)" opacity="0.45"/>'
        f'<path d="M0,44 L0,-39 M0,16 L-24,4 M0,6 L-20,-10 M0,16 L24,4 M0,6 L20,-10 M0,-6 L-12,-24 M0,-6 L12,-24" fill="none" stroke="{INK}" stroke-width="1.15" stroke-linecap="round"/>'
        f"</g>"
    )


def barley_stalk(x0, y0, length=180, angle=-18, curve=22, grains=11, scale=1.0, cls="anim-sway"):
    """Consolidated 3-path barley ear to keep SVG DOM compact while retaining full crosshatching."""
    kernels = []
    awns = []
    for i in range(grains):
        t = 0.36 + 0.62 * (i / max(1, grains - 1))
        px = 2 * (1 - t) * t * (curve * 0.5) + t**2 * curve
        py = -length * t
        for side in (-1, 1):
            ang_rad = math.radians(side * (24 + (i % 2) * 5) + (curve * 0.25))
            ca, sa = math.cos(ang_rad), math.sin(ang_rad)
            kx, ky = px + side * 3.2, py - 2

            def pt(lx, ly):
                return f"{kx + lx * ca - ly * sa:.1f},{ky + lx * sa + ly * ca:.1f}"

            kernels.append(
                f"M{pt(0,0)} C{pt(side*6,-5)} {pt(side*5,-15)} {pt(0,-21)} C{pt(-side*4,-15)} {pt(-side*3,-5)} {pt(0,0)} Z"
            )
            awns.append(f"M{pt(0,-21)} Q{pt(side*3,-38)} {pt(side*1.5,-58)}")
    k_d = " ".join(kernels)
    a_d = " ".join(awns)
    return (
        f'<g transform="translate({x0:.1f},{y0:.1f}) rotate({angle:.1f}) scale({scale:.2f})"><g class="{cls}" style="transform-origin:0 0;">'
        f'<path d="M0,0 Q{curve*0.5:.1f},{-length*0.5:.1f} {curve:.1f},{-length:.1f}" fill="none" stroke="{INK}" stroke-width="1.7"/>'
        f'<path d="{a_d}" fill="none" stroke="{INK}" stroke-width="0.85" stroke-opacity="0.85"/>'
        f'<path d="{k_d}" fill="{PAPER}" stroke="{INK}" stroke-width="1.25"/>'
        f'<path d="{k_d}" fill="url(#eng-hatch-dense)" opacity="0.65"/>'
        f"</g></g>"
    )


def oak_barrel(cx, cy, w=116, h=144, horiz=False):
    parts = [f'<g transform="translate({cx:.1f},{cy:.1f})">']
    if not horiz:
        hw, hh, bow = w / 2, h / 2, w * 0.14
        outline = (
            f"M{-hw*0.82:.1f},{-hh:.1f} C{-hw-bow:.1f},{-hh*0.3:.1f} {-hw-bow:.1f},{hh*0.3:.1f} {-hw*0.82:.1f},{hh:.1f} "
            f"Q0,{hh+8:.1f} {hw*0.82:.1f},{hh:.1f} C{hw+bow:.1f},{hh*0.3:.1f} {hw+bow:.1f},{-hh*0.3:.1f} {hw*0.82:.1f},{-hh:.1f} Q0,{-hh-6:.1f} {-hw*0.82:.1f},{-hh:.1f} Z"
        )
        parts.append(f'<path d="{outline}" fill="{PAPER}" stroke="{INK}" stroke-width="1.8"/>')
        shade = (
            f"M{hw*0.18:.1f},{-hh-2:.1f} C{hw*0.35:.1f},{-hh*0.3:.1f} {hw*0.35:.1f},{hh*0.3:.1f} {hw*0.18:.1f},{hh+4:.1f} "
            f"L{hw*0.82:.1f},{hh:.1f} C{hw+bow:.1f},{hh*0.3:.1f} {hw+bow:.1f},{-hh*0.3:.1f} {hw*0.82:.1f},{-hh:.1f} Z"
        )
        parts.append(f'<path d="{shade}" fill="url(#eng-cross)" opacity="0.68"/>')
        parts.append(f'<path d="M{-hw*0.82:.1f},{-hh:.1f} Q0,{-hh+8:.1f} {hw*0.82:.1f},{-hh:.1f}" fill="none" stroke="{INK}" stroke-width="1.2"/>')
        for frac in (-0.55, -0.28, 0.0, 0.28, 0.55):
            x = hw * frac
            parts.append(f'<path d="M{x:.1f},{-hh+2:.1f} Q{x*1.18:.1f},0 {x:.1f},{hh+2:.1f}" fill="none" stroke="{INK}" stroke-width="0.9" stroke-opacity="0.72"/>')
        for yfrac, band in [(-0.74, 9), (-0.34, 8), (0.34, 8), (0.74, 9)]:
            yy = hh * yfrac
            wband = hw * (1.06 if abs(yfrac) < 0.5 else 0.91)
            hoop = f"M{-wband:.1f},{yy-band/2:.1f} Q0,{yy-band/2+6:.1f} {wband:.1f},{yy-band/2:.1f} L{wband:.1f},{yy+band/2:.1f} Q0,{yy+band/2+6:.1f} {-wband:.1f},{yy+band/2:.1f} Z"
            parts.append(f'<path d="{hoop}" fill="url(#eng-cross-dense)" stroke="{INK}" stroke-width="1.35"/>')
        parts.append(f'<ellipse cx="-6" cy="2" rx="5.5" ry="7" fill="{INK}" fill-opacity="0.2" stroke="{INK}" stroke-width="1.4"/>')
    else:
        r = h * 0.44
        parts.append(f'<path d="M{-w*0.2:.1f},{-r:.1f} L{w*0.34:.1f},{-r*0.9:.1f} A{r*0.55:.1f},{r*0.9:.1f} 0 0 1 {w*0.34:.1f},{r*0.9:.1f} L{-w*0.2:.1f},{r:.1f} Z" fill="{PAPER}" stroke="{INK}" stroke-width="1.7"/>')
        parts.append(f'<path d="M{-w*0.18:.1f},{r*0.15:.1f} L{w*0.38:.1f},{r*0.15:.1f} A{r*0.55:.1f},{r*0.9:.1f} 0 0 1 {w*0.34:.1f},{r*0.9:.1f} L{-w*0.2:.1f},{r:.1f} Z" fill="url(#eng-cross)" opacity="0.72"/>')
        for yfrac in (-0.55, -0.2, 0.2, 0.55):
            parts.append(f'<line x1="{-w*0.1:.1f}" y1="{r*yfrac:.1f}" x2="{w*0.42:.1f}" y2="{r*yfrac*0.92:.1f}" stroke="{INK}" stroke-width="0.9" stroke-opacity="0.68"/>')
        for xh in (0.04, 0.24):
            parts.append(f'<path d="M{w*xh:.1f},{-r*0.94:.1f} A{r*0.5:.1f},{r*0.94:.1f} 0 0 1 {w*xh:.1f},{r*0.94:.1f}" fill="none" stroke="{INK}" stroke-width="4.2"/>')
        parts.append(f'<ellipse cx="{-w*0.22:.1f}" cy="0" rx="{r*0.58:.1f}" ry="{r:.1f}" fill="{PAPER}" stroke="{INK}" stroke-width="2"/>')
        parts.append(f'<ellipse cx="{-w*0.22:.1f}" cy="0" rx="{r*0.48:.1f}" ry="{r*0.85:.1f}" fill="url(#eng-vert)" stroke="{INK}" stroke-width="1.2"/>')
        parts.append(f'<circle cx="{-w*0.22:.1f}" cy="{r*0.46:.1f}" r="5.5" fill="{PAPER}" stroke="{INK}" stroke-width="1.4"/>')
        parts.append(f'<path d="M{-w*0.22-2:.1f},{r*0.46:.1f} h-12 v8" fill="none" stroke="{INK}" stroke-width="2.2" stroke-linecap="round"/>')
    parts.append("</g>")
    return "".join(parts)


def make_hero_svg() -> str:
    W, H = 780, 660
    s = [f'<svg class="engraving-svg hero-svg" viewBox="0 0 {W} {H}" role="img" aria-label="Grabado animado de calderas de cobre de fermentación, espigas de cebada y conos de lúpulo">']
    s.append("<defs>")
    s.append(f'<clipPath id="hero-k-clip"><path d="M136,412 C136,498 348,498 348,412 Z"/></clipPath>')
    s.append("</defs>")

    # Slowly rotating engraved celestial astrolabe ring
    s.append(f'<g class="anim-astro" style="transform-origin:390px 305px;" stroke="{INK}" stroke-opacity="0.24" fill="none">')
    s.append('<circle cx="390" cy="305" r="285" stroke-width="1.1" stroke-dasharray="5 6"/>')
    s.append('<circle cx="390" cy="305" r="258" stroke-width="0.9"/>')
    s.append('<ellipse cx="390" cy="305" rx="140" ry="258" stroke-width="0.8"/>')
    s.append('<line x1="85" y1="305" x2="695" y2="305" stroke-width="0.8" stroke-dasharray="3 4"/>')
    s.append("</g>")

    # Platform floor
    s.append(f'<ellipse cx="390" cy="558" rx="310" ry="24" fill="url(#eng-horiz)" stroke="{INK}" stroke-width="1.2" stroke-opacity="0.55"/>')

    # Gentle rising steam curls from pipe union
    s.append(f'<g class="anim-steam" stroke="{INK}" fill="none" stroke-linecap="round">')
    s.append('<path d="M242,148 C232,124 256,105 244,82" stroke-width="1.3" stroke-dasharray="4 3" opacity="0.55"/>')
    s.append('<path d="M258,146 C268,125 250,104 264,84" stroke-width="1.05" stroke-dasharray="3 4" opacity="0.45"/>')
    s.append('<path d="M518,176 C508,154 532,135 520,114" stroke-width="1.2" stroke-dasharray="4 3" opacity="0.5"/>')
    s.append("</g>")

    # Swan-neck pipe joining copper vessels
    s.append(f'<path d="M252,152 C252,70 508,65 508,182 L528,182 C528,44 232,48 232,152 Z" fill="{PAPER}" stroke="{INK}" stroke-width="1.8"/>')
    s.append(f'<path d="M242,152 C242,60 518,56 518,182" fill="none" stroke="{INK}" stroke-width="0.95" stroke-dasharray="2 3"/>')
    s.append(f'<rect x="496" y="172" width="44" height="14" rx="2" fill="url(#eng-hatch)" stroke="{INK}" stroke-width="1.5"/>')

    # Left copper kettle (cx=242)
    s.append('<g id="hero-kettle">')
    for lx in (152, 234, 316):
        s.append(f'<path d="M{lx},475 L{lx-6},546 L{lx+14},546 L{lx+16},475 Z" fill="url(#eng-cross)" stroke="{INK}" stroke-width="1.6"/>')
    s.append(f'<path d="M136,412 C136,498 348,498 348,412 Z" fill="{PAPER}" stroke="{INK}" stroke-width="1.9"/>')
    s.append(f'<path d="M250,412 C258,462 242,494 215,496 L348,496 L348,412 Z" clip-path="url(#hero-k-clip)" fill="url(#eng-cross-dense)" opacity="0.82"/>')
    s.append(f'<path d="M136,412 C136,498 348,498 348,412 Z" fill="none" stroke="{INK}" stroke-width="1.9"/>')
    s.append(f'<rect x="136" y="270" width="212" height="142" fill="{PAPER}" stroke="{INK}" stroke-width="1.9"/>')
    s.append('<rect x="250" y="270" width="98" height="142" fill="url(#eng-hatch-dense)" opacity="0.72"/>')
    s.append('<rect x="292" y="270" width="56" height="142" fill="url(#eng-cross-dense)" opacity="0.78"/>')
    for vx in (178, 226, 276, 314):
        s.append(f'<line x1="{vx}" y1="270" x2="{vx}" y2="412" stroke="{INK}" stroke-width="0.95" stroke-opacity="0.7"/>')
    s.append(f'<rect x="134" y="266" width="216" height="11" rx="2" fill="url(#eng-cross)" stroke="{INK}" stroke-width="1.5"/>')
    s.append(f'<rect x="134" y="406" width="216" height="11" rx="2" fill="url(#eng-cross)" stroke="{INK}" stroke-width="1.5"/>')
    s.append(f'<path d="M136,266 C136,202 192,166 242,166 C292,166 348,202 348,266 Z" fill="{PAPER}" stroke="{INK}" stroke-width="1.9"/>')
    s.append('<path d="M242,166 C292,166 348,202 348,266 L252,266 C258,218 250,188 242,166 Z" fill="url(#eng-hatch-dense)" opacity="0.75"/>')
    s.append(f'<rect x="220" y="150" width="44" height="20" rx="2" fill="url(#eng-hatch)" stroke="{INK}" stroke-width="1.6"/>')
    # Manway
    s.append(f'<circle cx="212" cy="342" r="36" fill="{PAPER}" stroke="{INK}" stroke-width="1.8"/>')
    s.append(f'<circle cx="212" cy="342" r="28" fill="url(#eng-vert)" stroke="{INK}" stroke-width="1.3"/>')
    s.append(f'<rect x="208" y="336" width="38" height="12" rx="3" fill="{PAPER}" stroke="{INK}" stroke-width="1.4"/>')
    # Animated thermometer / pressure dial needle
    s.append(f'<circle cx="288" cy="308" r="14" fill="{PAPER}" stroke="{INK}" stroke-width="1.5"/>')
    s.append(f'<line class="anim-gauge" style="transform-origin:288px 308px;" x1="288" y1="308" x2="296" y2="300" stroke="{INK}" stroke-width="1.6" stroke-linecap="round"/>')
    s.append("</g>")

    # Right fermentation tank (cx=518) with animated sight-glass bubbles
    s.append('<g id="hero-tank">')
    for lx in (434, 512, 590):
        s.append(f'<path d="M{lx},482 L{lx-5},546 L{lx+13},546 L{lx+15},482 Z" fill="url(#eng-cross)" stroke="{INK}" stroke-width="1.6"/>')
    s.append(f'<path d="M422,444 L518,522 L614,444 Z" fill="{PAPER}" stroke="{INK}" stroke-width="1.9"/>')
    s.append('<path d="M518,444 L518,522 L614,444 Z" fill="url(#eng-cross-dense)" opacity="0.82"/>')
    s.append(f'<rect x="422" y="242" width="192" height="202" fill="{PAPER}" stroke="{INK}" stroke-width="1.9"/>')
    s.append('<rect x="526" y="242" width="88" height="202" fill="url(#eng-hatch-dense)" opacity="0.72"/>')
    s.append('<rect x="568" y="242" width="46" height="202" fill="url(#eng-cross-dense)" opacity="0.8"/>')
    s.append(f'<path d="M422,242 C422,190 472,178 518,178 C564,178 614,190 614,242 Z" fill="{PAPER}" stroke="{INK}" stroke-width="1.9"/>')
    s.append('<path d="M518,178 C564,178 614,190 614,242 L528,242 C534,210 526,190 518,178 Z" fill="url(#eng-hatch-dense)" opacity="0.75"/>')
    # Sight glass with active rising CO2 bubbles
    s.append(f'<rect x="476" y="270" width="11" height="144" rx="4" fill="{PAPER}" stroke="{INK}" stroke-width="1.4"/>')
    s.append(f'<rect x="478" y="306" width="7" height="104" fill="url(#eng-horiz)" stroke="{INK}" stroke-width="0.9"/>')
    for i, by in enumerate((392, 366, 340, 318)):
        s.append(f'<circle class="anim-bubble b{i%3}" cx="481.5" cy="{by}" r="2.1" fill="{PAPER}" stroke="{INK}" stroke-width="1"/>')
    s.append(f'<path d="M518,522 V538 H558" fill="none" stroke="{INK}" stroke-width="2.4"/>')
    s.append(f'<circle cx="456" cy="406" r="15" fill="{PAPER}" stroke="{INK}" stroke-width="1.6"/>')
    s.append(f'<circle cx="456" cy="406" r="5" fill="{INK}"/>')
    s.append("</g>")

    s.append(oak_barrel(656, 500, w=88, h=110, horiz=False))

    # Swaying barley clusters
    s.append(barley_stalk(96, 554, length=245, angle=-26, curve=-26, grains=12, scale=1.08, cls="anim-sway-a"))
    s.append(barley_stalk(118, 556, length=210, angle=-10, curve=-18, grains=10, scale=0.95, cls="anim-sway-b"))
    s.append(barley_stalk(688, 554, length=230, angle=24, curve=24, grains=11, scale=1.02, cls="anim-sway-b"))
    s.append(barley_stalk(708, 550, length=185, angle=36, curve=20, grains=9, scale=0.92, cls="anim-sway-a"))

    # Swaying hop garlands
    s.append('<g class="anim-sway-b" style="transform-origin:175px 92px;">')
    s.append(f'<path d="M38,235 C60,150 115,95 185,88" fill="none" stroke="{INK}" stroke-width="1.7"/>')
    s.append(hop_leaf(74, 180, 1.05, -45) + hop_leaf(134, 118, 0.92, -18))
    s.append(hop_cone(104, 152, 1.05, -14) + hop_cone(166, 112, 0.9, 12) + hop_cone(52, 226, 0.85, -24))
    s.append("</g>")

    s.append('<g class="anim-sway-a" style="transform-origin:595px 92px;">')
    s.append(f'<path d="M732,225 C710,145 655,92 585,88" fill="none" stroke="{INK}" stroke-width="1.7"/>')
    s.append(hop_leaf(692, 174, 1.02, 42) + hop_leaf(632, 114, 0.9, 16))
    s.append(hop_cone(666, 148, 1.05, 16) + hop_cone(600, 114, 0.88, -10) + hop_cone(718, 224, 0.84, 22))
    s.append("</g>")

    s.append('<g class="anim-pendulum" style="transform-origin:388px 180px;">')
    s.append(hop_cone(388, 220, 0.78, 0))
    s.append("</g>")
    s.append("</svg>")
    return "".join(s)


def make_beer_svg(kind: str) -> str:
    W, H = 440, 440
    # Scaled coordinates nicely centered inside 440x440 from 620x620 design space
    s = [f'<svg class="engraving-svg beer-svg beer-svg--{kind}" viewBox="0 0 620 620" width="440" height="440" role="img" aria-hidden="true">']
    s.append(f'<ellipse cx="310" cy="522" rx="165" ry="20" fill="url(#eng-horiz)" stroke="{INK}" stroke-width="1" stroke-opacity="0.45"/>')

    def bubbles(xs_ys):
        out = ['<g class="beer-bubbles">']
        for i, (bx, by, br) in enumerate(xs_ys):
            out.append(f'<circle class="anim-bubble b{i%3}" cx="{bx}" cy="{by}" r="{br}" fill="{PAPER}" stroke="{INK}" stroke-width="1.1"/>')
        out.append("</g>")
        return "".join(out)

    if kind == "ipa":
        s.append('<g class="anim-sway-a" style="transform-origin:200px 480px;">' + hop_leaf(205, 365, 1.35, -35) + hop_cone(195, 452, 1.35, -18) + "</g>")
        s.append('<g class="anim-sway-b" style="transform-origin:420px 465px;">' + hop_cone(428, 435, 1.25, 22) + hop_cone(410, 345, 1.05, 10))
        s.append(f'<path d="M430,485 C468,465 485,432 456,412 C432,398 418,424 442,434 C460,440 460,456 444,468" fill="{PAPER}" stroke="{INK}" stroke-width="2.2" stroke-linecap="round"/></g>')
        s.append(f'<ellipse cx="310" cy="508" rx="68" ry="12" fill="url(#eng-hatch)" stroke="{INK}" stroke-width="2"/>')
        s.append(f'<path d="M294,405 L298,498 Q310,504 322,498 L326,405 Z" fill="{PAPER}" stroke="{INK}" stroke-width="2"/>')
        for ry in (428, 444, 460, 476):
            s.append(f'<ellipse cx="310" cy="{ry}" rx="15" ry="4" fill="url(#eng-cross)" stroke="{INK}" stroke-width="1.2"/>')
        s.append(f'<path d="M242,148 C236,225 224,295 232,350 C242,398 282,412 310,412 C338,412 378,398 388,350 C396,295 384,225 378,148 Z" fill="{PAPER}" stroke="{INK}" stroke-width="2.2"/>')
        s.append('<path d="M241,208 C235,260 227,308 235,350 C244,394 282,406 310,406 C338,406 376,394 385,350 C393,308 385,260 379,208 Z" fill="url(#eng-hatch)" opacity="0.72"/>')
        s.append('<path d="M332,208 C335,280 330,365 310,406 C338,406 376,394 385,350 C393,308 385,260 379,208 Z" fill="url(#eng-cross)" opacity="0.58"/>')
        s.append(bubbles([(292, 340, 2.8), (314, 300, 3.2), (304, 372, 2.2), (326, 336, 2.5), (298, 255, 2.6)]))
        s.append(f'<path d="M241,208 C258,218 282,216 310,214 C342,212 364,218 379,208 C380,178 368,142 345,138 C332,126 294,126 278,138 C252,140 242,175 241,208 Z" fill="{PAPER}" stroke="{INK}" stroke-width="1.8"/>')
        s.append(f'<ellipse cx="310" cy="148" rx="68" ry="11" fill="none" stroke="{INK}" stroke-width="1.6"/>')
        s.append(f'<path d="M258,232 C254,280 250,330 264,376" fill="none" stroke="{PAPER}" stroke-width="6" stroke-linecap="round"/>')

    elif kind == "stout":
        s.append(f'<g class="anim-steam" stroke="{INK}" fill="none" stroke-linecap="round"><path d="M265,165 C255,142 280,122 268,98" stroke-width="1.2" stroke-dasharray="4 3" opacity="0.45"/><path d="M318,162 C328,140 308,120 322,96" stroke-width="1.1" stroke-dasharray="3 4" opacity="0.38"/></g>')
        s.append(f'<path d="M392,250 C425,290 448,370 434,492 L468,484 C478,365 456,282 422,240 Z" fill="url(#eng-vert)" stroke="{INK}" stroke-width="2"/>')
        s.append(f'<ellipse cx="290" cy="508" rx="66" ry="12" fill="url(#eng-hatch)" stroke="{INK}" stroke-width="2"/>')
        s.append(f'<rect x="278" y="425" width="24" height="78" fill="{PAPER}" stroke="{INK}" stroke-width="2"/>')
        s.append(f'<path d="M226,188 C206,245 196,320 218,378 C236,420 266,432 290,432 C314,432 344,420 362,378 C384,320 374,245 354,188 Z" fill="{PAPER}" stroke="{INK}" stroke-width="2.2"/>')
        s.append('<path d="M217,246 C203,294 202,340 220,378 C238,415 266,426 290,426 C314,426 342,415 360,378 C378,340 377,294 363,246 Z" fill="url(#eng-cross-dense)" opacity="0.92"/>')
        s.append(bubbles([(278, 370, 2.2), (305, 335, 2.5), (290, 290, 2.1)]))
        s.append(f'<path d="M217,246 C248,258 332,258 363,246 C362,216 355,196 348,186 C322,194 258,194 232,186 C225,196 218,216 217,246 Z" fill="url(#eng-stipple)" stroke="{INK}" stroke-width="1.8"/>')
        s.append(f'<ellipse cx="290" cy="188" rx="64" ry="11" fill="{PAPER}" stroke="{INK}" stroke-width="1.8"/>')
        s.append(f'<path d="M236,265 C224,308 228,348 248,386" fill="none" stroke="{PAPER}" stroke-width="6.5" stroke-linecap="round"/>')
        s.append(f'<g transform="translate(178,472) rotate(-25)"><path d="M-42,0 C-22,-22 22,-22 44,0 C22,22 -22,22 -42,0 Z" fill="{PAPER}" stroke="{INK}" stroke-width="2"/>')
        for sx in (-16, 0, 16):
            s.append(f'<ellipse cx="{sx}" cy="0" rx="6" ry="4.5" fill="url(#eng-cross)" stroke="{INK}" stroke-width="1.1"/>')
        s.append("</g>")
        for bx, by, rot in [(385, 495, 20), (412, 505, -35), (432, 488, 12)]:
            s.append(f'<g transform="translate({bx},{by}) rotate({rot})"><ellipse rx="11" ry="8" fill="url(#eng-cross-dense)" stroke="{INK}" stroke-width="1.5"/><path d="M-9,0 Q0,3 9,0" stroke="{PAPER}" stroke-width="1.2" fill="none"/></g>')

    elif kind == "pilsner":
        s.append(f'<path d="M118,415 L195,310 L248,365 L335,280 L418,358 L498,395" fill="none" stroke="{INK}" stroke-width="1.5" stroke-opacity="0.72"/>')
        s.append(barley_stalk(175, 515, length=240, angle=-14, curve=-20, grains=11, scale=1.0, cls="anim-sway-a"))
        s.append(barley_stalk(445, 515, length=230, angle=14, curve=18, grains=10, scale=0.96, cls="anim-sway-b"))
        s.append(f'<ellipse cx="310" cy="512" rx="56" ry="10" fill="url(#eng-hatch)" stroke="{INK}" stroke-width="2"/>')
        s.append(f'<path d="M292,475 L298,508 H322 L328,475 Z" fill="{PAPER}" stroke="{INK}" stroke-width="2"/>')
        s.append(f'<path d="M250,122 L286,476 Q310,484 334,476 L370,122 Z" fill="{PAPER}" stroke="{INK}" stroke-width="2.2"/>')
        s.append('<path d="M258,195 L288,472 Q310,479 332,472 L362,195 Z" fill="url(#eng-vert)" opacity="0.58"/>')
        s.append('<path d="M326,195 L312,475 Q324,476 332,472 L362,195 Z" fill="url(#eng-hatch)" opacity="0.55"/>')
        s.append(bubbles([(300, 410, 2.2), (315, 360, 2.6), (306, 310, 2.4), (318, 255, 2.8), (296, 225, 2.0)]))
        s.append(f'<path d="M257,195 Q310,204 363,195 L370,122 Q310,132 250,122 Z" fill="{PAPER}" stroke="{INK}" stroke-width="1.8"/>')
        s.append(f'<path d="M250,122 C265,104 295,100 312,106 C334,98 362,108 370,122" fill="{PAPER}" stroke="{INK}" stroke-width="1.8"/>')
        s.append(f'<line x1="274" y1="210" x2="296" y2="452" stroke="{PAPER}" stroke-width="5.5" stroke-linecap="round"/>')

    elif kind == "amber":
        s.append(barley_stalk(175, 510, length=210, angle=-22, curve=-16, grains=9, scale=0.95, cls="anim-sway-a"))
        s.append('<g class="anim-sway-b" style="transform-origin:440px 480px;">')
        for cx, cy, rot in [(438, 390, 28), (455, 455, 52)]:
            s.append(f'<g transform="translate({cx},{cy}) rotate({rot})"><path d="M0,45 C-20,30 -24,0 -10,-32 C-4,-45 0,-52 0,-52 C0,-52 4,-45 10,-32 C24,0 20,30 0,45 Z" fill="url(#eng-hatch)" stroke="{INK}" stroke-width="1.7"/><path d="M0,45 V-50 M0,15 L-13,2 M0,15 L13,2 M0,-10 L-10,-22 M0,-10 L10,-22" stroke="{INK}" stroke-width="1.2" fill="none"/></g>')
        s.append("</g>")
        s.append(f'<path d="M244,142 L238,205 C234,226 248,242 252,265 L268,498 Q310,510 352,498 L368,265 C372,242 386,226 382,205 L376,142 Z" fill="{PAPER}" stroke="{INK}" stroke-width="2.2"/>')
        s.append('<path d="M241,208 C236,226 248,242 252,265 L268,494 Q310,505 352,494 L368,265 C372,242 384,226 379,208 Z" fill="url(#eng-hatch-dense)" opacity="0.78"/>')
        s.append('<path d="M326,208 L314,499 Q336,499 352,494 L368,265 C372,242 384,226 379,208 Z" fill="url(#eng-cross)" opacity="0.62"/>')
        s.append(bubbles([(296, 420, 2.4), (316, 360, 2.8), (302, 285, 2.3), (324, 240, 2.5)]))
        s.append(f'<path d="M240,208 Q310,218 380,208 L376,142 Q310,152 244,142 Z" fill="{PAPER}" stroke="{INK}" stroke-width="1.8"/>')
        s.append(f'<ellipse cx="310" cy="142" rx="66" ry="10" fill="{PAPER}" stroke="{INK}" stroke-width="1.8"/>')
        s.append(f'<path d="M262,226 L282,474" stroke="{PAPER}" stroke-width="6" stroke-linecap="round"/>')
        for gx, gy, gr in [(198, 502, 20), (218, 510, -15), (236, 504, 35), (212, 492, -40)]:
            s.append(f'<ellipse cx="{gx}" cy="{gy}" rx="10" ry="5.5" transform="rotate({gr} {gx} {gy})" fill="url(#eng-cross)" stroke="{INK}" stroke-width="1.4"/>')

    elif kind == "blonde":
        s.append(barley_stalk(176, 506, length=210, angle=-18, curve=-18, grains=9, scale=0.92, cls="anim-sway-a"))
        for idx, (fx, fy, fr) in enumerate([(208, 456, 26), (434, 358, 22)]):
            s.append(f'<g class="anim-spin-slow" style="transform-origin:{fx}px {fy}px;"><g transform="translate({fx},{fy})">')
            for a in range(0, 360, 30):
                px, py = (fr * 0.72) * math.cos(math.radians(a)), (fr * 0.72) * math.sin(math.radians(a))
                s.append(f'<ellipse cx="{px:.1f}" cy="{py:.1f}" rx="{fr*0.42:.1f}" ry="{fr*0.18:.1f}" transform="rotate({a} {px:.1f} {py:.1f})" fill="{PAPER}" stroke="{INK}" stroke-width="1.3"/>')
            s.append(f'<circle r="{fr*0.32:.1f}" fill="url(#eng-cross)" stroke="{INK}" stroke-width="1.5"/></g></g>')
        s.append(f'<g transform="translate(425,470) rotate(12)"><path d="M-44,-22 L0,-44 L44,-22 L44,22 L0,44 L-44,22 Z" fill="{PAPER}" stroke="{INK}" stroke-width="2"/>')
        for hx, hy in [(-18, -10), (0, -20), (18, -10), (-18, 12), (0, 2), (18, 12), (0, 24)]:
            pts = " ".join(f"{hx + 10*math.cos(math.radians(60*k+30)):.1f},{hy + 10*math.sin(math.radians(60*k+30)):.1f}" for k in range(6))
            s.append(f'<polygon points="{pts}" fill="url(#eng-hatch)" stroke="{INK}" stroke-width="1.3"/>')
        s.append("</g>")
        s.append(f'<ellipse cx="305" cy="508" rx="64" ry="12" fill="url(#eng-hatch)" stroke="{INK}" stroke-width="2"/>')
        s.append(f'<path d="M294,358 C297,418 297,462 290,504 H320 C313,462 313,418 316,358 Z" fill="{PAPER}" stroke="{INK}" stroke-width="2"/>')
        s.append(f'<path d="M222,162 C214,260 226,356 305,362 C384,356 396,260 388,162 Z" fill="{PAPER}" stroke="{INK}" stroke-width="2.2"/>')
        s.append('<path d="M220,214 C222,285 242,350 305,356 C368,350 388,285 390,214 Z" fill="url(#eng-vert)" opacity="0.52"/>')
        s.append('<path d="M335,214 C338,275 330,335 305,356 C368,350 388,285 390,214 Z" fill="url(#eng-hatch)" opacity="0.5"/>')
        s.append(bubbles([(292, 315, 2.4), (314, 280, 2.9), (302, 242, 2.2), (324, 256, 2.6)]))
        s.append(f'<path d="M220,214 Q305,226 390,214 L388,162 Q305,174 222,162 Z" fill="{PAPER}" stroke="{INK}" stroke-width="1.8"/>')
        s.append(f'<ellipse cx="305" cy="162" rx="83" ry="12" fill="none" stroke="{INK}" stroke-width="1.8"/>')
        s.append(f'<path d="M242,235 C242,276 254,316 276,336" fill="none" stroke="{PAPER}" stroke-width="5.5" stroke-linecap="round"/>')

    elif kind == "porter":
        s.append(f'<g class="anim-steam" stroke="{INK}" fill="none" stroke-linecap="round"><path d="M168,425 C154,395 182,370 166,340 M184,412 C172,388 194,365 182,340" stroke-width="1.3" stroke-dasharray="4 3" opacity="0.55"/></g>')
        s.append(f'<g transform="translate(178,488) rotate(-14)"><rect x="-72" y="-20" width="142" height="40" rx="6" fill="url(#eng-vert)" stroke="{INK}" stroke-width="1.9"/><ellipse cx="-69" cy="0" rx="11" ry="20" fill="{PAPER}" stroke="{INK}" stroke-width="1.9"/><ellipse cx="-69" cy="0" rx="6" ry="11" fill="none" stroke="{INK}" stroke-width="1.1"/></g>')
        s.append(f'<g transform="translate(198,452) rotate(8)"><rect x="-56" y="-15" width="110" height="30" rx="5" fill="url(#eng-cross)" stroke="{INK}" stroke-width="1.8"/><ellipse cx="-53" cy="0" rx="9" ry="15" fill="{PAPER}" stroke="{INK}" stroke-width="1.8"/></g>')
        s.append('<g class="anim-sway-b" style="transform-origin:405px 498px;">')
        s.append(f'<path d="M405,498 C440,462 465,412 460,360" fill="none" stroke="{INK}" stroke-width="1.8"/>')
        for jx, jy in [(428, 465), (446, 432), (455, 396)]:
            s.append(f'<circle cx="{jx}" cy="{jy}" r="6.5" fill="url(#eng-cross-dense)" stroke="{INK}" stroke-width="1.4"/><circle cx="{jx+10}" cy="{jy+6}" r="5.5" fill="url(#eng-cross)" stroke="{INK}" stroke-width="1.3"/>')
        s.append("</g>")
        s.append(f'<path d="M368,238 C422,238 424,424 368,424" fill="none" stroke="{INK}" stroke-width="18" stroke-linecap="round"/><path d="M368,238 C422,238 424,424 368,424" fill="none" stroke="{PAPER}" stroke-width="13" stroke-linecap="round"/><path d="M368,238 C422,238 424,424 368,424" fill="none" stroke="{INK}" stroke-width="1.8"/>')
        s.append(f'<path d="M214,174 L222,492 C222,508 358,508 358,492 L366,174 Z" fill="{PAPER}" stroke="{INK}" stroke-width="2.3"/>')
        s.append('<path d="M216,232 L223,490 C223,504 357,504 357,490 L364,232 Z" fill="url(#eng-cross-dense)" opacity="0.9"/>')
        for dy in (272, 336, 400):
            for dx in (244, 290, 336):
                s.append(f'<ellipse cx="{dx}" cy="{dy}" rx="18" ry="24" fill="{PAPER}" fill-opacity="0.16" stroke="{INK}" stroke-width="1.4"/><path d="M{dx-11},{dy-14} A14,18 0 0 0 {dx-11},{dy+14}" fill="none" stroke="{PAPER}" stroke-width="2.2" stroke-opacity="0.72"/>')
        s.append(bubbles([(270, 380, 2.3), (310, 305, 2.5), (290, 250, 2.1)]))
        s.append(f'<path d="M221,458 Q290,468 359,458 L358,492 C358,508 222,508 222,492 Z" fill="url(#eng-vert)" stroke="{INK}" stroke-width="2"/>')
        s.append(f'<path d="M215,232 Q290,242 365,232 L366,174 Q290,184 214,174 Z" fill="{PAPER}" stroke="{INK}" stroke-width="1.9"/>')
        s.append(f'<ellipse cx="290" cy="174" rx="76" ry="10" fill="{PAPER}" stroke="{INK}" stroke-width="1.9"/>')

    s.append("</svg>")
    return "".join(s)


def make_historia_svg() -> str:
    W, H = 760, 566
    s = [f'<svg class="engraving-svg story-svg" viewBox="0 0 {W} {H}" role="img" aria-label="Grabado animado de la cava de Meridiano con barricas de roble, pala de maceración y guirnalda de lúpulo">']
    s.append(f'<path d="M55,495 V215 C55,80 198,35 380,35 C562,35 705,80 705,215 V495" fill="none" stroke="{INK}" stroke-width="2"/>')
    s.append(f'<path d="M82,495 V220 C82,105 212,64 380,64 C548,64 678,105 678,220 V495" fill="url(#eng-horiz)" fill-opacity="0.25" stroke="{INK}" stroke-width="1.3"/>')
    for deg in range(18, 165, 14):
        rad = math.radians(deg)
        s.append(f'<line x1="{380-296*math.cos(rad):.1f}" y1="{215-150*math.sin(rad):.1f}" x2="{380-322*math.cos(rad):.1f}" y2="{215-178*math.sin(rad):.1f}" stroke="{INK}" stroke-width="1.15" stroke-opacity="0.7"/>')
    s.append(f'<path d="M35,495 H725 M68,512 H692" stroke="{INK}" stroke-width="1.2" stroke-opacity="0.65"/>')
    s.append('<rect x="60" y="495" width="640" height="36" fill="url(#eng-stipple)" opacity="0.65"/>')
    s.append(f'<rect x="108" y="442" width="276" height="53" fill="url(#eng-hatch)" stroke="{INK}" stroke-width="1.7"/>')
    s.append(oak_barrel(174, 394, w=150, h=106, horiz=True))
    s.append(oak_barrel(324, 394, w=150, h=106, horiz=True))
    s.append(oak_barrel(250, 298, w=150, h=106, horiz=True))
    s.append(oak_barrel(512, 408, w=118, h=156, horiz=False))
    # Gentle paddle hover / breathing
    s.append('<g transform="translate(442,380) rotate(-14)">')
    s.append(f'<rect x="-5" y="-160" width="10" height="218" rx="3" fill="{PAPER}" stroke="{INK}" stroke-width="1.5"/>')
    s.append(f'<path d="M-16,40 L16,40 L13,120 L-13,120 Z" fill="url(#eng-hatch)" stroke="{INK}" stroke-width="1.6"/>')
    s.append(f'<circle cx="-5" cy="68" r="3.5" fill="{PAPER}" stroke="{INK}" stroke-width="1.1"/><circle cx="5" cy="94" r="3.5" fill="{PAPER}" stroke="{INK}" stroke-width="1.1"/>')
    s.append("</g>")
    s.append(f'<path d="M582,495 C572,450 580,402 598,388 L644,388 C662,402 670,450 660,495 Z" fill="{PAPER}" stroke="{INK}" stroke-width="1.8"/>')
    s.append('<path d="M621,388 L644,388 C662,402 670,450 660,495 L621,495 Z" fill="url(#eng-cross)" opacity="0.68"/>')
    s.append(f'<path d="M591,388 C586,370 604,362 621,368 C638,362 656,370 651,388" fill="{PAPER}" stroke="{INK}" stroke-width="1.5"/>')
    s.append(barley_stalk(626, 374, length=126, angle=14, curve=12, grains=8, scale=0.8, cls="anim-sway-a"))
    s.append(barley_stalk(612, 376, length=112, angle=-8, curve=-10, grains=7, scale=0.74, cls="anim-sway-b"))
    # Gently swaying suspended hop garland
    s.append('<g class="anim-pendulum" style="transform-origin:380px 140px;">')
    s.append(f'<path d="M135,145 Q380,206 625,145" fill="none" stroke="{INK}" stroke-width="1.5"/>')
    for cx, cy, rot in [(195, 166, -18), (285, 184, -8), (380, 192, 0), (475, 184, 8), (565, 166, 18)]:
        s.append(hop_cone(cx, cy, 0.7, rot))
    s.append(hop_leaf(240, 168, 0.7, -30) + hop_leaf(520, 168, 0.7, 30))
    s.append("</g>")
    s.append("</svg>")
    return "".join(s)


def make_footer_scene_svg() -> str:
    """
    Full-width Meridian-inspired engraved arched stone viaduct bridge over rippling water,
    flanked by pine woods & heritage Meridiano brick brewery house with smoking chimney.
    The `#coach` group (2 trotting horses + driver + rotating spoked wagon loaded with oak kegs +
    #dust puffs) is driven cleanly at 60fps in JS across the full viaduct and loops seamlessly.
    """
    W, H = 1600, 560
    s = [f'<svg class="footer__scene" viewBox="0 0 {W} {H}" preserveAspectRatio="xMidYMax slice" aria-hidden="true">']

    # Distant rolling hillside contour lines
    s.append(f'<path d="M0,255 Q180,185 340,235 T700,215 T1080,238 T1420,195 L1600,235 V320 H0 Z" fill="{PAPER}" stroke="{INK}" stroke-width="1.25" stroke-opacity="0.65"/>')
    for y0 in (248, 265, 282):
        s.append(f'<path d="M0,{y0} Q280,{y0-16} 560,{y0+6} T1120,{y0-8} T1600,{y0+8}" fill="none" stroke="{INK}" stroke-width="0.75" stroke-opacity="0.42"/>')

    # Heritage Meridiano Brewery House on far right bank (x=1220..1510, subtle lower scale so full viaduct shines)
    s.append('<g id="ftr-brewery" transform="translate(1205, 12) scale(0.86)">')
    s.append(f'<rect x="305" y="102" width="32" height="145" fill="url(#eng-brick)" stroke="{INK}" stroke-width="1.6"/>')
    s.append(f'<rect x="300" y="96" width="42" height="9" fill="{PAPER}" stroke="{INK}" stroke-width="1.5"/>')
    s.append(f'<g class="anim-steam" stroke="{INK}" fill="none" stroke-linecap="round"><path d="M321,92 C315,72 338,60 328,42 C320,25 344,12 336,-4" stroke-width="1.3" stroke-dasharray="5 3" opacity="0.58"/><path d="M331,90 C342,74 348,58 342,38" stroke-width="1.05" stroke-opacity="0.42"/></g>')
    s.append(f'<rect x="30" y="218" width="290" height="122" fill="url(#eng-brick)" stroke="{INK}" stroke-width="1.8"/>')
    s.append('<rect x="235" y="218" width="85" height="122" fill="url(#eng-cross)" opacity="0.45"/>')
    s.append(f'<polygon points="10,218 175,148 340,218" fill="url(#eng-hatch-dense)" stroke="{INK}" stroke-width="1.9"/>')
    s.append(f'<polygon points="82,218 150,162 218,218" fill="{PAPER}" stroke="{INK}" stroke-width="1.7"/>')
    s.append(f'<rect x="82" y="218" width="136" height="122" fill="{PAPER}" stroke="{INK}" stroke-width="1.7"/>')
    s.append(f'<path d="M122,340 V284 C122,262 178,262 178,284 V340 Z" fill="url(#eng-vert)" stroke="{INK}" stroke-width="1.7"/>')
    s.append(f'<circle cx="150" cy="196" r="12" fill="url(#eng-cross)" stroke="{INK}" stroke-width="1.4"/>')
    for wx in (46, 240, 282):
        s.append(f'<path d="M{wx},288 V248 C{wx},238 {wx+22},238 {wx+22},248 V288 Z" fill="url(#eng-cross)" stroke="{INK}" stroke-width="1.4"/>')
    s.append(oak_barrel(12, 316, w=34, h=42, horiz=False))
    s.append("</g>")

    # Swaying pines along both valley flanks
    def pine(cx, by, h, cls):
        parts = [f'<g transform="translate({cx},{by})"><g class="{cls}" style="transform-origin:0 0;">']
        parts.append(f'<line x1="0" y1="0" x2="0" y2="{-h}" stroke="{INK}" stroke-width="1.8"/>')
        for step in range(5):
            y, w = -h * (0.2 + step * 0.16), (5 - step) * (h * 0.085)
            parts.append(f'<path d="M0,{y-16:.1f} L{-w:.1f},{y:.1f} L{w:.1f},{y:.1f} Z" fill="url(#eng-cross-dense)" stroke="{INK}" stroke-width="1.15"/>')
        parts.append("</g></g>")
        return "".join(parts)

    for i, (tx, ty, th) in enumerate([(42, 312, 108), (88, 308, 92), (132, 315, 118), (1185, 312, 95), (1535, 316, 114), (1575, 318, 96)]):
        s.append(pine(tx, ty, th, "anim-sway-a" if i % 2 == 0 else "anim-sway-b"))

    # Full-width Calm River Basin
    s.append(f'<rect x="0" y="340" width="{W}" height="220" fill="{PAPER}"/>')

    # Moving Horse-Drawn Brewer's Delivery Stagecoach (rides cleanly along bridge road deck at y=300)
    # Placed in DOM BEFORE the stone bridge parapet foreground rail so wheels & hooves ride neatly behind parapet coping!
    s.append('<g id="meridianCoach" transform="translate(-240, 300)">')
    # Dust puffs container (animated in JS behind wagon)
    s.append('<g id="coachDust" fill="none" stroke="' + INK + '"></g>')
    # Barrel delivery carriage (x = -125 .. -35 relative to origin at lead horse chest)
    s.append(f'<rect x="-152" y="-26" width="92" height="15" fill="url(#eng-hatch)" stroke="{INK}" stroke-width="1.6"/>')
    s.append(f'<path d="M-156,-26 L-156,-34 H-60 V-26" fill="{PAPER}" stroke="{INK}" stroke-width="1.4"/>')
    # Oak barrels stacked on dray bed
    s.append(f'<circle cx="-132" cy="-38" r="12" fill="url(#eng-cross)" stroke="{INK}" stroke-width="1.5"/>')
    s.append(f'<circle cx="-106" cy="-38" r="12" fill="url(#eng-cross)" stroke="{INK}" stroke-width="1.5"/>')
    s.append(f'<circle cx="-80" cy="-37" r="11" fill="url(#eng-cross)" stroke="{INK}" stroke-width="1.5"/>')
    s.append(f'<circle cx="-119" cy="-55" r="11" fill="url(#eng-hatch)" stroke="{INK}" stroke-width="1.4"/>')
    s.append(f'<circle cx="-93" cy="-54" r="10.5" fill="url(#eng-hatch)" stroke="{INK}" stroke-width="1.4"/>')
    # Driver with brimmed hat & reins
    s.append(f'<path d="M-68,-26 L-70,-46 L-56,-44 L-54,-26 Z" fill="{INK}"/>')
    s.append(f'<circle cx="-63" cy="-52" r="5" fill="{INK}"/>')
    s.append(f'<path d="M-72,-54 H-52 L-58,-59 H-68 Z" fill="{INK}"/>')
    s.append(f'<line x1="-56" y1="-39" x2="10" y2="-33" stroke="{INK}" stroke-width="1.1"/>')
    s.append(f'<line x1="-56" y1="-36" x2="48" y2="-32" stroke="{INK}" stroke-width="1.1"/>')

    # Two Rotating Spoked Wagon Wheels
    for w_id, wx, wr in [("wheelRear", -136, 17), ("wheelFront", -78, 15)]:
        s.append(f'<g id="{w_id}" transform="translate({wx},{-wr})"><g class="wheel-spin">')
        s.append(f'<circle r="{wr}" fill="{PAPER}" stroke="{INK}" stroke-width="2.2"/>')
        s.append(f'<circle r="{wr*0.82:.1f}" fill="none" stroke="{INK}" stroke-width="0.9"/>')
        s.append(f'<circle r="3" fill="{INK}"/>')
        for deg in range(0, 180, 30):
            dx, dy = wr * math.cos(math.radians(deg)), wr * math.sin(math.radians(deg))
            s.append(f'<line x1="{-dx:.1f}" y1="{-dy:.1f}" x2="{dx:.1f}" y2="{dy:.1f}" stroke="{INK}" stroke-width="1.1"/>')
        s.append("</g></g>")

    # Two Trotting Draft Horses in tandem facing RIGHT (+x)
    def trotting_horse(hx, hy, sc, tag, fill_op=1.0):
        return (
            f'<g id="{tag}" transform="translate({hx},{hy}) scale({sc})">'
            f'<g id="{tag}Body" opacity="{fill_op}">'
            # Flowing tail
            f'<path d="M-24,-29 C-35,-28 -41,-20 -42,-10 C-36,-14 -31,-21 -24,-23 Z" fill="{INK}"/>'
            # Muscular draft-horse barrel, broad arched chest, curved neck, muzzle facing right
            f'<path d="M-25,-28 C-14,-31 6,-31 19,-29 C24,-36 28,-46 33,-50 C36,-52 39,-49 41,-45 L49,-37 L45,-31 L36,-33 C34,-26 32,-19 23,-17 C9,-15 -12,-16 -24,-18 Z" fill="{INK}"/>'
            # Harness collar highlight in paper tone
            f'<path d="M21,-29 C23,-23 23,-19 20,-16" fill="none" stroke="{PAPER}" stroke-width="2.1"/>'
            # Articulated front & hind legs
            f'<g id="{tag}FL" style="transform-origin:17px -18px;"><path d="M15,-19 L19,-9 L22,0 H17 L14,-9 L12,-18 Z" fill="{INK}"/></g>'
            f'<g id="{tag}FR" style="transform-origin:13px -18px;"><path d="M12,-19 L15,-9 L17,0 H13 L10,-9 L9,-18 Z" fill="{INK}"/></g>'
            f'<g id="{tag}HL" style="transform-origin:-19px -18px;"><path d="M-22,-19 L-19,-9 L-17,0 H-21 L-23,-9 L-24,-18 Z" fill="{INK}"/></g>'
            f'<g id="{tag}HR" style="transform-origin:-15px -18px;"><path d="M-17,-19 L-14,-9 L-12,0 H-16 L-18,-9 L-19,-18 Z" fill="{INK}"/></g>'
            f'<path d="M31,-49 L35,-54 L36,-48 Z" fill="{INK}"/>'
            f"</g></g>"
        )

    s.append(trotting_horse(-16, 0, 0.92, "horseB", 0.88))
    s.append(trotting_horse(24, 1, 1.0, "horseA", 1.0))
    # Harness drawbar
    s.append(f'<line x1="-58" y1="-18" x2="26" y2="-21" stroke="{INK}" stroke-width="1.35"/>')
    s.append("</g>")

    # Long Stone Arched Viaduct Bridge spanning ENTIRE 1600px width across calm river!
    s.append('<g id="viaduct-bridge">')
    # Deck & parapet coping rail (drawn cleanly at y=288..304)
    s.append(f'<rect x="-10" y="300" width="1620" height="92" fill="{PAPER}" stroke="{INK}" stroke-width="1.8"/>')
    s.append('<rect x="-10" y="300" width="1620" height="92" fill="url(#eng-horiz)" opacity="0.45"/>')
    # Arches carved out smoothly along y=392
    arch_centers = [130, 340, 550, 760, 970, 1180, 1390]
    for cx_a in arch_centers:
        # Cut open sky/river inside arch
        s.append(f'<path d="M{cx_a-74},394 A74,66 0 0 1 {cx_a+74},394 Z" fill="{PAPER}" stroke="{INK}" stroke-width="1.8"/>')
        # Deep interior vault shadow crescent
        s.append(f'<path d="M{cx_a-74},394 A74,66 0 0 1 {cx_a+74},394 A74,50 0 0 0 {cx_a-74},394 Z" fill="url(#eng-cross-dense)" stroke="{INK}" stroke-width="1.3"/>')
        # Masonry pier pilasters
        s.append(f'<line x1="{cx_a+105}" y1="306" x2="{cx_a+105}" y2="394" stroke="{INK}" stroke-width="1.15" stroke-opacity="0.5"/>')
    # Bridge low stone parapet coping (horses & wagon upper bodies stay clearly visible above coping!)
    s.append(f'<rect x="-10" y="294" width="1620" height="7" fill="{PAPER}" stroke="{INK}" stroke-width="1.5"/>')
    for bx in range(30, 1590, 54):
        s.append(f'<line x1="{bx}" y1="294" x2="{bx}" y2="301" stroke="{INK}" stroke-width="1.1"/>')
    s.append("</g>")

    # Left & Right Foreground Riverbank Foliage / Grassy Promontories
    s.append(f'<path d="M0,310 Q95,326 175,388 L0,432 Z" fill="url(#eng-cross)" stroke="{INK}" stroke-width="1.4"/>')
    s.append(f'<path d="M1600,322 Q1465,336 1350,392 L1600,445 Z" fill="url(#eng-cross)" stroke="{INK}" stroke-width="1.4"/>')

    # Gently Shimmering River Water Ripples (3 alternating staggered ripple bands)
    for group_idx in range(3):
        s.append(f'<g class="anim-ripple r{group_idx}">')
        for row in range(group_idx, 24, 3):
            ry = 402 + row * 6.2
            rx = (row * 137) % 1320
            rw = 75 + (row * 43) % 155
            s.append(f'<line x1="{rx}" y1="{ry:.1f}" x2="{min(1590, rx+rw)}" y2="{ry:.1f}" stroke="{INK}" stroke-width="{0.75 + (row%2)*0.45:.2f}" stroke-opacity="{0.26 + (row%4)*0.12:.2f}"/>')
        s.append("</g>")

    # River reeds foreground
    for rcx in (110, 126, 145, 1410, 1430, 1455):
        s.append(f'<path d="M{rcx},472 Q{rcx-8},432 {rcx-4},404 M{rcx+4},472 Q{rcx+10},436 {rcx+14},410" fill="none" stroke="{INK}" stroke-width="1.25"/>')
        s.append(f'<ellipse cx="{rcx-4}" cy="410" rx="2.2" ry="7" fill="{INK}"/>')

    s.append("</svg>")
    return "".join(s)


if __name__ == "__main__":
    os.makedirs(RAW_DIR, exist_ok=True)
    out = {
        "defs": shared_svg_defs(),
        "hero": make_hero_svg(),
        "historia": make_historia_svg(),
        "footer": make_footer_scene_svg(),
        "beers": {k: make_beer_svg(k) for k in ("ipa", "stout", "pilsner", "amber", "blonde", "porter")},
    }
    p = os.path.join(RAW_DIR, "animated_svgs.json")
    with open(p, "w", encoding="utf-8") as f:
        json.dump(out, f, ensure_ascii=False)
    print("Wrote", p, os.path.getsize(p), "bytes")
