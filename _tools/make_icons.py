import os
from PIL import Image, ImageDraw

OUT_DIR = r"D:\Jhongo\COSAS DE GCRISK\demos-autonomek\meridiano\assets"

def draw_compass(size: int) -> Image.Image:
    # Draw high-res supersampled compass mark matching favicon.svg
    scale = 4
    S = size * scale
    img = Image.new("RGBA", (S, S), (235, 238, 231, 255))
    d = ImageDraw.Draw(img)
    ink = (43, 58, 48, 255)
    paper = (235, 238, 231, 255)
    ink_soft = (43, 58, 48, 85)

    def p(v):
        return v * S / 64.0

    # Rings
    w = max(2, int(p(1.5)))
    d.ellipse([p(8), p(8), p(56), p(56)], outline=ink_soft, width=max(1, w // 2))
    d.ellipse([p(13), p(13), p(51), p(51)], outline=ink, width=w)

    # Diagonal needles
    for x1, y1, x2, y2 in [(17, 17, 27, 27), (47, 17, 37, 27), (17, 47, 27, 37), (47, 47, 37, 37)]:
        d.line([p(x1), p(y1), p(x2), p(y2)], fill=ink, width=w)

    # Alternating compass points
    polys = [
        ([(32, 7), (36, 28), (32, 32)], ink),
        ([(32, 7), (28, 28), (32, 32)], paper),
        ([(57, 32), (36, 36), (32, 32)], ink),
        ([(57, 32), (36, 28), (32, 32)], paper),
        ([(32, 57), (28, 36), (32, 32)], ink),
        ([(32, 57), (36, 36), (32, 32)], paper),
        ([(7, 32), (28, 28), (32, 32)], ink),
        ([(7, 32), (28, 36), (32, 32)], paper),
    ]
    for pts, fill in polys:
        spts = [(p(x), p(y)) for x, y in pts]
        d.polygon(spts, fill=fill, outline=ink)

    d.ellipse([p(29), p(29), p(35), p(35)], fill=paper, outline=ink, width=w)
    return img.resize((size, size), Image.Resampling.LANCZOS)

if __name__ == "__main__":
    os.makedirs(OUT_DIR, exist_ok=True)
    draw_compass(192).save(os.path.join(OUT_DIR, "icon-192.png"), optimize=True)
    draw_compass(512).save(os.path.join(OUT_DIR, "icon-512.png"), optimize=True)
    draw_compass(180).save(os.path.join(OUT_DIR, "apple-touch-icon.png"), optimize=True)
    i32 = draw_compass(32)
    i16 = draw_compass(16)
    i32.save(os.path.join(OUT_DIR, "favicon.ico"), format="ICO", sizes=[(16, 16), (32, 32)], append_images=[i16])
    print("Icons built.")
