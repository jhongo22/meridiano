"""Generate carta-meridiano.pdf (2-page editorial print menu) and assets/og-image.jpg."""
import os
import subprocess
import time
from PIL import Image

BASE_DIR = r"D:\Jhongo\COSAS DE GCRISK\demos-autonomek\meridiano"
TOOLS_DIR = os.path.join(BASE_DIR, "_tools")
ASSETS_DIR = os.path.join(BASE_DIR, "assets")
CHROME = r"C:\Program Files\Google\Chrome\Application\chrome.exe"

CARTA_HTML = r"""<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="utf-8">
<title>Carta — Cervecería Artesanal Meridiano</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,400;9..144,600&family=Inter:wght@400;500;600&display=swap" rel="stylesheet">
<style>
  @page { size: A4; margin: 0; }
  * { box-sizing: border-box; }
  body {
    margin: 0;
    font-family: "Inter", system-ui, sans-serif;
    color: #2b3a30;
    background: #ebeee7;
    -webkit-print-color-adjust: exact;
    print-color-adjust: exact;
  }
  .page {
    width: 210mm;
    min-height: 297mm;
    padding: 15mm 16mm 14mm;
    background: #ebeee7;
    position: relative;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    page-break-after: always;
  }
  .page:last-child { page-break-after: auto; }
  .frame {
    border: 1px solid rgba(43,58,48,0.28);
    padding: 10mm 11mm;
    flex: 1;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
  }
  .hdr {
    display: flex;
    justify-content: space-between;
    align-items: center;
    border-bottom: 1.5px solid #2b3a30;
    padding-bottom: 6mm;
    margin-bottom: 6mm;
  }
  .brand-row { display: flex; align-items: center; gap: 10px; }
  .brand { font-family: "Fraunces", serif; font-weight: 600; font-size: 28px; letter-spacing: -0.02em; }
  .sub { font-size: 10px; letter-spacing: 0.14em; text-transform: uppercase; color: #525d55; }
  h2 {
    margin: 5mm 0 3mm;
    font-family: "Fraunces", serif;
    font-weight: 600;
    font-size: 16px;
    border-bottom: 1px solid rgba(43,58,48,0.2);
    padding-bottom: 2mm;
    display: flex;
    justify-content: space-between;
    align-items: baseline;
  }
  h2 span { font-family: "Inter", sans-serif; font-size: 10px; font-weight: 500; letter-spacing: 0.12em; text-transform: uppercase; color: #525d55; }
  .beer-row {
    display: grid;
    grid-template-columns: 46px 1fr auto;
    gap: 10px;
    align-items: center;
    padding: 2.6mm 0;
    border-bottom: 1px dashed rgba(43,58,48,0.16);
  }
  .beer-row img { width: 42px; height: 42px; object-fit: contain; mix-blend-mode: multiply; }
  .b-title { font-family: "Fraunces", serif; font-size: 14px; font-weight: 600; }
  .b-meta { font-size: 10px; color: #525d55; text-transform: uppercase; letter-spacing: 0.08em; margin-left: 6px; }
  .b-desc { font-size: 11px; color: #3d4a41; line-height: 1.4; margin-top: 2px; }
  .b-price { font-size: 12.5px; font-weight: 600; text-align: right; white-space: nowrap; }
  .b-price small { display: block; font-size: 9.5px; font-weight: 400; color: #525d55; }
  .grid-2 { display: grid; grid-template-columns: 1fr 1fr; gap: 8mm; margin-top: 2mm; }
  .item {
    display: flex;
    justify-content: space-between;
    gap: 12px;
    padding: 2.4mm 0;
    border-bottom: 1px dashed rgba(43,58,48,0.16);
    font-size: 11.5px;
  }
  .item strong { display: block; font-family: "Fraunces", serif; font-size: 13px; font-weight: 600; }
  .item span { display: block; font-size: 10.5px; color: #3d4a41; }
  .price { font-weight: 600; white-space: nowrap; }
  .box {
    background: #e2e6dd;
    border: 1px solid rgba(43,58,48,0.2);
    padding: 4.5mm 5mm;
    margin-top: 4mm;
  }
  .ftr {
    margin-top: 6mm;
    padding-top: 3mm;
    border-top: 1px solid rgba(43,58,48,0.25);
    display: flex;
    justify-content: space-between;
    gap: 14px;
    font-size: 9.5px;
    color: #525d55;
  }
  .ftr span:last-child { white-space: nowrap; }
  .hero-mini { width: 88px; height: 74px; object-fit: contain; mix-blend-mode: multiply; }
</style>
</head>
<body>
  <section class="page">
    <div class="frame">
      <div>
        <header class="hdr">
          <div>
            <div class="brand-row">
              <img src="../assets/favicon.svg" width="32" height="32" alt="">
              <span class="brand">meridiano</span>
            </div>
            <div class="sub">Cervecería Artesanal · Lote Pequeño · Bogotá</div>
          </div>
          <img src="../assets/hero-cerveceria.webp" class="hero-mini" alt="">
        </header>

        <h2>Cervezas de Barril — Nuestra Casa <span>Vaso 330 ml / Pinta 473 ml</span></h2>

        <div class="beer-row">
          <img src="../assets/beer-ipa.webp" alt="">
          <div>
            <div><span class="b-title">IPA del Valle</span><span class="b-meta">West Coast IPA · 6.4% ABV · 58 IBU</span></div>
            <div class="b-desc">Pomelo rosado, resina de pino andino y amargor limpio en final seco. Dry-hop en frío.</div>
          </div>
          <div class="b-price">$16.000 / $21.000<small>Growler 1 L: $38.000</small></div>
        </div>

        <div class="beer-row">
          <img src="../assets/beer-stout.webp" alt="">
          <div>
            <div><span class="b-title">Stout de Roble</span><span class="b-meta">Oatmeal Oak Stout · 6.8% ABV · 36 IBU</span></div>
            <div class="b-desc">Aterciopelada en roble colombiano tostado; cacao amargo del Huila y espresso recién molido.</div>
          </div>
          <div class="b-price">$17.000 / $22.000<small>Growler 1 L: $40.000</small></div>
        </div>

        <div class="beer-row">
          <img src="../assets/beer-pilsner.webp" alt="">
          <div>
            <div><span class="b-title">Pilsner de Montaña</span><span class="b-meta">Bohemian Pilsner · 4.9% ABV · 30 IBU</span></div>
            <div class="b-desc">Guarda fría de cinco semanas. Miga de pan fresco, flores herbales y final cristalino.</div>
          </div>
          <div class="b-price">$14.000 / $18.000<small>Growler 1 L: $33.000</small></div>
        </div>

        <div class="beer-row">
          <img src="../assets/beer-amber.webp" alt="">
          <div>
            <div><span class="b-title">Amber Ale Tostada</span><span class="b-meta">Malt Amber Ale · 5.4% ABV · 26 IBU</span></div>
            <div class="b-desc">Maltas caramelo y biscuit con notas de panela tostada, nuez y balance malta-lúpulo.</div>
          </div>
          <div class="b-price">$15.000 / $19.000<small>Growler 1 L: $35.000</small></div>
        </div>

        <div class="beer-row">
          <img src="../assets/beer-blonde.webp" alt="">
          <div>
            <div><span class="b-title">Blonde de Miel</span><span class="b-meta">Honey Blonde Ale · 4.6% ABV · 18 IBU</span></div>
            <div class="b-desc">Elaborada con miel multifloral de Boyacá e infusión sutil de manzanilla silvestre.</div>
          </div>
          <div class="b-price">$14.500 / $18.500<small>Growler 1 L: $34.000</small></div>
        </div>

        <div class="beer-row">
          <img src="../assets/beer-porter.webp" alt="">
          <div>
            <div><span class="b-title">Porter Ahumada</span><span class="b-meta">Smoked Robust Porter · 5.9% ABV · 32 IBU</span></div>
            <div class="b-desc">Malta cebada ahumada sobre roble y aliso, notas de chocolate oscuro, leña seca y caramelo.</div>
          </div>
          <div class="b-price">$16.000 / $20.500<small>Growler 1 L: $37.000</small></div>
        </div>

        <div class="box">
          <div class="item" style="border:0; padding:0;">
            <div>
              <strong>Tabla de Degustación Meridiano (Flight de 4 vasos × 150 ml)</strong>
              <span>Elige cuatro estilos de barril servidos en tabla de roble con notas impresas y pan de masa madre.</span>
            </div>
            <div class="price">$34.000</div>
          </div>
        </div>
      </div>

      <footer class="ftr">
        <span>Carrera 11 # 70A-24, Quinta Camacho, Bogotá · Carta vigente Taproom</span>
        <span>Página 1 / 2 · Consumo responsable (+18)</span>
      </footer>
    </div>
  </section>

  <section class="page">
    <div class="frame">
      <div>
        <header class="hdr">
          <div>
            <span class="brand" style="font-size:22px;">meridiano</span>
            <div class="sub">Cocina de Taproom, Botellas para Llevar y Barriles</div>
          </div>
          <div class="sub">hola@cerveceriameridiano.com</div>
        </header>

        <h2>Cocina de Taproom &amp; Maridajes <span>Para compartir en barra</span></h2>
        <div class="grid-2">
          <div>
            <div class="item">
              <div><strong>Tabla de Quesos Madurados</strong><span>Paipa curado 90 días, queso azul, jalea de cerveza Amber y pan campesino.</span></div>
              <div class="price">$38.000</div>
            </div>
            <div class="item">
              <div><strong>Pretzel de Masa Madre &amp; Mostaza Porter</strong><span>Horneado al momento con sal marina gruesa y dip tibio de queso cheddar.</span></div>
              <div class="price">$22.000</div>
            </div>
            <div class="item">
              <div><strong>Empanadas de Cordero Braseado (4 uds)</strong><span>Cocidas a fuego lento en Stout de Roble con ají de cilantro y limón.</span></div>
              <div class="price">$26.000</div>
            </div>
          </div>
          <div>
            <div class="item">
              <div><strong>Chorizo Artesanal a la Brasa</strong><span>Ahumado en casa con leña de roble, papas sabaneras al romero y chimichurri.</span></div>
              <div class="price">$29.000</div>
            </div>
            <div class="item">
              <div><strong>Hamburguesa Meridiano</strong><span>Res madurada 160 g, cebolla caramelizada en Amber Ale, queso Paipa y brioche.</span></div>
              <div class="price">$36.000</div>
            </div>
            <div class="item">
              <div><strong>Torta Tibia de Cacao &amp; Stout</strong><span>Cacao al 70%, crema montada ligera y nibs tostados.</span></div>
              <div class="price">$19.000</div>
            </div>
          </div>
        </div>

        <h2>Botellas, Cajas y Barriles para Eventos <span>Lleva Meridiano a casa</span></h2>
        <div class="grid-2">
          <div>
            <div class="item">
              <div><strong>Six-Pack Surtido (6 × 330 ml)</strong><span>Selección personalizable entre los 6 estilos de la casa en caja de cartón kraft.</span></div>
              <div class="price">$68.000</div>
            </div>
            <div class="item">
              <div><strong>Caja de 12 Botellas (12 × 330 ml)</strong><span>Ideal para reuniones. Incluye guía de cata y temperatura de servicio.</span></div>
              <div class="price">$128.000</div>
            </div>
          </div>
          <div>
            <div class="item">
              <div><strong>Barril 20 Litros (Evento Privado)</strong><span>Aprox. 60 vasos. Incluye dispensador portátil y enfriador bajo reserva previa.</span></div>
              <div class="price">$420.000</div>
            </div>
            <div class="item">
              <div><strong>Kombucha Lupulada / Ginger Beer (0.0% ABV)</strong><span>Bebida artesanal fermentada sin alcohol, fresca y especiada (330 ml).</span></div>
              <div class="price">$13.000</div>
            </div>
          </div>
        </div>

        <div class="box" style="margin-top:8mm; text-align:center;">
          <p style="margin:0 0 6px; font-family:'Fraunces',serif; font-size:15px;">Catas Guiadas y Recorrido por la Planta</p>
          <p style="margin:0; font-size:11px; color:#3d4a41;">Jueves y sábados 4:00 p. m. — Recorrido por tanques de cobre, cata de 4 estilos y maridaje de quesos ($65.000 por persona). Reserva previa por WhatsApp.</p>
        </div>
      </div>

      <footer class="ftr">
        <span>Prohíbese el expendio de bebidas embriagantes a menores de edad. El exceso de alcohol es perjudicial para la salud. (+18)</span>
        <span>Página 2 / 2</span>
      </footer>
    </div>
  </section>
</body>
</html>"""

