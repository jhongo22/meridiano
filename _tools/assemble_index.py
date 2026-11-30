"""Assemble index.html cleanly with animated pen-and-ink SVGs and Meridian compass emblem."""
import json
import os

BASE_DIR = r"D:\Jhongo\COSAS DE GCRISK\demos-autonomek\meridiano"
with open(os.path.join(BASE_DIR, "_raw", "animated_svgs.json"), encoding="utf-8") as f:
    SVGS = json.load(f)

COMPASS_SVG = """<svg class="footer__mark" viewBox="0 0 64 64" role="img" aria-label="Brújula de Meridiano">
  <circle cx="32" cy="32" r="30" fill="none" stroke="currentColor" stroke-width="2.2" />
  <circle cx="32" cy="32" r="25.5" fill="none" stroke="currentColor" stroke-width=".8" opacity=".5" />
  <g fill="currentColor" opacity=".85">
    <path d="M32 32 L46 18 L35.2 34.4 Z" />
    <path d="M32 32 L46 46 L29.6 35.2 Z" />
    <path d="M32 32 L18 46 L28.8 29.6 Z" />
    <path d="M32 32 L18 18 L34.4 28.8 Z" />
  </g>
  <g stroke="currentColor" stroke-width="1" stroke-linejoin="round">
    <path d="M32 8 L35.5 28.5 L32 32 Z" fill="currentColor" />
    <path d="M32 8 L28.5 28.5 L32 32 Z" fill="none" />
    <path d="M56 32 L35.5 35.5 L32 32 Z" fill="currentColor" />
    <path d="M56 32 L35.5 28.5 L32 32 Z" fill="none" />
    <path d="M32 56 L28.5 35.5 L32 32 Z" fill="currentColor" />
    <path d="M32 56 L35.5 35.5 L32 32 Z" fill="none" />
    <path d="M8 32 L28.5 28.5 L32 32 Z" fill="currentColor" />
    <path d="M8 32 L28.5 35.5 L32 32 Z" fill="none" />
  </g>
  <circle cx="32" cy="32" r="1.8" fill="var(--paper)" stroke="currentColor" stroke-width="1" />
</svg>"""

HEADER_COMPASS = COMPASS_SVG.replace('class="footer__mark"', 'class="brand-link__mark"').replace('role="img" aria-label="Brújula de Meridiano"', 'aria-hidden="true"')

