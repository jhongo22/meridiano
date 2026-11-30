import json
from PIL import Image

for label, p in [
    ("DESKTOP", r"D:\Jhongo\COSAS DE GCRISK\demos-autonomek\meridiano\_raw\lh-desktop.json"),
    ("MOBILE", r"D:\Jhongo\COSAS DE GCRISK\demos-autonomek\meridiano\_raw\lh-mobile.json"),
]:
    with open(p, encoding="utf-8") as f:
        d = json.load(f)
    print(f"=== {label} ===")
    for k, v in d["categories"].items():
        print(f"  {k}: {round((v['score'] or 0) * 100)}")
    for k, v in d["audits"].items():
        s = v.get("score")
        if s is not None and s < 0.95:
            print(f"  AUDIT [{k}] score={s} title={v['title']} disp={v.get('displayValue', '')}")

im = Image.open(r"D:\Jhongo\COSAS DE GCRISK\demos-autonomek\meridiano\_raw\shot-footer.png")
print("shot-footer pixel y=120:", im.getpixel((100, 120)), "y=340:", im.getpixel((100, 340)))
imh = Image.open(r"D:\Jhongo\COSAS DE GCRISK\demos-autonomek\meridiano\_raw\shot-hero.png")
print("shot-hero pixel left y=300:", imh.getpixel((50, 300)), "right y=300:", imh.getpixel((1100, 300)))