OG_HTML = r"""<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="utf-8">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,400;9..144,600&family=Inter:wght@400;500&display=swap" rel="stylesheet">
<style>
  * { box-sizing: border-box; }
  body {
    margin: 0;
    width: 1200px;
    height: 630px;
    background: #ebeee7;
    color: #2b3a30;
    font-family: "Inter", sans-serif;
    display: grid;
    grid-template-columns: 1.04fr 0.96fr;
    gap: 32px;
    align-items: center;
    padding: 56px 64px;
    border: 14px solid #e2e6dd;
    overflow: hidden;
  }
  .brand { display: flex; align-items: center; gap: 12px; margin-bottom: 24px; }
  .brand span { font-family: "Fraunces", serif; font-weight: 600; font-size: 32px; letter-spacing: -0.02em; }
  h1 {
    margin: 0 0 18px;
    font-family: "Fraunces", serif;
    font-weight: 400;
    font-size: 48px;
    line-height: 1.08;
    letter-spacing: -0.025em;
  }
  p { margin: 0; font-size: 21px; color: #3d4a41; line-height: 1.45; max-width: 34ch; }
  img.hero { width: 100%; height: 480px; object-fit: contain; mix-blend-mode: multiply; }
</style>
</head>
<body>
  <div>
    <div class="brand">
      <img src="../assets/favicon.svg" width="38" height="38" alt="">
      <span>meridiano</span>
    </div>
    <h1>Cerveza artesanal de lote pequeño, elaborada sin prisa.</h1>
    <p>Seis estilos en barril, guarda fría prolongada y cocina de taproom en Bogotá.</p>
  </div>
  <img class="hero" src="../assets/hero-cerveceria.webp" alt="">
</body>
</html>"""