HTML = f"""<!DOCTYPE html>
<html lang="es">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
  <title>meridiano — Cervecería Artesanal de Lote Pequeño en Bogotá</title>
  <meta name="description" content="Cervecería Artesanal Meridiano en Quinta Camacho, Bogotá. Seis estilos en barril fermentados sin prisa, guarda fría prolongada, carta en PDF y taproom.">
  <link rel="canonical" href="https://meridiano.autonomek.com/">
  <meta name="robots" content="index, follow">
  <meta name="theme-color" content="#ebeee7">

  <!-- Open Graph & Twitter -->
  <meta property="og:type" content="website">
  <meta property="og:locale" content="es_CO">
  <meta property="og:site_name" content="Cervecería Artesanal Meridiano">
  <meta property="og:title" content="meridiano — Cerveza artesanal de lote pequeño, elaborada sin prisa">
  <meta property="og:description" content="Explora nuestros seis estilos en barril, descarga la carta en PDF y visítanos en Quinta Camacho, Bogotá.">
  <meta property="og:url" content="https://meridiano.autonomek.com/">
  <meta property="og:image" content="https://meridiano.autonomek.com/assets/og-image.jpg">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:title" content="meridiano — Cervecería Artesanal">
  <meta name="twitter:description" content="Lotes de 500 L, ingredientes andinos y taproom en Bogotá.">
  <meta name="twitter:image" content="https://meridiano.autonomek.com/assets/og-image.jpg">

  <!-- Favicons -->
  <link rel="icon" type="image/svg+xml" href="assets/favicon.svg">
  <link rel="icon" sizes="any" href="assets/favicon.ico">
  <link rel="apple-touch-icon" href="assets/apple-touch-icon.png">

  <!-- Tipografía Google Fonts -->
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,400;9..144,600&family=Inter:wght@400;500;600&display=swap" rel="stylesheet" media="print" onload="this.media='all'">
  <noscript><link href="https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,400;9..144,600&family=Inter:wght@400;500;600&display=swap" rel="stylesheet"></noscript>
  <link rel="stylesheet" href="styles.css">

  <!-- JSON-LD: Brewery / LocalBusiness & FAQPage -->
  <script type="application/ld+json">
  {{
    "@context": "https://schema.org",
    "@graph": [
      {{
        "@type": ["Brewery", "LocalBusiness"],
        "@id": "https://meridiano.autonomek.com/#brewery",
        "name": "Cervecería Artesanal Meridiano",
        "url": "https://meridiano.autonomek.com/",
        "image": "https://meridiano.autonomek.com/assets/og-image.jpg",
        "description": "Cervecería artesanal de lote pequeño y taproom en Bogotá, especializada en fermentación lenta en frío y maltas tostadas.",
        "telephone": "+57 300 000 0000",
        "email": "hola@cerveceriameridiano.com",
        "priceRange": "$$",
        "servesCuisine": "Cerveza artesanal y cocina de taproom",
        "hasMenu": "https://meridiano.autonomek.com/carta-meridiano.pdf",
        "address": {{
          "@type": "PostalAddress",
          "streetAddress": "Carrera 11 # 70A-24, Quinta Camacho",
          "addressLocality": "Bogotá",
          "addressRegion": "Cundinamarca",
          "postalCode": "110231",
          "addressCountry": "CO"
        }},
        "geo": {{
          "@type": "GeoCoordinates",
          "latitude": 4.6562,
          "longitude": -74.0589
        }},
        "openingHoursSpecification": [
          {{
            "@type": "OpeningHoursSpecification",
            "dayOfWeek": ["Tuesday", "Wednesday", "Thursday"],
            "opens": "15:00",
            "closes": "22:30"
          }},
          {{
            "@type": "OpeningHoursSpecification",
            "dayOfWeek": ["Friday", "Saturday"],
            "opens": "13:00",
            "closes": "23:30"
          }},
          {{
            "@type": "OpeningHoursSpecification",
            "dayOfWeek": "Sunday",
            "opens": "13:00",
            "closes": "20:00"
          }}
        ],
        "aggregateRating": {{
          "@type": "AggregateRating",
          "ratingValue": "4.9",
          "reviewCount": "142"
        }}
      }},
      {{
        "@type": "FAQPage",
        "mainEntity": [
          {{
            "@type": "Question",
            "name": "¿Se requiere reserva para visitar el taproom?",
            "acceptedAnswer": {{
              "@type": "Answer",
              "text": "Para mesas de hasta seis personas atendemos por orden de llegada sin necesidad de reserva. Para grupos más grandes o recorridos guiados recomendamos escribir por WhatsApp con al menos 24 horas de anticipación."
            }}
          }},
          {{
            "@type": "Question",
            "name": "¿Tienen opciones sin alcohol o sin gluten?",
            "acceptedAnswer": {{
              "@type": "Answer",
              "text": "Sí. Contamos de forma permanente con kombucha lupulada (0.0% ABV) y cerveza de jengibre artesanal fermentada en casa, ambas naturalmente libres de gluten, además de sidra seca de manzana de Boyacá."
            }}
          }},
          {{
            "@type": "Question",
            "name": "¿Venden barriles o cerveza para eventos privados?",
            "acceptedAnswer": {{
              "@type": "Answer",
              "text": "Preparamos barriles retornables de 20 y 30 litros de cualquiera de nuestros estilos vigentes, junto con torre portátil y enfriador de serpiente, bajo reserva mínima de 4 días."
            }}
          }},
          {{
            "@type": "Question",
            "name": "¿Son pet-friendly?",
            "acceptedAnswer": {{
              "@type": "Answer",
              "text": "Nuestro jardín interior y la terraza son completamente pet-friendly. Disponemos de cuencos con agua fresca para tu compañero mientras disfrutas una pinta con calma."
            }}
          }},
          {{
            "@type": "Question",
            "name": "¿Hacen domicilios o envíos?",
            "acceptedAnswer": {{
              "@type": "Answer",
              "text": "Realizamos entregas el mismo día en Bogotá para cajas de 6 y 12 botellas y growlers sellados al vacío. Para otras ciudades de Colombia despachamos cajas de botellas en empaque protegido."
            }}
          }},
          {{
            "@type": "Question",
            "name": "¿Cómo puedo hacer un tour o cata guiada?",
            "acceptedAnswer": {{
              "@type": "Answer",
              "text": "Todos los jueves y sábados a las 4:00 p. m. abrimos grupos reducidos de hasta 12 personas para recorrer la planta de cobre y catar cuatro estilos directo de tanque con maridaje de quesos locales."
            }}
          }}
        ]
      }}
    ]
  }}
  </script>
</head>
<body>
  {SVGS['defs']}
  <a href="#contenido-principal" class="skip-link">Saltar al contenido principal</a>

  <!-- (1) HEADER FIJO SUTIL -->
  <header class="site-header">
    <div class="container site-header__inner">
      <a href="#inicio" class="brand-link" aria-label="Inicio de Cervecería Meridiano">
        {HEADER_COMPASS}
        <span class="brand-link__word">meridiano</span>
      </a>

      <nav class="main-nav" aria-label="Navegación principal">
        <a href="#cervezas">Cervezas</a>
        <a href="#historia">Historia</a>
        <a href="#carta-pdf">Carta PDF</a>
        <a href="#testimonios">Testimonios</a>
        <a href="#faq">FAQ</a>
        <a href="#ubicacion">Ubicación</a>
      </nav>

      <div class="header-actions">
        <a href="carta-meridiano.pdf" target="_blank" rel="noopener" class="btn btn--ghost btn--sm">Ver carta (PDF)</a>
        <button id="menuToggle" type="button" class="menu-toggle" aria-expanded="false" aria-controls="mobileNav" aria-label="Abrir menú de navegación">
          <svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" aria-hidden="true">
            <line x1="4" y1="7" x2="20" y2="7"/>
            <line x1="4" y1="12" x2="20" y2="12"/>
            <line x1="4" y1="17" x2="20" y2="17"/>
          </svg>
        </button>
      </div>
    </div>
  </header>

  <nav id="mobileNav" class="mobile-nav" aria-label="Menú móvil" hidden>
    <ul class="mobile-nav__list">
      <li><a href="#cervezas">Cervezas</a></li>
      <li><a href="#historia">Historia</a></li>
      <li><a href="#carta-pdf">Carta PDF</a></li>
      <li><a href="#testimonios">Testimonios</a></li>
      <li><a href="#faq">FAQ</a></li>
      <li><a href="#ubicacion">Ubicación</a></li>
    </ul>
    <div class="mobile-nav__cta">
      <a href="carta-meridiano.pdf" target="_blank" rel="noopener" class="btn btn--primary" style="width:100%;">Ver carta completa (PDF)</a>
    </div>
  </nav>

  <main id="contenido-principal">
    <!-- (2) HERO PRINCIPAL -->
    <section id="inicio" class="hero">
      <div class="container hero__grid">
        <div>
          <p class="eyebrow">Cervecería Artesanal · Quinta Camacho, Bogotá</p>
          <h1 class="hero__title">Cerveza artesanal de lote pequeño, elaborada sin prisa.</h1>
          <p class="hero__subtitle">Cocemos seis recetas propias en lotes de 500 litros con agua pura de páramo, maltas seleccionadas y guarda fría prolongada. De nuestra cava de cobre directo a tu vaso en el taproom.</p>
          <div class="hero__ctas">
            <a href="#cervezas" class="btn btn--primary">Explorar nuestras cervezas</a>
            <a href="carta-meridiano.pdf" download="carta-meridiano.pdf" class="btn btn--ghost">Descargar carta en PDF</a>
          </div>
          <dl class="hero__meta">
            <div>
              <dt>Escala de cocción</dt>
              <dd>Lotes de 500 litros</dd>
            </div>
            <div>
              <dt>Maduración</dt>
              <dd>28 a 45 días en frío</dd>
            </div>
            <div>
              <dt>Grifos activos</dt>
              <dd>6 estilos de la casa</dd>
            </div>
          </dl>
        </div>

        <div id="heroVisual" class="hero__visual">
          {SVGS['hero']}
          <p class="hero__caption">Lámina I · Calderas vivas, fermentación lenta y lúpulo andino</p>
        </div>
      </div>
    </section>

    <!-- (3) NUESTRAS CERVEZAS -->
    <section id="cervezas" class="section section--ornament">
      <div class="container">
        <div class="section__head" data-reveal>
          <div>
            <p class="eyebrow">Pizarra de grifos</p>
            <h2 class="section__title">Nuestras cervezas de la casa</h2>
          </div>
          <div class="beer-filters" role="group" aria-label="Filtrar cervezas por perfil">
            <button type="button" class="filter-btn" data-filter="todas" aria-pressed="true">Todas (6)</button>
            <button type="button" class="filter-btn" data-filter="lupulada" aria-pressed="false">Lupuladas</button>
            <button type="button" class="filter-btn" data-filter="oscura" aria-pressed="false">Oscuras y tostadas</button>
            <button type="button" class="filter-btn" data-filter="clasica" aria-pressed="false">Clásicas y ligeras</button>
          </div>
        </div>
        <p id="beerCount" class="sr-only" aria-live="polite">Mostrando 6 de 6 cervezas de la casa.</p>

        <div class="beer-grid">
          <article class="beer-card" data-group="lupulada" data-reveal>
            <div class="beer-card__media">
              {SVGS['beers']['ipa']}
            </div>
            <div class="beer-card__top">
              <span class="beer-card__style">West Coast IPA</span>
              <span class="beer-card__specs">6.4% ABV · 58 IBU</span>
            </div>
            <h3 class="beer-card__title">IPA del Valle</h3>
            <p class="beer-card__notes">Aromática y seca gracias al dry-hopping en frío. Notas de pomelo rosado, resina de pino andino y un amargor definido que limpia el paladar.</p>
            <p class="beer-card__pairing"><strong>Maridaje sugerido:</strong> Hamburguesa Meridiano con queso Paipa o tacos crujientes.</p>
          </article>

          <article class="beer-card" data-group="oscura" data-reveal>
            <div class="beer-card__media">
              {SVGS['beers']['stout']}
            </div>
            <div class="beer-card__top">
              <span class="beer-card__style">Oatmeal Oak Stout</span>
              <span class="beer-card__specs">6.8% ABV · 36 IBU</span>
            </div>
            <h3 class="beer-card__title">Stout de Roble</h3>
            <p class="beer-card__notes">De espuma cremosa y cuerpo sedoso con avena en hojuelas. Reposada sobre duelas de roble tostado; recuerda a cacao del Huila y espresso.</p>
            <p class="beer-card__pairing"><strong>Maridaje sugerido:</strong> Empanadas de cordero braseado o torta tibia de cacao al 70%.</p>
          </article>

          <article class="beer-card" data-group="clasica" data-reveal>
            <div class="beer-card__media">
              {SVGS['beers']['pilsner']}
            </div>
            <div class="beer-card__top">
              <span class="beer-card__style">Bohemian Pilsner</span>
              <span class="beer-card__specs">4.9% ABV · 30 IBU</span>
            </div>
            <h3 class="beer-card__title">Pilsner de Montaña</h3>
            <p class="beer-card__notes">Cinco semanas de guarda fría en tanque horizontal. Dorada y brillante, con carácter de corteza de pan fresco, flores herbales y final nítido.</p>
            <p class="beer-card__pairing"><strong>Maridaje sugerido:</strong> Pretzel de masa madre con sal marina o quesos frescos campesinos.</p>
          </article>

          <article class="beer-card" data-group="oscura" data-reveal>
            <div class="beer-card__media">
              {SVGS['beers']['amber']}
            </div>
            <div class="beer-card__top">
              <span class="beer-card__style">Malt Amber Ale</span>
              <span class="beer-card__specs">5.4% ABV · 26 IBU</span>
            </div>
            <h3 class="beer-card__title">Amber Ale Tostada</h3>
            <p class="beer-card__notes">Equilibrio amable entre cinco maltas caramelizadas y lúpulos terrosos. Aromas a panela tostada, almendra y caramelo suave sin empalagar.</p>
            <p class="beer-card__pairing"><strong>Maridaje sugerido:</strong> Chorizo artesanal a la brasa con papas sabaneras al romero.</p>
          </article>

          <article class="beer-card" data-group="clasica" data-reveal>
            <div class="beer-card__media">
              {SVGS['beers']['blonde']}
            </div>
            <div class="beer-card__top">
              <span class="beer-card__style">Honey Blonde Ale</span>
              <span class="beer-card__specs">4.6% ABV · 18 IBU</span>
            </div>
            <h3 class="beer-card__title">Blonde de Miel</h3>
            <p class="beer-card__notes">Ligera, refrescante y delicadamente perfumada con miel multifloral de Boyacá añadida al final del hervor e infusión suave de manzanilla silvestre.</p>
            <p class="beer-card__pairing"><strong>Maridaje sugerido:</strong> Tabla de quesos madurados con jalea de cerveza y pan artesanal.</p>
          </article>

          <article class="beer-card" data-group="oscura" data-reveal>
            <div class="beer-card__media">
              {SVGS['beers']['porter']}
            </div>
            <div class="beer-card__top">
              <span class="beer-card__style">Smoked Robust Porter</span>
              <span class="beer-card__specs">5.9% ABV · 32 IBU</span>
            </div>
            <h3 class="beer-card__title">Porter Ahumada</h3>
            <p class="beer-card__notes">Cebada malteada y ahumada lentamente sobre leña de roble y aliso. Notas profundas de chocolate oscuro, fogata seca y un sutil matiz especiado.</p>
            <p class="beer-card__pairing"><strong>Maridaje sugerido:</strong> Costillas glaseadas o quesos semicurados de oveja.</p>
          </article>
        </div>
      </div>
    </section>

    <!-- (4) CARTA EN PDF -->
    <section id="carta-pdf" class="section section--alt section--ornament">
      <div class="container">
        <div class="carta-box" data-reveal>
          <div>
            <p class="eyebrow">Documento completo del taproom</p>
            <h2 class="section__title" style="margin-bottom:16px;">Consulta o descarga nuestra carta en PDF</h2>
            <p style="margin:0 0 22px; color:var(--ink-soft);">Encuentra los precios actualizados por vaso (330 ml), pinta (473 ml) y growler de litro, nuestras tablas de cocina artesanal, cajas para llevar y tarifas de barriles para eventos privados.</p>
            <ul class="carta-box__list">
              <li><span>6 estilos en barril + tabla Flight de 4</span><span>Desde $14.000 COP</span></li>
              <li><span>Cocina de taproom &amp; tablas de quesos</span><span>Desde $19.000 COP</span></li>
              <li><span>Cajas de 6 / 12 botellas &amp; barriles 20 L</span><span>Desde $68.000 COP</span></li>
            </ul>
            <div class="carta-box__actions">
              <a href="carta-meridiano.pdf" target="_blank" rel="noopener" class="btn btn--primary">Ver carta en línea</a>
              <a href="carta-meridiano.pdf" download="carta-meridiano.pdf" class="btn btn--ghost">Descargar carta (PDF)</a>
            </div>
          </div>

          <aside class="carta-preview" aria-label="Resumen de la carta impresa de Meridiano">
            <div class="carta-preview__header">
              <span class="carta-preview__brand">meridiano</span>
              <span class="carta-preview__badge">Edición Noviembre · 2 páginas</span>
            </div>
            <div class="carta-preview__rows">
              <div class="carta-preview__row"><span>Pilsner de Montaña (330 / 473 ml)</span><strong>$14.000 / $18.000</strong></div>
              <div class="carta-preview__row"><span>Blonde de Miel (330 / 473 ml)</span><strong>$14.500 / $18.500</strong></div>
              <div class="carta-preview__row"><span>Amber Ale Tostada (330 / 473 ml)</span><strong>$15.000 / $19.000</strong></div>
              <div class="carta-preview__row"><span>IPA del Valle (330 / 473 ml)</span><strong>$16.000 / $21.000</strong></div>
              <div class="carta-preview__row"><span>Porter Ahumada (330 / 473 ml)</span><strong>$16.000 / $20.500</strong></div>
              <div class="carta-preview__row"><span>Stout de Roble (330 / 473 ml)</span><strong>$17.000 / $22.000</strong></div>
              <div class="carta-preview__row" style="padding-top:8px; border-top:1px solid var(--border);"><span>Tabla Flight × 4 estilos</span><strong>$34.000</strong></div>
            </div>
          </aside>
        </div>
      </div>
    </section>

    <!-- (5) HISTORIA Y PROCESO ARTESANAL -->
    <section id="historia" class="section section--ornament">
      <div class="container story-grid">
        <div class="story__plate" data-reveal>
          {SVGS['historia']}
        </div>
        <div class="story__body" data-reveal>
          <p class="eyebrow">Oficio y origen</p>
          <h2 class="section__title" style="margin-bottom:18px;">Tiempo largo, ingrediente honesto y lote breve.</h2>
          <p>Meridiano nació en 2021 en una casona de ladrillo de Quinta Camacho con una convicción sencilla: la cerveza merece la misma pausa que el pan de masa madre o un buen café tostado al detalle.</p>
          <p>Trabajamos con agua blanda de montaña ajustada mineralmente para cada estilo, cebada de cosechas andinas y mieles de Boyacá. Nunca aceleramos la fermentación ni filtramos en exceso para preservar el cuerpo natural del grano.</p>

          <div class="story-steps">
            <div>
              <span class="story-step__num">01 · Agua e ingrediente</span>
              <h3 class="story-step__title">Trazabilidad local</h3>
              <p class="story-step__desc">Maltas tostadas, miel multifloral boyacense y cacao del Huila en cada receta.</p>
            </div>
            <div>
              <span class="story-step__num">02 · Maceración lenta</span>
              <h3 class="story-step__title">Infusión en cobre</h3>
              <p class="story-step__desc">Lotes estrictos de 500 L cocidos por gravedad para cuidar los azúcares del mosto.</p>
            </div>
            <div>
              <span class="story-step__num">03 · Fermentación fría</span>
              <h3 class="story-step__title">Paciencia en bodega</h3>
              <p class="story-step__desc">Entre 28 y 45 días de maduración controlada para lograr burbuja fina y nitidez.</p>
            </div>
            <div>
              <span class="story-step__num">04 · Directo del tanque</span>
              <h3 class="story-step__title">Del acero a tu mesa</h3>
              <p class="story-step__desc">Servida sin pasteurización desde la cava contigua al jardín de nuestro taproom.</p>
            </div>
          </div>
        </div>
      </div>
    </section>

    <!-- (6) TESTIMONIOS -->
    <section id="testimonios" class="section section--alt section--ornament">
      <div class="container">
        <div class="section__head" data-reveal>
          <div>
            <p class="eyebrow">Bitácora de mesa</p>
            <h2 class="section__title">Quienes vuelven por otro vaso</h2>
          </div>
          <p class="section__lead">Reseñas reales de quienes comparten la barra, las tablas de degustación y las tardes de cata guiada.</p>
        </div>

        <div class="reviews-grid">
          <article class="review-card" data-reveal>
            <div>
              <div class="review-stars" role="img" aria-label="Calificación 5 de 5 estrellas">
                <svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2.5l2.9 5.9 6.5.9-4.7 4.6 1.1 6.5L12 17.3l-5.8 3.1 1.1-6.5L2.6 9.3l6.5-.9L12 2.5z"/></svg>
                <svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2.5l2.9 5.9 6.5.9-4.7 4.6 1.1 6.5L12 17.3l-5.8 3.1 1.1-6.5L2.6 9.3l6.5-.9L12 2.5z"/></svg>
                <svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2.5l2.9 5.9 6.5.9-4.7 4.6 1.1 6.5L12 17.3l-5.8 3.1 1.1-6.5L2.6 9.3l6.5-.9L12 2.5z"/></svg>
                <svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2.5l2.9 5.9 6.5.9-4.7 4.6 1.1 6.5L12 17.3l-5.8 3.1 1.1-6.5L2.6 9.3l6.5-.9L12 2.5z"/></svg>
                <svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2.5l2.9 5.9 6.5.9-4.7 4.6 1.1 6.5L12 17.3l-5.8 3.1 1.1-6.5L2.6 9.3l6.5-.9L12 2.5z"/></svg>
              </div>
              <blockquote class="review-card__quote">«La Pilsner de Montaña tiene un amargor limpio difícil de encontrar en la ciudad. Se nota que no apresuran los tiempos de tanque; el patio interno invita a conversar sin música a todo volumen.»</blockquote>
            </div>
            <div class="review-card__author">
              <span class="review-card__name">Camila Restrepo</span>
              <span class="review-card__meta">Visita al taproom · Tabla Flight y Pilsner</span>
            </div>
          </article>

          <article class="review-card" data-reveal>
            <div>
              <div class="review-stars" role="img" aria-label="Calificación 5 de 5 estrellas">
                <svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2.5l2.9 5.9 6.5.9-4.7 4.6 1.1 6.5L12 17.3l-5.8 3.1 1.1-6.5L2.6 9.3l6.5-.9L12 2.5z"/></svg>
                <svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2.5l2.9 5.9 6.5.9-4.7 4.6 1.1 6.5L12 17.3l-5.8 3.1 1.1-6.5L2.6 9.3l6.5-.9L12 2.5z"/></svg>
                <svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2.5l2.9 5.9 6.5.9-4.7 4.6 1.1 6.5L12 17.3l-5.8 3.1 1.1-6.5L2.6 9.3l6.5-.9L12 2.5z"/></svg>
                <svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2.5l2.9 5.9 6.5.9-4.7 4.6 1.1 6.5L12 17.3l-5.8 3.1 1.1-6.5L2.6 9.3l6.5-.9L12 2.5z"/></svg>
                <svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2.5l2.9 5.9 6.5.9-4.7 4.6 1.1 6.5L12 17.3l-5.8 3.1 1.1-6.5L2.6 9.3l6.5-.9L12 2.5z"/></svg>
              </div>
              <blockquote class="review-card__quote">«Fuimos el sábado a la cata guiada de las cuatro de la tarde. Probar la Stout de Roble recién sacada del madurador con las empanadas de cordero fue una experiencia memorable.»</blockquote>
            </div>
            <div class="review-card__author">
              <span class="review-card__name">Andrés Felipe Mora</span>
              <span class="review-card__meta">Tour y cata guiada · Sábados 4:00 p. m.</span>
            </div>
          </article>

          <article class="review-card" data-reveal>
            <div>
              <div class="review-stars" role="img" aria-label="Calificación 5 de 5 estrellas">
                <svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2.5l2.9 5.9 6.5.9-4.7 4.6 1.1 6.5L12 17.3l-5.8 3.1 1.1-6.5L2.6 9.3l6.5-.9L12 2.5z"/></svg>
                <svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2.5l2.9 5.9 6.5.9-4.7 4.6 1.1 6.5L12 17.3l-5.8 3.1 1.1-6.5L2.6 9.3l6.5-.9L12 2.5z"/></svg>
                <svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2.5l2.9 5.9 6.5.9-4.7 4.6 1.1 6.5L12 17.3l-5.8 3.1 1.1-6.5L2.6 9.3l6.5-.9L12 2.5z"/></svg>
                <svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2.5l2.9 5.9 6.5.9-4.7 4.6 1.1 6.5L12 17.3l-5.8 3.1 1.1-6.5L2.6 9.3l6.5-.9L12 2.5z"/></svg>
                <svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2.5l2.9 5.9 6.5.9-4.7 4.6 1.1 6.5L12 17.3l-5.8 3.1 1.1-6.5L2.6 9.3l6.5-.9L12 2.5z"/></svg>
              </div>
              <blockquote class="review-card__quote">«Alquilamos un barril de 20 L de Blonde de Miel para un almuerzo familiar. Llegaron puntuales con el enfriador impecable y mis invitados que no toman alcohol disfrutaron la kombucha de la casa.»</blockquote>
            </div>
            <div class="review-card__author">
              <span class="review-card__name">Valeria &amp; Mateo Dávila</span>
              <span class="review-card__meta">Pedido de barril 20 L · Evento privado</span>
            </div>
          </article>
        </div>
      </div>
    </section>

    <!-- (7) PREGUNTAS FRECUENTES (FAQ) -->
    <section id="faq" class="section section--ornament">
      <div class="container">
        <div class="section__head" data-reveal>
          <div>
            <p class="eyebrow">Antes de venir</p>
            <h2 class="section__title">Preguntas frecuentes</h2>
          </div>
          <p class="section__lead">Todo lo que necesitas saber sobre reservas, barriles para eventos, opciones sin alcohol y horarios de cata.</p>
        </div>

        <div class="faq-list" data-reveal>
          <details class="faq-item" open>
            <summary>
              <span>¿Se requiere reserva para visitar el taproom?</span>
              <svg class="faq-item__icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" aria-hidden="true">
                <line x1="12" y1="5" x2="12" y2="19"/>
                <line x1="5" y1="12" x2="19" y2="12"/>
              </svg>
            </summary>
            <div class="faq-item__answer">
              <p>Para mesas de hasta seis personas atendemos por orden de llegada sin necesidad de reserva. Para grupos más grandes o recorridos guiados recomendamos escribir por WhatsApp con al menos 24 horas de anticipación.</p>
            </div>
          </details>

          <details class="faq-item">
            <summary>
              <span>¿Tienen opciones sin alcohol o sin gluten?</span>
              <svg class="faq-item__icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" aria-hidden="true">
                <line x1="12" y1="5" x2="12" y2="19"/>
                <line x1="5" y1="12" x2="19" y2="12"/>
              </svg>
            </summary>
            <div class="faq-item__answer">
              <p>Sí. Contamos de forma permanente con kombucha lupulada (0.0% ABV) y cerveza de jengibre artesanal fermentada en casa, ambas naturalmente libres de gluten, además de sidra seca de manzana de Boyacá.</p>
            </div>
          </details>

          <details class="faq-item">
            <summary>
              <span>¿Venden barriles o cerveza para eventos privados?</span>
              <svg class="faq-item__icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" aria-hidden="true">
                <line x1="12" y1="5" x2="12" y2="19"/>
                <line x1="5" y1="12" x2="19" y2="12"/>
              </svg>
            </summary>
            <div class="faq-item__answer">
              <p>Preparamos barriles retornables de 20 y 30 litros de cualquiera de nuestros estilos vigentes, junto con torre portátil y enfriador de serpiente, bajo reserva mínima de 4 días.</p>
            </div>
          </details>

          <details class="faq-item">
            <summary>
              <span>¿Son pet-friendly?</span>
              <svg class="faq-item__icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" aria-hidden="true">
                <line x1="12" y1="5" x2="12" y2="19"/>
                <line x1="5" y1="12" x2="19" y2="12"/>
              </svg>
            </summary>
            <div class="faq-item__answer">
              <p>Nuestro jardín interior y la terraza son completamente pet-friendly. Disponemos de cuencos con agua fresca para tu compañero mientras disfrutas una pinta con calma.</p>
            </div>
          </details>

          <details class="faq-item">
            <summary>
              <span>¿Hacen domicilios o envíos?</span>
              <svg class="faq-item__icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" aria-hidden="true">
                <line x1="12" y1="5" x2="12" y2="19"/>
                <line x1="5" y1="12" x2="19" y2="12"/>
              </svg>
            </summary>
            <div class="faq-item__answer">
              <p>Realizamos entregas el mismo día en Bogotá para cajas de 6 y 12 botellas y growlers sellados al vacío. Para otras ciudades de Colombia despachamos cajas de botellas en empaque protegido.</p>
            </div>
          </details>

          <details class="faq-item">
            <summary>
              <span>¿Cómo puedo hacer un tour o cata guiada?</span>
              <svg class="faq-item__icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" aria-hidden="true">
                <line x1="12" y1="5" x2="12" y2="19"/>
                <line x1="5" y1="12" x2="19" y2="12"/>
              </svg>
            </summary>
            <div class="faq-item__answer">
              <p>Todos los jueves y sábados a las 4:00 p. m. abrimos grupos reducidos de hasta 12 personas para recorrer la planta de cobre y catar cuatro estilos directo de tanque con maridaje de quesos locales.</p>
            </div>
          </details>
        </div>
      </div>
    </section>

    <!-- (8) UBICACIÓN Y GOOGLE MAPS -->
    <section id="ubicacion" class="section section--alt section--ornament">
      <div class="container">
        <div class="section__head" data-reveal>
          <div>
            <p class="eyebrow">Cava y Taproom</p>
            <h2 class="section__title">Visítanos en Quinta Camacho</h2>
          </div>
          <p class="section__lead">Una casa republicana con patio de ladrillo a dos cuadras de la estación Calle 72.</p>
        </div>

        <div class="location-grid" data-reveal>
          <div class="location-card">
            <div>
              <div id="openStatus" class="location-status">
                <span class="location-status__dot" aria-hidden="true"></span>
                <span>Taproom · Horario Bogotá</span>
              </div>

              <dl class="location-details">
                <div>
                  <dt>Dirección</dt>
                  <dd>Carrera 11 # 70A-24, Quinta Camacho, Bogotá D.C., Colombia</dd>
                </div>
                <div>
                  <dt>Horarios de atención</dt>
                  <dd>
                    <ul class="location-hours">
                      <li><span>Lunes</span><span>Cerrado (mantenimiento de cava)</span></li>
                      <li><span>Martes a jueves</span><span>3:00 p. m. – 10:30 p. m.</span></li>
                      <li><span>Viernes y sábado</span><span>1:00 p. m. – 11:30 p. m.</span></li>
                      <li><span>Domingo</span><span>1:00 p. m. – 8:00 p. m.</span></li>
                    </ul>
                  </dd>
                </div>
                <div>
                  <dt>Teléfono y correo</dt>
                  <dd><a href="tel:+573000000000">+57 300 000 0000</a> · <a href="mailto:hola@cerveceriameridiano.com">hola@cerveceriameridiano.com</a></dd>
                </div>
              </dl>
            </div>

            <div>
              <a href="https://maps.google.com/?q=4.6562,-74.0589" target="_blank" rel="noopener" class="btn btn--primary">Cómo llegar en Google Maps</a>
            </div>
          </div>

          <div class="map-frame">
            <iframe
              src="https://maps.google.com/maps?q=4.6562,-74.0589&hl=es&z=16&output=embed"
              title="Mapa de ubicación de Cervecería Artesanal Meridiano en Quinta Camacho, Bogotá"
              loading="lazy"
              referrerpolicy="no-referrer-when-downgrade"
              allowfullscreen
            ></iframe>
          </div>
        </div>
      </div>
    </section>

    <!-- (9) POLÍTICAS LEGALES Y CONSUMO RESPONSABLE -->
    <section aria-label="Consumo responsable y enlaces legales" class="responsible-band">
      <div class="container responsible-band__inner">
        <p class="responsible-band__notice">
          <strong>Aviso de Consumo Responsable (+18):</strong> Prohíbese el expendio de bebidas embriagantes a menores de edad. El exceso de alcohol es perjudicial para la salud. (+18). Si vas a conducir, elige nuestras bebidas 0.0% ABV.
        </p>
        <nav class="responsible-band__links" aria-label="Documentos legales">
          <a href="politica-privacidad.html">Política de Privacidad</a>
          <a href="terminos-condiciones.html">Términos y Condiciones</a>
          <a href="politica-cookies.html">Política de Cookies</a>
        </nav>
      </div>
    </section>
  </main>

  <!-- (11) FOOTER ILUSTRADO VIVO ESTILO "MERIDIAN" (CLÍMAX EN MOVIMIENTO) -->
  <footer class="footer">
    <div class="footer__visual" aria-hidden="true">
      {SVGS['footer']}
    </div>

    <div class="footer__content">
      {COMPASS_SVG}
      <p class="footer__brand"><a href="#inicio" aria-label="Inicio de Meridiano">meridiano</a></p>
      <p class="footer__tagline">La ruta lenta hacia una gran cerveza. Fermentada en lotes pequeños, servida con calma.</p>

      <nav class="footer__nav" aria-label="Navegación del pie de página">
        <ul>
          <li><a href="#cervezas">Cervezas</a></li>
          <li><a href="#historia">Historia</a></li>
          <li><a href="carta-meridiano.pdf" target="_blank" rel="noopener">Carta PDF</a></li>
          <li><a href="#testimonios">Testimonios</a></li>
          <li><a href="#faq">FAQ</a></li>
          <li><a href="#ubicacion">Ubicación</a></li>
          <li><a href="politica-privacidad.html">Privacidad</a></li>
          <li><a href="terminos-condiciones.html">Términos</a></li>
        </ul>
      </nav>

      <p class="footer__copy">&copy; <span id="year">2026</span> Cervecería Artesanal Meridiano. Consumo responsable (+18).</p>
    </div>
  </footer>

  <!-- (10) BOTÓN FLOTANTE DE WHATSAPP -->
  <a
    href="https://wa.me/573000000000?text=Hola%20Cervecer%C3%ADa%20Meridiano%2C%20quisiera%20consultar%20disponibilidad%20para%20reservar%20o%20pedir%20cervezas."
    target="_blank"
    rel="noopener"
    class="wa-float"
    aria-label="Chatear por WhatsApp con Cervecería Meridiano"
  >
    <svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true">
      <path d="M12.04 2C6.58 2 2.13 6.45 2.13 11.91c0 1.75.46 3.45 1.32 4.95L2.05 22l5.25-1.38c1.45.79 3.08 1.21 4.74 1.21 5.46 0 9.91-4.45 9.91-9.91C21.95 6.45 17.5 2 12.04 2zm5.79 14.07c-.24.68-1.41 1.3-1.95 1.38-.5.07-1.13.1-1.82-.12-.42-.13-.96-.31-1.65-.61-2.9-1.25-4.79-4.18-4.94-4.38-.15-.2-1.18-1.57-1.18-2.99 0-1.42.74-2.12 1.01-2.41.26-.29.58-.36.77-.36.2 0 .39 0 .56.01.18.01.42-.07.66.5.24.58.83 2.02.9 2.17.07.15.12.32.02.52-.1.2-.15.32-.29.49-.15.17-.31.38-.44.51-.15.15-.3.31-.13.6.17.29.77 1.27 1.65 2.06 1.14 1.01 2.09 1.33 2.39 1.48.29.15.46.12.63-.07.17-.2.73-.85.92-1.14.2-.29.39-.24.66-.15.27.1 1.7.8 1.99.95.29.15.49.22.56.34.07.12.07.7-.17 1.38z"/>
    </svg>
    <span class="wa-float__label">WhatsApp</span>
  </a>

  <script src="main.js" defer></script>
</body>
</html>
"""

out_path = os.path.join(BASE_DIR, "index.html")
with open(out_path, "w", encoding="utf-8") as f:
    f.write(HTML)
print("Assembled", out_path, os.path.getsize(out_path), "bytes")