carta_html_path = os.path.join(TOOLS_DIR, "carta-print.html")
og_html_path = os.path.join(TOOLS_DIR, "og-render.html")
pdf_out = os.path.join(BASE_DIR, "carta-meridiano.pdf")
og_png_tmp = os.path.join(BASE_DIR, "_raw", "og-tmp.png")
og_jpg_out = os.path.join(ASSETS_DIR, "og-image.jpg")

with open(carta_html_path, "w", encoding="utf-8") as f:
    f.write(CARTA_HTML)
with open(og_html_path, "w", encoding="utf-8") as f:
    f.write(OG_HTML)

if os.path.exists(pdf_out):
    os.remove(pdf_out)

subprocess.run([
    CHROME, "--headless=new", "--disable-gpu",
    "--no-pdf-header-footer",
    "--virtual-time-budget=4000",
    f"--print-to-pdf={pdf_out}",
    f"file:///{carta_html_path.replace(os.sep, '/')}"
], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

if os.path.exists(og_png_tmp):
    os.remove(og_png_tmp)

subprocess.run([
    CHROME, "--headless=new", "--disable-gpu",
    "--window-size=1200,630", "--hide-scrollbars",
    "--virtual-time-budget=4000",
    f"--screenshot={og_png_tmp}",
    f"file:///{og_html_path.replace(os.sep, '/')}"
], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

for _ in range(30):
    if os.path.exists(og_png_tmp) and os.path.getsize(og_png_tmp) > 5000:
        break
    time.sleep(0.1)

with Image.open(og_png_tmp) as im:
    im.convert("RGB").save(og_jpg_out, format="JPEG", quality=88, optimize=True)

print("PDF:", pdf_out, os.path.getsize(pdf_out), "bytes")
print("OG :", og_jpg_out, os.path.getsize(og_jpg_out), "bytes")
