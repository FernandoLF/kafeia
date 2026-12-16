"""Genera las 5 páginas HTML de KaFeIA con encabezado y pie compartidos.
Uso: python build_pages.py  ->  escribe los .html en frontend/
"""
from pathlib import Path

SITE_URL = "https://fernandolf.github.io/kafeia"  # <- cambia por tu dominio cuando lo compres
EMAIL = "hola@tudominio.com"  # <- correo de contacto
GITHUB_URL = "https://github.com/FernandoLF"
FUNDADOR = "Fernando López"
PORTAFOLIO_URL = "https://fernandolf.github.io"
LEMA = "Código, café e IA para que tu marca despierte"
# Catálogo de demos publicado (Cloudflare Pages). Vacío = las tarjetas piden el enlace por WhatsApp.
DEMOS_URL = ""
OUT = Path(__file__).parent / "frontend"

LOGO = '<span class="logo__tag">&lt;</span>Ka<span class="logo__fe">Fe</span><span class="logo__ia">IA</span><span class="logo__tag">/&gt;</span>'

# (href, etiqueta, submenú)
NAV = [
    ("servicios.html#landing", "Landing page", []),
    ("servicios.html#sitios", "Sitio web", []),
    ("servicios.html#tienda", "Tienda en línea", []),
    ("salones.html", "Software", [
        ("salones.html", "Para salones de belleza", "Próximamente · desde Q250 al mes"),
        ("clinicas.html", "Para clínicas", "Próximamente · a cotizar"),
    ]),
    ("capacitacion.html", "Capacitación IA", []),
    ("contacto.html", "Contacto", []),
]

# Pie: todas las páginas, incluidas las que no van en el menú
FOOTER_NAV = [
    ("index.html", "Inicio"),
    ("servicios.html", "Páginas web"),
    ("salones.html", "Software para salones"),
    ("clinicas.html", "Software para clínicas"),
    ("capacitacion.html", "Capacitación IA"),
    ("proyectos.html", "Proyectos"),
    ("contacto.html", "Contacto"),
]

WA_ICON = '<svg viewBox="0 0 32 32" aria-hidden="true"><path d="M16 3C9 3 3.3 8.6 3.3 15.6c0 2.2.6 4.4 1.7 6.3L3 29l7.3-1.9c1.8 1 3.8 1.5 5.8 1.5 7 0 12.7-5.6 12.7-12.6C28.8 8.6 23 3 16 3zm0 23.1c-1.9 0-3.7-.5-5.3-1.4l-.4-.2-4.3 1.1 1.2-4.2-.3-.4a10.3 10.3 0 0 1-1.6-5.5C5.3 9.9 10.1 5.2 16 5.2s10.6 4.7 10.6 10.5S21.8 26.1 16 26.1zm5.8-7.8c-.3-.2-1.9-.9-2.2-1-.3-.1-.5-.2-.7.2-.2.3-.8 1-1 1.2-.2.2-.4.2-.7.1-.3-.2-1.3-.5-2.6-1.6-1-.9-1.6-1.9-1.8-2.2-.2-.3 0-.5.1-.7l.5-.6c.2-.2.2-.4.3-.6.1-.2 0-.4 0-.6l-1-2.4c-.3-.6-.5-.5-.7-.5h-.6c-.2 0-.6.1-.9.4-.3.3-1.2 1.1-1.2 2.7s1.2 3.2 1.4 3.4c.2.2 2.4 3.6 5.7 5 .8.3 1.4.5 1.9.7.8.3 1.5.2 2.1.1.6-.1 1.9-.8 2.2-1.5.3-.7.3-1.4.2-1.5-.1-.2-.3-.3-.6-.4z"/></svg>'


def nav_item(href: str, label: str, sub: list, active: str) -> str:
    current = ' aria-current="page"' if href == active or any(h == active for h, *_ in sub) else ""
    if not sub:
        return f'        <li><a href="{href}"{current}>{label}</a></li>'
    items = "\n".join(
        f'            <li><a href="{h}"><strong>{l}</strong><small>{d}</small></a></li>' for h, l, d in sub
    )
    return f"""        <li class="has-sub">
          <a href="{href}"{current}>{label}</a>
          <button class="sub-toggle" type="button" aria-expanded="false" aria-label="Ver opciones de {label.lower()}">▾</button>
          <ul class="sub-menu">
{items}
          </ul>
        </li>"""


def header(active: str) -> str:
    links = "\n".join(nav_item(href, label, sub, active) for href, label, sub in NAV)
    return f"""  <a class="skip-link" href="#main">Saltar al contenido</a>
  <header class="site-header">
    <nav class="nav container" aria-label="Principal">
      <a class="logo" href="index.html" aria-label="KaFeIA, inicio">{LOGO}</a>
      <ul class="nav-links">
{links}
      </ul>
      <a class="btn btn--primary" href="contacto.html" data-open-assistant>Cotiza gratis</a>
      <button class="menu-toggle" aria-label="Abrir menú" aria-expanded="false">☰</button>
    </nav>
  </header>"""


FOOTER = f"""  <footer class="site-footer">
    <div class="container">
      <div class="footer-grid">
        <div>
          <a class="logo" href="index.html" aria-label="KaFeIA, inicio">{LOGO}</a>
          <p class="footer-lema">{LEMA}.</p>
          <p>Páginas web que capturan miradas, software para negocios y capacitación en IA. Desde Guatemala para todo el mundo hispanohablante.</p>
        </div>
        <div>
          <h4>Navegación</h4>
          <ul>
            {"".join(f'<li><a href="{h}">{l}</a></li>' for h, l in FOOTER_NAV)}
          </ul>
        </div>
        <div>
          <h4>Contacto</h4>
          <ul>
            <li><a href="#" data-wa>WhatsApp</a></li>
            <li><a href="mailto:{EMAIL}">{EMAIL}</a></li>
            <li><a href="{GITHUB_URL}" target="_blank" rel="noopener">GitHub</a></li>
            <li>Ciudad de Guatemala 🇬🇹</li>
          </ul>
        </div>
      </div>
      <div class="footer-bottom">© <span data-year></span> KaFeIA. Hecho a la medida, sin plantillas. · Fundada por Katherine y <a href="{PORTAFOLIO_URL}" target="_blank" rel="noopener">{FUNDADOR}</a></div>
    </div>
  </footer>

  <a class="wa-float" href="#" data-wa aria-label="Escríbenos por WhatsApp">{WA_ICON}</a>
  <script src="js/main.js" defer></script>
</body>
</html>
"""


def head(file: str, title: str, description: str, extra: str = "") -> str:
    url = f"{SITE_URL}/{'' if file == 'index.html' else file}"
    return f"""<!DOCTYPE html>
<html lang="es">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>{title}</title>
  <meta name="description" content="{description}" />
  <link rel="canonical" href="{url}" />
  <meta name="theme-color" content="#140c07" />
  <meta property="og:type" content="website" />
  <meta property="og:locale" content="es_LA" />
  <meta property="og:site_name" content="KaFeIA" />
  <meta property="og:title" content="{title}" />
  <meta property="og:description" content="{description}" />
  <meta property="og:url" content="{url}" />
  <meta property="og:image" content="{SITE_URL}/img/compartir.jpg" />
  <meta property="og:image:width" content="1200" />
  <meta property="og:image:height" content="630" />
  <meta name="twitter:card" content="summary_large_image" />
  <link rel="icon" href="data:image/svg+xml,<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 100'><rect width='100' height='100' rx='24' fill='%23140c07'/><path d='M22 44h48v12a24 24 0 0 1-48 0z' fill='%23f5e9d8'/><path d='M69 49h5a8 8 0 0 1 0 16h-7' fill='none' stroke='%23f5e9d8' stroke-width='6'/><path d='M38 36c-5-6 5-9 0-16M54 36c-5-6 5-9 0-16' fill='none' stroke='%23e3a15b' stroke-width='5' stroke-linecap='round'/></svg>" />
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="https://fonts.googleapis.com/css2?family=Caveat:wght@600;700&family=Fraunces:opsz,wght@9..144,600;9..144,700&family=Inter:wght@400;500;600&family=JetBrains+Mono:wght@500;700&display=swap" rel="stylesheet" />
  <link rel="stylesheet" href="css/styles.css" />
{extra}</head>
<body>
"""


CTA_BAND = """    <section class="section">
      <div class="container">
        <div class="cta-band reveal">
          <h2>¿Le servimos un café <span class="gradient-text">a tu marca</span>?</h2>
          <p class="lead" style="margin-inline:auto">Cuéntale tu proyecto a nuestro asistente con IA y recibe una orientación inicial en minutos. Sin compromiso, y con todo el gusto.</p>
          <div class="btn-row" style="justify-content:center">
            <a class="btn btn--primary" href="#" data-open-assistant>✦ Cuéntame tu proyecto</a>
            <a class="btn btn--ghost" href="#" data-wa>Escríbenos por WhatsApp</a>
          </div>
        </div>
      </div>
    </section>
"""

SCHEMA = f"""  <script type="application/ld+json">
  {{
    "@context": "https://schema.org",
    "@type": "ProfessionalService",
    "name": "KaFeIA",
    "slogan": "{LEMA}",
    "description": "Landing pages, sitios web y tiendas en línea a la medida que capturan la atención, software en la nube para salones de belleza y clínicas, y capacitación en IA.",
    "founder": [{{ "@type": "Person", "name": "Katherine" }}, {{ "@type": "Person", "name": "{FUNDADOR}", "url": "{PORTAFOLIO_URL}" }}],
    "url": "{SITE_URL}",
    "areaServed": ["GT", "MX", "US", "CA", "ES", "CO", "AR", "CL", "PE", "SV", "HN", "CR", "PA"],
    "address": {{ "@type": "PostalAddress", "addressLocality": "Ciudad de Guatemala", "addressCountry": "GT" }},
    "knowsLanguage": "es",
    "serviceType": ["Landing pages", "Sitios web", "Tiendas en línea", "Software para salones de belleza", "Software para clínicas", "Capacitación en inteligencia artificial"]
  }}
  </script>
"""

# ------------------------------------------------------------------ PÁGINAS

DEMOS = [
    ("acuario", "Acuario Azulmar", "Landing page",
     "Una pecera en 3D: bajas a 200 metros de profundidad con peces que nadan y sueltan burbujas."),
    ("clinica", "Clínica Sonrisa Viva", "Landing page",
     "Recorres la clínica sala por sala mientras un diente en 3D se repara frente a ti."),
    ("agencia", "Rumbo Quetzal", "Landing page",
     "Un globo terráqueo en 3D: el avión despega de Guatemala y vuela a cada destino."),
    ("turismo", "Camino Chapín", "Sitio web",
     "Del mapa al camino: recorres Guatemala parada por parada, con su platillo, idioma y traje."),
]


def demo_cards() -> str:
    """Fotos colgadas de un tendedero, como en la pared de una cafetería."""
    fotos = []
    for slug, nombre, tipo, texto in DEMOS:
        if DEMOS_URL:
            enlace = f'<a class="foto__ver" href="{DEMOS_URL}/{slug}/" target="_blank" rel="noopener">Ver la demo →</a>'
        else:
            enlace = f'<a class="foto__ver" href="#" data-wa="¡Hola KaFeIA! Quiero ver la demo {nombre}.">Pide el enlace de la demo →</a>'
        fotos.append(f"""          <article class="foto foto--{slug} reveal">
            <span class="foto__gancho" aria-hidden="true"></span>
            <img src="img/demos/{slug}.webp" width="800" height="420" alt="Vista del sitio demo {nombre}" loading="lazy" decoding="async" />
            <span class="foto__tipo">{tipo}</span>
            <h3>{nombre}</h3>
            <p>{texto}</p>
            {enlace}
          </article>""")
    return '        <div class="tendedero">\n' + "\n".join(fotos) + "\n        </div>\n"


TAZA = """        <div class="hero-art taza" aria-hidden="true">
          <div class="hero-art__glow"></div>
          <span class="grano grano--1"></span><span class="grano grano--2"></span><span class="grano grano--3"></span><span class="grano grano--4"></span>
          <div class="hero-art__tilt">
            <svg class="taza__svg" viewBox="0 0 420 470" role="presentation">
              <defs>
                <linearGradient id="ceramica" x1="0" x2="1">
                  <stop offset="0" stop-color="#b9a38a" /><stop offset=".28" stop-color="#fffaf2" /><stop offset=".55" stop-color="#f3e6d3" /><stop offset="1" stop-color="#9c8468" />
                </linearGradient>
                <linearGradient id="plato" x1="0" x2="1">
                  <stop offset="0" stop-color="#cdb99f" /><stop offset=".35" stop-color="#fffaf2" /><stop offset="1" stop-color="#a88f72" />
                </linearGradient>
                <radialGradient id="cafe" cx=".45" cy=".4" r=".7">
                  <stop offset="0" stop-color="#c88a4e" /><stop offset=".45" stop-color="#7a4522" /><stop offset="1" stop-color="#3a1d0c" />
                </radialGradient>
                <filter id="humo" x="-30%" y="-30%" width="160%" height="160%">
                  <feTurbulence type="fractalNoise" baseFrequency=".035" numOctaves="2" seed="4" />
                  <feDisplacementMap in="SourceGraphic" scale="9" />
                  <feGaussianBlur stdDeviation="1.2" />
                </filter>
                <filter id="difuso"><feGaussianBlur stdDeviation="5" /></filter>
              </defs>
              <ellipse cx="210" cy="438" rx="175" ry="22" fill="#000" opacity=".45" filter="url(#difuso)" />
              <ellipse cx="210" cy="410" rx="170" ry="36" fill="url(#plato)" />
              <ellipse cx="210" cy="404" rx="112" ry="20" fill="#d9c7ae" />
              <path d="M318 262c64-8 70 84-6 86" fill="none" stroke="url(#ceramica)" stroke-width="22" stroke-linecap="round" />
              <path d="M100 236c0 92 22 150 62 166h96c40-16 62-74 62-166z" fill="url(#ceramica)" />
              <ellipse cx="210" cy="236" rx="110" ry="26" fill="#fdf7ee" />
              <ellipse cx="210" cy="240" rx="98" ry="20" fill="url(#cafe)" />
              <text class="taza__arte" x="210" y="252" text-anchor="middle" transform="translate(210 245) scale(1 .3) translate(-210 -245)">&lt;/&gt;</text>
              <text class="taza__marca" x="210" y="330" text-anchor="middle">&lt;KaFeIA/&gt;</text>
              <g class="vapor">
                <path class="vapor__hilo" d="M170 222c-22-34 24-52 2-86s20-54 4-90" />
                <path class="vapor__hilo vapor__hilo--2" d="M210 222c-20-34 26-50 4-86s22-56 2-94" />
                <path class="vapor__hilo vapor__hilo--3" d="M250 222c-22-36 22-52 2-86s20-52 2-88" />
              </g>
              <g filter="url(#humo)">
                <text class="vapor__glifo vapor__glifo--codigo" x="210" y="120" text-anchor="middle">&lt;/&gt;</text>
                <text class="vapor__glifo vapor__glifo--ia" x="210" y="120" text-anchor="middle">IA</text>
              </g>
            </svg>
          </div>
        </div>
"""

INDEX = """  <main id="main">
    <section class="hero hero--cafe">
      <div class="container hero-grid">
        <div>
          <span class="eyebrow">☕ Código · Café · IA</span>
          <h1>Código, café e IA para que <span class="gradient-text">tu marca despierte</span></h1>
          <p class="lead">Somos KaFeIA. Creamos páginas web y software que atrapan la mirada desde el primer segundo: tu empresa cobra vida en internet, se diferencia de su competencia y se siente hecha solo para ti.</p>
          <div class="btn-row">
            <a class="btn btn--primary" href="#" data-open-assistant>✦ Cuéntame tu proyecto</a>
            <a class="btn btn--ghost" href="#menu-del-dia">Ver el menú</a>
          </div>
          <div class="hero-badges">
            <span>Un diseño distinto para cada cliente</span>
            <span>Animaciones que se quedan en la memoria</span>
            <span>Calidad de principio a fin</span>
          </div>
        </div>
""" + TAZA + """      </div>
    </section>

    <section class="section para-quien">
      <div class="container">
        <div class="section-head center reveal">
          <span class="eyebrow">¿Para quién es KaFeIA?</span>
          <h2>Cada quien pide su café <span class="gradient-text">a su manera</span></h2>
          <p class="lead">Seas profesional, tengas un emprendimiento, quieras renovar tu sitio o solo traigas una idea dando vueltas en la cabeza: cuéntanosla y la preparamos juntos, a tu gusto.</p>
        </div>
        <ul class="barra">
          <li class="vaso vaso--profesional reveal">
            <button class="vaso__btn" type="button" data-open-assistant data-asistente="Soy profesional y quiero una página que me traiga clientes.">
              <span class="vaso__taza" aria-hidden="true"><span class="vaso__tapa"></span><span class="vaso__vapor"></span><span class="vaso__manga">Profesional</span><span class="vaso__icono">👩‍⚕️</span></span>
              <span class="vaso__texto"><strong>Profesional</strong>Médico, abogado, arquitecto, coach… Una página que transmita confianza y te traiga clientes.</span>
              <span class="vaso__pide">Cuéntanos tu idea ☕</span>
            </button>
          </li>
          <li class="vaso vaso--emprendedor reveal">
            <button class="vaso__btn" type="button" data-open-assistant data-asistente="Tengo un emprendimiento y quiero darlo a conocer en internet.">
              <span class="vaso__taza" aria-hidden="true"><span class="vaso__tapa"></span><span class="vaso__vapor"></span><span class="vaso__manga">Emprendedor</span><span class="vaso__icono">🚀</span></span>
              <span class="vaso__texto"><strong>Emprendedor</strong>Tu negocio merece verse grande desde el primer día, aunque esté empezando.</span>
              <span class="vaso__pide">Cuéntanos tu idea ☕</span>
            </button>
          </li>
          <li class="vaso vaso--renovar reveal">
            <button class="vaso__btn" type="button" data-open-assistant data-asistente="Ya tengo un sitio web y quiero mejorarlo.">
              <span class="vaso__taza" aria-hidden="true"><span class="vaso__tapa"></span><span class="vaso__vapor"></span><span class="vaso__manga">Renovar mi sitio</span><span class="vaso__icono">🔄</span></span>
              <span class="vaso__texto"><strong>Renovar mi sitio</strong>¿Tu página se ve vieja, lenta o no te trae clientes? Le damos un buen despertar.</span>
              <span class="vaso__pide">Cuéntanos tu idea ☕</span>
            </button>
          </li>
          <li class="vaso vaso--idea reveal">
            <button class="vaso__btn" type="button" data-open-assistant data-asistente="Tengo una idea y quiero llevarla a cabo.">
              <span class="vaso__taza" aria-hidden="true"><span class="vaso__tapa"></span><span class="vaso__vapor"></span><span class="vaso__manga">Tengo una idea</span><span class="vaso__icono">💡</span></span>
              <span class="vaso__texto"><strong>Tengo una idea</strong>¿Una app, un sistema o algo que nadie ha hecho? Cuéntanosla y la hacemos realidad.</span>
              <span class="vaso__pide">Cuéntanos tu idea ☕</span>
            </button>
          </li>
        </ul>
        <p class="barra__pie reveal">¿No te ves en ninguno? <a href="#" data-open-assistant data-asistente="Hola, quiero contarles lo que necesito.">Cuéntanos lo que tengas en mente →</a></p>
      </div>
    </section>

    <section class="section section--alt despierta">
      <div class="container">
        <div class="section-head center reveal">
          <span class="eyebrow">La diferencia KaFeIA</span>
          <h2>Una plantilla se queda dormida. <span class="gradient-text">Tu marca, no.</span></h2>
          <p class="lead">Arrastra la taza y mira lo que pasa cuando a una página le servimos diseño propio, código hecho a mano y un toque de IA.</p>
        </div>
        <figure class="comparador reveal">
          <div class="maqueta maqueta--gris" aria-hidden="true">
            <div class="mq-nav"><b class="mq-logo">LOGO</b><i></i><i></i><i></i></div>
            <div class="mq-hero">
              <div class="mq-texto"><b>Bienvenidos a nuestra página web</b><p>Lorem ipsum dolor sit amet, consectetur adipiscing elit, sed do eiusmod.</p><span class="mq-btn">Leer más</span></div>
              <div class="mq-img">✕</div>
            </div>
            <div class="mq-cards">
              <div><i></i><b>Servicio 1</b><p>Lorem ipsum dolor sit amet.</p></div>
              <div><i></i><b>Servicio 2</b><p>Lorem ipsum dolor sit amet.</p></div>
              <div><i></i><b>Servicio 3</b><p>Lorem ipsum dolor sit amet.</p></div>
            </div>
          </div>
          <div class="maqueta maqueta--viva" aria-hidden="true">
            <div class="mq-nav"><b class="mq-logo">🥐 La Espiga</b><span>Pan</span><span>Pasteles</span><span>Pedidos</span></div>
            <div class="mq-hero">
              <div class="mq-texto"><b>Pan recién horneado, <em>a las 6 de la mañana</em></b><p>De masa madre, calientito y hecho en tu barrio.</p><span class="mq-btn">Pide por WhatsApp</span></div>
              <div class="mq-img"><span class="mq-sol"></span><span class="mq-pan">🍞</span><span class="mq-vaho"></span></div>
            </div>
            <div class="mq-cards">
              <div><i>🥐</i><b>Croissants</b><p>De mantequilla. Salen a las 7.</p></div>
              <div><i>🎂</i><b>Pasteles</b><p>Por encargo, con tu diseño.</p></div>
              <div><i>☕</i><b>Café</b><p>De Huehuetenango, recién molido.</p></div>
            </div>
          </div>
          <div class="comparador__linea" aria-hidden="true"><span class="comparador__chorro"></span><span class="comparador__asa">☕</span></div>
          <input class="comparador__rango" type="range" min="0" max="100" value="50" aria-label="Comparar la página con plantilla y la página hecha por KaFeIA" />
          <span class="comparador__rotulo comparador__rotulo--izq" aria-hidden="true">Con plantilla</span>
          <span class="comparador__rotulo comparador__rotulo--der" aria-hidden="true">Hecha por KaFeIA</span>
          <figcaption class="sr-only">A la izquierda, una página gris de plantilla con textos de relleno. A la derecha, la misma página para una panadería, con colores, fotos y animaciones propias.</figcaption>
        </figure>
        <ul class="promesas">
          <li class="reveal"><span>👀</span><div><h3>Capturamos la atención</h3><p>Movimiento, 3D e interacciones que hacen que tus visitantes se queden y te recuerden.</p></div></li>
          <li class="reveal"><span>✨</span><div><h3>Tu marca cobra vida</h3><p>Tus colores, tu historia y tu personalidad, convertidos en una experiencia que solo tú tienes.</p></div></li>
          <li class="reveal"><span>🏅</span><div><h3>Calidad que se nota</h3><p>Sitios rápidos, seguros y listos para Google. Algo que no todo mundo ofrece.</p></div></li>
        </ul>
      </div>
    </section>

    <section class="section recien">
      <div class="container">
        <div class="section-head center reveal">
          <span class="eyebrow">Recién servidos</span>
          <h2>Cada proyecto, <span class="gradient-text">una receta distinta</span></h2>
          <p class="lead">Ninguno se parece al otro, porque ningún negocio es igual. Estas demos las preparamos para mostrarte lo que podemos hacer por el tuyo.</p>
        </div>
""" + demo_cards() + """      </div>
    </section>

    <section class="section section--alt camino" id="camino">
      <div class="container">
        <div class="section-head center reveal">
          <span class="eyebrow">Cómo trabajamos</span>
          <h2>Del grano <span class="gradient-text">a la taza</span></h2>
          <p class="lead">Tu proyecto es un camino con cuatro paradas. Baja y recórrelo: así avanzamos juntos, sin prisas en lo importante.</p>
        </div>
        <div class="camino__mapa">
          <svg class="camino__svg" aria-hidden="true"><path class="camino__fondo" /><path class="camino__trazo" /></svg>
          <span class="camino__viajero" aria-hidden="true"><span>☕</span></span>
          <ol class="camino__paradas">
            <li class="parada">
              <div class="parada__punto" aria-hidden="true"><span>🌱</span></div>
              <div class="parada__texto">
                <span class="parada__nivel">Nivel 1 · 1 día</span>
                <h3>Cosecha</h3>
                <p>Conversamos 30 minutos de tu negocio, tus clientes y lo que te hace único. Ahí está el grano.</p>
                <p class="parada__recibes"><span aria-hidden="true">🎒</span> Te llevas <b>tu receta por escrito: qué lleva tu sitio y cuánto cuesta</b>.</p>
              </div>
            </li>
            <li class="parada">
              <div class="parada__punto" aria-hidden="true"><span>🔥</span></div>
              <div class="parada__texto">
                <span class="parada__nivel">Nivel 2 · 3 a 5 días</span>
                <h3>Tueste</h3>
                <p>Diseñamos tu página con la personalidad de tu marca. La ves y la apruebas antes de programar una sola línea.</p>
                <p class="parada__recibes"><span aria-hidden="true">🎒</span> Te llevas <b>el diseño de tu página para revisar y pedir cambios</b>.</p>
              </div>
            </li>
            <li class="parada">
              <div class="parada__punto" aria-hidden="true"><span>⚙️</span></div>
              <div class="parada__texto">
                <span class="parada__nivel">Nivel 3 · 1 a 3 semanas</span>
                <h3>Molienda</h3>
                <p>Programamos a mano, línea por línea, y usamos IA para hacerlo más rápido y más inteligente.</p>
                <p class="parada__recibes"><span aria-hidden="true">🎒</span> Te llevas <b>un enlace para ver tu sitio crecer cada semana</b>.</p>
              </div>
            </li>
            <li class="parada">
              <div class="parada__punto" aria-hidden="true"><span>☕</span></div>
              <div class="parada__texto">
                <span class="parada__nivel">Nivel final · 1 día</span>
                <h3>Servido</h3>
                <p>Publicamos tu sitio, lo dejamos listo para Google y te enseñamos a usarlo.</p>
                <p class="parada__recibes"><span aria-hidden="true">🎒</span> Te llevas <b>tu sitio en línea y una guía para usarlo</b>.</p>
              </div>
            </li>
          </ol>
        </div>
        <div class="tu-mapa reveal" aria-labelledby="tu-mapa-titulo">
          <h3 id="tu-mapa-titulo">El mapa de tu proyecto</h3>
          <ol class="tu-mapa__pasos">
            <li class="tu-mapa__aqui"><span class="tu-mapa__icono" aria-hidden="true">💡</span><b>Idea</b><small>Lo que traes</small><span class="tu-mapa__pin">Tú estás aquí</span></li>
            <li><span class="tu-mapa__icono" aria-hidden="true">🎨</span><b>Diseño</b><small>Tu marca, tu estilo</small></li>
            <li><span class="tu-mapa__icono" aria-hidden="true">💻</span><b>Programación</b><small>Hecho a mano</small></li>
            <li><span class="tu-mapa__icono" aria-hidden="true">🚀</span><b>Lanzamiento</b><small>En línea y en Google</small></li>
            <li><span class="tu-mapa__icono" aria-hidden="true">📈</span><b>Crecer</b><small>Visitas y clientes</small></li>
          </ol>
          <p class="tu-mapa__pie">Hoy estás con una idea. El siguiente paso es una conversación de 30 minutos.</p>
          <p class="tu-mapa__botones"><button class="btn btn--primary" type="button" data-open-assistant>Empezar mi camino</button> <a class="btn btn--ghost" href="servicios.html#prepara">☕ Prepara tu café</a></p>
        </div>
      </div>
    </section>

    <section class="section menu-dia" id="menu-del-dia">
      <div class="container">
        <div class="pizarra reveal">
          <header class="pizarra__head">
            <span class="pizarra__sub">Hoy en KaFeIA</span>
            <h2>Menú del día</h2>
          </header>
          <div class="pizarra__cols">
            <div>
              <h3>Páginas web</h3>
              <ul>
                <li><a href="servicios.html#landing"><span class="pz-nombre">Landing page</span><span class="pz-puntos"></span><span class="pz-precio"><small>desde</small> Q2,500</span></a><small>Un shot de impacto: una sola página con un objetivo.</small></li>
                <li><a href="servicios.html#sitios"><span class="pz-nombre">Sitio web</span><span class="pz-puntos"></span><span class="pz-precio"><small>desde</small> Q4,500</span></a><small>El clásico de la casa: tu empresa completa, hasta 5 páginas.</small></li>
                <li class="pz-favorita"><a href="servicios.html#premium"><span class="pz-nombre">★ Sitio Premium</span><span class="pz-nota">¡la que enamora!</span><span class="pz-puntos"></span><span class="pz-precio"><small>desde</small> Q7,500</span></a><small>Con espuma y arte latte: 3D, sonido y experiencias que se sienten.</small></li>
                <li><a href="servicios.html#tienda"><span class="pz-nombre">Tienda en línea</span><span class="pz-puntos"></span><span class="pz-precio"><small>desde</small> Q8,000</span></a><small>Doble carga: catálogo, carrito y pagos las 24 horas.</small></li>
              </ul>
            </div>
            <div>
              <h3>Software y extras</h3>
              <ul>
                <li><a href="salones.html"><span class="pz-nombre">Software para salones</span><span class="pz-puntos"></span><span class="pz-precio"><small>desde</small> Q250/mes</span></a><small>Agenda, cobros y comisiones con tu marca. Próximamente.</small></li>
                <li><a href="clinicas.html"><span class="pz-nombre">Software para clínicas</span><span class="pz-puntos"></span><span class="pz-precio">a cotizar</span></a><small>Citas y expediente clínico en la nube. Próximamente.</small></li>
                <li><a href="capacitacion.html"><span class="pz-nombre">Capacitación en IA</span><span class="pz-puntos"></span><span class="pz-precio">a tu medida</span></a><small>Talleres prácticos y en español, para ti o tu equipo.</small></li>
                <li><a href="#" data-open-assistant><span class="pz-nombre">Asistente con IA</span><span class="pz-puntos"></span><span class="pz-precio">extra</span></a><small>Agrégalo a cualquier pedido: atiende a tus clientes 24/7.</small></li>
              </ul>
            </div>
          </div>
          <p class="pizarra__pie">Todo preparado al momento. Nada de plantillas recalentadas. <a href="servicios.html#prepara">¿Lo armas tú? Prepara tu café →</a></p>
        </div>
        <p class="pricing-note reveal">Precios en quetzales, pago único en páginas web. ¿Fuera de Guatemala? Te cotizamos en dólares.</p>
      </div>
    </section>

    <section class="section section--alt">
      <div class="container">
        <div class="section-head center reveal">
          <span class="eyebrow">El ingrediente secreto</span>
          <h2>Tu sitio, <span class="gradient-text">con inteligencia artificial</span></h2>
        </div>
        <div class="grid grid-3">
          <article class="card reveal">
            <div class="card__icon">💬</div>
            <h3>Asistente 24/7</h3>
            <p>Un chat con IA que responde dudas de tus clientes a cualquier hora, como el que ves en la esquina de esta página.</p>
          </article>
          <article class="card reveal">
            <div class="card__icon">📋</div>
            <h3>Clientes mejor filtrados</h3>
            <p>El asistente hace las preguntas clave y te entrega cada contacto con su necesidad ya resumida.</p>
          </article>
          <article class="card reveal">
            <div class="card__icon">🔌</div>
            <h3>Integraciones con APIs</h3>
            <p>Conectamos tu sitio con WhatsApp, formularios, calendarios y otros servicios que tu negocio ya usa.</p>
          </article>
        </div>
      </div>
    </section>

""" + CTA_BAND + "  </main>\n"


SERVICIOS = """  <main id="main">
    <section class="page-hero">
      <div class="container">
        <span class="eyebrow">Páginas web</span>
        <h1>Elige el paquete <span class="gradient-text">para tu negocio</span></h1>
        <p class="lead">Cuatro paquetes con precio claro desde el inicio. Todos llevan nuestro sello: programados a la medida, sin plantillas, con detalles que se notan. El precio final depende del contenido y las funciones extra que necesites.</p>
        <p><a class="btn btn--ghost" href="#prepara">☕ Prepara tu sitio como un café</a></p>
      </div>
    </section>

    <section class="section" style="padding-top:20px">
      <div class="container grid grid-4 pricing">
        <article class="card plan reveal" id="landing">
          <div class="card__icon">🚀</div>
          <h2>Landing page</h2>
          <p class="plan__what">Una sola página enfocada en un objetivo: que te escriban, te compren o se registren.</p>
          <p class="plan__price"><small>desde</small> Q2,500 <small>pago único</small></p>
          <ul>
            <li>1 página con todas sus secciones</li>
            <li>Botón de WhatsApp y formulario de contacto</li>
            <li>Optimizada para celulares y para Google</li>
            <li>Ideal para anuncios en redes sociales</li>
          </ul>
          <p class="plan__time">⏱ Lista en 1 a 2 semanas</p>
          <a class="btn btn--ghost" href="#" data-wa="¡Hola KaFeIA! Me interesa el paquete Landing page.">Quiero mi landing</a>
        </article>
        <article class="card plan reveal" id="sitios">
          <div class="card__icon">🌐</div>
          <h2>Sitio web</h2>
          <p class="plan__what">Tu empresa completa en internet, con varias páginas y un diseño que refleja tu marca.</p>
          <p class="plan__price"><small>desde</small> Q4,500 <small>pago único</small></p>
          <ul>
            <li>Hasta 5 páginas: Inicio, Nosotros, Servicios, Galería y Contacto</li>
            <li>SEO técnico para aparecer en búsquedas</li>
            <li>Redes sociales, mapa y WhatsApp</li>
            <li>Opcional: asistente con IA</li>
          </ul>
          <p class="plan__time">⏱ Listo en 3 a 4 semanas</p>
          <a class="btn btn--ghost" href="#" data-wa="¡Hola KaFeIA! Me interesa el paquete Sitio web.">Quiero mi sitio web</a>
        </article>
        <article class="card card--featured plan plan--premium reveal" id="premium">
          <span class="plan__badge">★ La que enamora</span>
          <div class="card__icon">✨</div>
          <h2>Sitio Premium</h2>
          <p class="plan__what">Tu sitio no solo se ve: se vive. Tus clientes sienten tu marca desde el primer segundo.</p>
          <p class="plan__price"><small>desde</small> Q7,500 <small>pago único</small></p>
          <ul>
            <li>Todo lo del sitio web</li>
            <li>Experiencia a la medida: 3D, partículas o sonido ambiente</li>
            <li>Interacciones que venden: planes, configuradores, recorridos</li>
            <li>Mira ejemplos en el catálogo de demos</li>
          </ul>
          <p class="plan__time">⏱ Listo en 4 a 6 semanas</p>
          <a class="btn btn--primary" href="#" data-wa="¡Hola KaFeIA! Me interesa el paquete Sitio Premium.">Quiero mi sitio Premium</a>
        </article>
        <article class="card plan reveal" id="tienda">
          <div class="card__icon">🛒</div>
          <h2>Tienda en línea</h2>
          <p class="plan__what">Vende por internet las 24 horas: catálogo, carrito y pagos con tarjeta o pedido por WhatsApp.</p>
          <p class="plan__price"><small>desde</small> Q8,000 <small>pago único</small></p>
          <ul>
            <li>Todo lo del sitio web</li>
            <li>Catálogo con categorías y búsqueda</li>
            <li>Carrito, pagos en línea y pedidos por WhatsApp</li>
            <li>Panel para subir tus productos</li>
          </ul>
          <p class="plan__time">⏱ Lista en 5 a 8 semanas</p>
          <a class="btn btn--ghost" href="#" data-wa="¡Hola KaFeIA! Me interesa el paquete Tienda en línea.">Quiero mi tienda</a>
        </article>
      </div>
      <p class="container pricing-note reveal">Precios en quetzales. Dominio y hosting se cotizan aparte según tu proyecto. ¿Fuera de Guatemala? Te cotizamos en dólares.</p>
    </section>

    <section class="section section--alt cafe-juego" id="prepara">
      <div class="container">
        <div class="section-head center reveal">
          <span class="eyebrow">Juega y cotiza</span>
          <h2>Prepara tu sitio <span class="gradient-text">como un café</span></h2>
          <p>Elige la base, agrega ingredientes y mira cómo se llena tu taza. Con cada ingrediente de más, la casa te regala algo. Con dos ★ se desbloquea el Premium.</p>
        </div>
        <div class="cafe reveal" data-nivel="landing">
          <div class="cafe__taza">
            <div class="cafe__escena" aria-hidden="true">
              <span class="cafe__vapor"><i></i><i></i><i></i></span>
              <span class="cafe__estrella">★</span>
              <div class="cafe__vaso">
                <span class="cafe__liquido"></span>
                <span class="cafe__espuma"></span>
                <span class="cafe__caen"></span>
              </div>
              <span class="cafe__asa"></span>
              <span class="cafe__plato"></span>
            </div>
            <p class="cafe__nivel" aria-live="polite"><span class="cafe__nivel-nombre">Landing</span></p>
            <p class="cafe__mini" aria-hidden="true">Q2,500</p>
            <p class="cafe__pista" aria-hidden="true"></p>
            <p class="cafe__aroma"><span class="cafe__puntos" aria-hidden="true"><i></i><i></i></span> <span class="cafe__falta">Agrega 2 ingredientes ★ para el Premium</span></p>
          </div>
          <div class="cafe__menu">
            <h3 class="cafe__paso"><span>1</span> Elige tu base</h3>
            <div class="cafe__bases" role="radiogroup" aria-label="Base de tu sitio">
              <button class="cafe__base" type="button" role="radio" aria-checked="true" data-base="landing"><b>☕ Espresso</b><span>Landing · 1 página</span><small>Q2,500</small></button>
              <button class="cafe__base" type="button" role="radio" aria-checked="false" data-base="sitio"><b>☕ Americano</b><span>Sitio web · 5 páginas</span><small>Q4,500</small></button>
              <button class="cafe__base" type="button" role="radio" aria-checked="false" data-base="tienda"><b>☕ Doble carga</b><span>Tienda en línea</span><small>Q8,000</small></button>
            </div>
            <h3 class="cafe__paso"><span>2</span> Agrega ingredientes</h3>
            <p class="sr-only" id="estrella-nota">Ingrediente ★ Premium</p>
            <ul class="cafe__ingredientes">
              <li><button class="cafe__ing" type="button" aria-pressed="false" data-ing="ia"><span aria-hidden="true">🤖</span><b>Asistente con IA</b><small>+Q1,500</small></button></li>
              <li><button class="cafe__ing" type="button" aria-pressed="false" data-ing="reservas"><span aria-hidden="true">📅</span><b>Reservas o citas</b><small>+Q1,200</small></button></li>
              <li><button class="cafe__ing" type="button" aria-pressed="false" data-ing="idioma"><span aria-hidden="true">🌎</span><b>Segundo idioma</b><small>+Q800</small></button></li>
              <li><button class="cafe__ing" type="button" aria-pressed="false" data-ing="textos"><span aria-hidden="true">✍️</span><b>Textos por nosotros</b><small>+Q600</small></button></li>
              <li><button class="cafe__ing cafe__ing--estrella" type="button" aria-pressed="false" aria-describedby="estrella-nota" data-ing="particulas"><span aria-hidden="true">✨</span><b>Animación y partículas</b><small>+Q1,500</small></button></li>
              <li><button class="cafe__ing cafe__ing--estrella" type="button" aria-pressed="false" aria-describedby="estrella-nota" data-ing="sonido"><span aria-hidden="true">🎧</span><b>Sonido ambiente 3D</b><small>+Q1,000</small></button></li>
              <li><button class="cafe__ing cafe__ing--estrella" type="button" aria-pressed="false" aria-describedby="estrella-nota" data-ing="escena3d"><span aria-hidden="true">🧊</span><b>Escena en 3D</b><small>+Q2,500</small></button></li>
              <li><button class="cafe__ing cafe__ing--estrella" type="button" aria-pressed="false" aria-describedby="estrella-nota" data-ing="juego"><span aria-hidden="true">🎮</span><b>Experiencia interactiva</b><small>+Q2,000</small></button></li>
            </ul>
            <div class="regalos" aria-labelledby="regalos-titulo">
              <h3 class="regalos__titulo" id="regalos-titulo">🎁 Regalos de la casa</h3>
              <p class="regalos__siguiente" aria-live="polite"></p>
              <ol class="regalos__lista">
                <li class="regalo" data-desde="3"><span class="regalo__icono" aria-hidden="true">📍</span><b>Tu negocio en Google Maps</b><small>con 3 ingredientes</small></li>
                <li class="regalo" data-desde="4"><span class="regalo__icono" aria-hidden="true">💬</span><b>Chatbot de preguntas frecuentes</b><small>con 4 ingredientes</small></li>
                <li class="regalo" data-desde="5"><span class="regalo__icono" aria-hidden="true">📊</span><b>Estadísticas de tus visitas</b><small>con 5 ingredientes</small></li>
                <li class="regalo" data-desde="6"><span class="regalo__icono" aria-hidden="true">🎁</span><b>1 mes de cambios gratis</b><small>con 6 ingredientes</small></li>
              </ol>
            </div>
            <h3 class="cafe__paso"><span>3</span> ¿Un postre con tu café?</h3>
            <p class="cafe__postre-pregunta">A todos les gusta un buen café con un buen postre. Estos acompañan a tu sitio:</p>
            <ul class="cafe__ingredientes cafe__postres">
              <li><button class="cafe__ing cafe__ing--postre" type="button" aria-pressed="false" data-postre="mantenimiento"><span aria-hidden="true">🍰</span><b>Mantenimiento mensual</b><small>+Q300/mes</small></button></li>
              <li><button class="cafe__ing cafe__ing--postre" type="button" aria-pressed="false" data-postre="hosting"><span aria-hidden="true">🍪</span><b>Dominio y hosting, 1 año</b><small>+Q900</small></button></li>
              <li><button class="cafe__ing cafe__ing--postre" type="button" aria-pressed="false" data-postre="logo"><span aria-hidden="true">🧁</span><b>Diseño de logo</b><small>+Q800</small></button></li>
              <li><button class="cafe__ing cafe__ing--postre" type="button" aria-pressed="false" data-postre="redes"><span aria-hidden="true">🍫</span><b>Kit para redes sociales</b><small>+Q600</small></button></li>
            </ul>
            <div class="cafe__cuenta">
              <p class="cafe__total"><small>Tu taza</small> <b>Q2,500</b> <span class="cafe__mes"></span></p>
              <p class="cafe__resumen-regalos"></p>
              <p class="cafe__premio">★ ¡Premium desbloqueado! Tu sitio se va a sentir.</p>
              <button class="btn btn--primary cafe__pedir" type="button" data-cotizar>Pedir mi cotización</button>
              <a class="cafe__wa" href="#" data-open-assistant data-asistente="">o pregúntale primero al asistente</a>
              <p class="cafe__nota">Precio estimado en quetzales; la cotización exacta te la damos al conocer tu proyecto.</p>
            </div>
          </div>
        </div>
      </div>
    </section>

    <dialog class="cotizar" id="cotizar" aria-labelledby="cotizar-titulo">
      <button class="cotizar__cerrar" type="button" aria-label="Cerrar">×</button>
      <form class="form cotizar__form" novalidate>
        <span class="eyebrow">Tu cotización</span>
        <h2 id="cotizar-titulo">Te mandamos tu propuesta en menos de 24 horas</h2>
        <p class="cotizar__taza"></p>
        <div class="form-row">
          <div class="field"><label for="cot-nombre">Tu nombre</label><input id="cot-nombre" name="nombre" required autocomplete="name" maxlength="80" /></div>
          <div class="field"><label for="cot-negocio">Tu negocio</label><input id="cot-negocio" name="negocio" required autocomplete="organization" maxlength="80" /></div>
        </div>
        <div class="form-row">
          <div class="field"><label for="cot-tel">WhatsApp</label><input id="cot-tel" name="tel" type="tel" required autocomplete="tel" inputmode="tel" maxlength="20" placeholder="Ej. 5555 1234" /></div>
          <div class="field"><label for="cot-correo">Correo <small>(opcional)</small></label><input id="cot-correo" name="correo" type="email" autocomplete="email" maxlength="80" /></div>
        </div>
        <div class="field"><label for="cot-pais">País</label><input id="cot-pais" name="pais" autocomplete="country-name" maxlength="40" value="Guatemala" /></div>
        <div class="field"><label for="cot-nota">¿Algo que debamos saber? <small>(opcional)</small></label><textarea id="cot-nota" name="nota" maxlength="400" placeholder="Ej. ya tengo dominio, vendo a todo el país, lo necesito para marzo…"></textarea></div>
        <button class="btn btn--primary" type="submit">Enviar por WhatsApp</button>
        <p class="cotizar__ayuda">Se abre WhatsApp con tu pedido escrito. Solo tocas «enviar».</p>
        <p class="form-status" role="status"></p>
      </form>
      <div class="cotizar__listo" hidden>
        <p class="cotizar__check" aria-hidden="true">☕</p>
        <h2>¡Pedido listo!</h2>
        <p>En WhatsApp solo toca «enviar». Te respondemos con tu propuesta en PDF en menos de 24 horas.</p>
        <p><a class="cotizar__reabrir" href="#" target="_blank" rel="noopener">¿No se abrió WhatsApp? Tócalo aquí</a></p>
      </div>
    </dialog>

    <section class="section">
      <div class="container">
        <div class="section-head center reveal">
          <span class="eyebrow">Incluido en cada proyecto</span>
          <h2>Lo que siempre recibes</h2>
        </div>
        <div class="grid grid-3">
          <article class="card reveal"><div class="card__icon">⚡</div><h3>Velocidad</h3><p>Código limpio y ligero para que tu sitio cargue rápido, incluso con señal móvil.</p></article>
          <article class="card reveal"><div class="card__icon">🔎</div><h3>SEO técnico</h3><p>Estructura, etiquetas y rendimiento pensados para que Google entienda tu sitio.</p></article>
          <article class="card reveal"><div class="card__icon">📱</div><h3>100% responsive</h3><p>Se ve y funciona perfecto en celulares, tablets y computadoras.</p></article>
          <article class="card reveal"><div class="card__icon">🔒</div><h3>Seguridad</h3><p>Sin plugins vulnerables y con certificado SSL para proteger a tus visitantes.</p></article>
          <article class="card reveal"><div class="card__icon">🎨</div><h3>Diseño único</h3><p>Una imagen que es solo tuya, alineada con tu marca y tus clientes.</p></article>
          <article class="card reveal"><div class="card__icon">🤝</div><h3>Acompañamiento</h3><p>Te explicamos cómo funciona tu sitio y te apoyamos después del lanzamiento.</p></article>
        </div>
      </div>
    </section>

    <section class="section section--alt">
      <div class="container" style="max-width:820px">
        <div class="section-head center reveal">
          <span class="eyebrow">Preguntas frecuentes</span>
          <h2>Resolvemos tus dudas</h2>
        </div>
        <div class="faq reveal">
          <details><summary>¿Cuánto cuesta un sitio web?</summary><p>La landing page empieza en Q2,500, el sitio web de 5 páginas en Q4,500, el sitio Premium en Q7,500 y la tienda en línea en Q8,000. El precio final depende del contenido y las funciones extra; te enviamos la cotización exacta sin compromiso.</p></details>
          <details><summary>¿Cuál es la diferencia entre landing page y sitio web?</summary><p>La landing page es una sola página con un objetivo, por ejemplo captar clientes de un anuncio. El sitio web tiene varias páginas (inicio, nosotros, servicios, contacto) y presenta a tu empresa completa.</p></details>
          <details><summary>¿Qué tiene de especial el sitio Premium?</summary><p>Es una experiencia: el visitante toca, escucha y juega con tu marca (3D, partículas, sonido, configuradores). Todos nuestros niveles llevan el mismo cuidado; el Premium suma lo que hace que tu cliente no te olvide.</p></details>
          <details><summary>¿Cuánto tiempo tarda?</summary><p>Una landing page, de 1 a 2 semanas; un sitio web, de 3 a 4; una tienda en línea, de 5 a 8. Te damos fechas claras desde el inicio.</p></details>
          <details><summary>¿Trabajan con clientes fuera de Guatemala?</summary><p>¡Sí! Trabajamos de forma remota con clientes de Latinoamérica, Estados Unidos, Canadá y España.</p></details>
          <details><summary>¿Puedo renovar el sitio que ya tengo?</summary><p>Claro. Analizamos tu sitio actual y lo reconstruimos para que sea más rápido, moderno y fácil de encontrar.</p></details>
          <details><summary>¿Qué es el asistente con IA?</summary><p>Es un chat inteligente que responde preguntas de tus clientes y te los envía con su necesidad resumida. Puedes probar uno en la esquina inferior derecha de esta página.</p></details>
        </div>
      </div>
    </section>

""" + CTA_BAND + "  </main>\n"

CAPACITACION = """  <main id="main">
    <section class="page-hero">
      <div class="container">
        <span class="eyebrow">Capacitación en IA</span>
        <h1>Aprende a usar la IA <span class="gradient-text">a tu favor</span></h1>
        <p class="lead">Talleres prácticos y en español para personas y empresas que quieren ahorrar tiempo, trabajar mejor y vender más con inteligencia artificial. Sin tecnicismos.</p>
        <div class="btn-row" style="justify-content:center">
          <a class="btn btn--primary" href="#" data-open-assistant>✦ Quiero capacitarme</a>
        </div>
      </div>
    </section>

    <section class="section" style="padding-top:20px">
      <div class="container">
        <div class="section-head center reveal">
          <span class="eyebrow">Formatos</span>
          <h2>Elige cómo aprender</h2>
        </div>
        <div class="grid grid-3">
          <article class="card reveal">
            <div class="card__icon">👤</div>
            <h3>Personal</h3>
            <p>Sesiones uno a uno, adaptadas a tu trabajo y a tu ritmo.</p>
            <ul><li>Plan según tus objetivos</li><li>Ejercicios con tus tareas reales</li><li>En línea</li></ul>
          </article>
          <article class="card card--featured reveal">
            <div class="card__icon">🏢</div>
            <h3>Empresas y equipos</h3>
            <p>Talleres para que tu equipo use la IA en su día a día de forma segura y efectiva.</p>
            <ul><li>Casos de uso de tu industria</li><li>Buenas prácticas y privacidad</li><li>En línea o presencial en Guatemala</li></ul>
          </article>
          <article class="card reveal">
            <div class="card__icon">🚀</div>
            <h3>Emprendedores</h3>
            <p>Usa la IA para crear contenido, atender clientes y organizar tu negocio.</p>
            <ul><li>Herramientas gratuitas y de pago</li><li>Plantillas listas para usar</li><li>Grupos reducidos</li></ul>
          </article>
        </div>
      </div>
    </section>

    <section class="section section--alt">
      <div class="container">
        <div class="section-head center reveal">
          <span class="eyebrow">Temario base</span>
          <h2>Lo que vas a dominar</h2>
        </div>
        <div class="grid grid-4">
          <article class="card reveal"><h3>1. Fundamentos</h3><p>Qué es la IA, cómo funciona un modelo de lenguaje y qué puede (y no puede) hacer.</p></article>
          <article class="card reveal"><h3>2. Prompts efectivos</h3><p>Cómo pedirle a la IA exactamente lo que necesitas, con contexto y ejemplos.</p></article>
          <article class="card reveal"><h3>3. IA en tu trabajo</h3><p>Correos, documentos, análisis de datos y presentaciones en minutos.</p></article>
          <article class="card reveal"><h3>4. Automatiza</h3><p>Asistentes, conexiones con tus apps y tareas que se hacen solas.</p></article>
        </div>
      </div>
    </section>

""" + CTA_BAND + "  </main>\n"

PROYECTOS = """  <main id="main">
    <section class="page-hero">
      <div class="container">
        <span class="eyebrow">Proyectos</span>
        <h1>Así podría despertar <span class="gradient-text">tu próximo sitio</span></h1>
        <p class="lead">Demos que preparamos en KaFeIA para distintos tipos de negocio. Cada una con su propio diseño, su propio menú y su propia forma de moverse: ninguna sale de una plantilla.</p>
      </div>
    </section>

    <section class="section recien" style="padding-top:20px">
      <div class="container">
""" + demo_cards() + """      </div>
    </section>

    <section class="section section--alt">
      <div class="container center reveal">
        <span class="eyebrow">Código abierto</span>
        <h2>Conoce nuestro trabajo técnico</h2>
        <p class="lead">Revisa nuestros proyectos y experiencia en desarrollo de software, APIs y bases de datos.</p>
        <div class="btn-row"><a class="btn btn--ghost" href="%%GITHUB_URL%%" target="_blank" rel="noopener">Ver GitHub →</a><a class="btn btn--ghost" href="%%PORTAFOLIO_URL%%" target="_blank" rel="noopener">Conoce a %%FUNDADOR%% →</a></div>
      </div>
    </section>

""" + CTA_BAND + "  </main>\n"

CONTACTO = """  <main id="main">
    <section class="page-hero">
      <div class="container">
        <span class="eyebrow">Contacto</span>
        <h1>Hablemos de <span class="gradient-text">tu proyecto</span></h1>
        <p class="lead">Elige la forma que prefieras. Respondemos en menos de 24 horas.</p>
      </div>
    </section>

    <section class="section" style="padding-top:20px">
      <div class="container grid grid-2" style="align-items:start">
        <div class="grid contact-options">
          <a class="card reveal" href="#" data-open-assistant style="text-decoration:none">
            <div class="card__icon">✦</div>
            <div><h3 style="color:var(--text)">Asistente con IA <small class="chip" style="margin-left:6px">Recomendado</small></h3><p>Cuéntale tu proyecto y recibe una orientación inicial en minutos. Después te pasa con nosotros con todo resumido.</p></div>
          </a>
          <a class="card reveal" href="#" data-wa style="text-decoration:none">
            <div class="card__icon">💬</div>
            <div><h3 style="color:var(--text)">WhatsApp</h3><p>Escríbenos directamente y conversemos.</p></div>
          </a>
          <a class="card reveal" href="mailto:%%EMAIL%%" style="text-decoration:none">
            <div class="card__icon">✉️</div>
            <div><h3 style="color:var(--text)">Correo</h3><p>%%EMAIL%%</p></div>
          </a>
        </div>

        <form class="card form reveal" id="contact-form" novalidate>
          <h2 style="font-size:1.5rem">Envíanos un mensaje</h2>
          <div class="form-row">
            <div class="field"><label for="nombre">Nombre</label><input id="nombre" name="nombre" required autocomplete="name" /></div>
            <div class="field"><label for="email">Correo</label><input id="email" name="email" type="email" required autocomplete="email" /></div>
          </div>
          <div class="form-row">
            <div class="field"><label for="pais">País</label><input id="pais" name="pais" autocomplete="country-name" /></div>
            <div class="field">
              <label for="servicio">Servicio</label>
              <select id="servicio" name="servicio">
                <option>Landing page</option>
                <option>Sitio web</option>
                <option>Tienda en línea</option>
                <option>Renovar mi sitio actual</option>
                <option>Software para salones</option>
                <option>Software para clínicas</option>
                <option>Capacitación en IA</option>
                <option>Otro</option>
              </select>
            </div>
          </div>
          <div class="field"><label for="mensaje">Cuéntanos tu proyecto</label><textarea id="mensaje" name="mensaje" required></textarea></div>
          <input class="hp" type="text" name="empresa_web" tabindex="-1" autocomplete="off" aria-hidden="true" />
          <button class="btn btn--primary" type="submit">Enviar mensaje</button>
          <p class="form-status" role="status"></p>
        </form>
      </div>
    </section>
  </main>
"""

def software_page(eyebrow, h1a, h1b, lead, icon_hero, modulos, extra_title, extras, precio, precio_nota, wa):
    mods = "\n".join(
        f'          <article class="card reveal"><div class="card__icon">{i}</div><h3>{t}</h3><p>{d}</p></article>'
        for i, t, d in modulos
    )
    ext = "\n".join(f"            <li>{e}</li>" for e in extras)
    return f"""  <main id="main">
    <section class="page-hero">
      <div class="container">
        <span class="eyebrow">{eyebrow} · <span class="soon">Próximamente</span></span>
        <h1>{h1a} <span class="gradient-text">{h1b}</span></h1>
        <p class="lead">{lead}</p>
        <div class="btn-row" style="justify-content:center">
          <a class="btn btn--primary" href="#" data-wa="{wa}">Quiero ser de los primeros</a>
        </div>
      </div>
    </section>

    <section class="section" style="padding-top:20px">
      <div class="container">
        <div class="section-head center reveal">
          <span class="eyebrow">Tu marca, nuestro sistema</span>
          <h2>Se siente <span class="gradient-text">hecho para ti</span></h2>
          <p class="lead">Nos das tu logo, tus colores y tu eslogan, y el sistema aparece con tu imagen: en la pantalla de inicio de sesión, en el menú y en los mensajes a tus clientes.</p>
        </div>
        <div class="brand-steps reveal">
          <div class="brand-step"><span>🖼️</span><strong>Tu logo</strong></div>
          <div class="brand-step__arrow">+</div>
          <div class="brand-step"><span>🎨</span><strong>Tus colores</strong></div>
          <div class="brand-step__arrow">+</div>
          <div class="brand-step"><span>💬</span><strong>Tu eslogan</strong></div>
          <div class="brand-step__arrow">=</div>
          <div class="brand-step brand-step--result"><span>{icon_hero}</span><strong>Tu sistema</strong></div>
        </div>
      </div>
    </section>

    <section class="section section--alt">
      <div class="container">
        <div class="section-head center reveal">
          <span class="eyebrow">Módulos</span>
          <h2>Todo tu negocio <span class="gradient-text">en un solo lugar</span></h2>
        </div>
        <div class="grid grid-3">
{mods}
        </div>
      </div>
    </section>

    <section class="section">
      <div class="container grid grid-2" style="align-items:start">
        <article class="card reveal">
          <div class="card__icon">☁️</div>
          <h3>{extra_title}</h3>
          <ul>
{ext}
          </ul>
        </article>
        <article class="card card--featured plan reveal">
          <div class="card__icon">💳</div>
          <h3>Precio</h3>
          <p class="plan__price">{precio}</p>
          <p>{precio_nota}</p>
          <a class="btn btn--primary" href="#" data-wa="{wa}">Quiero una demostración</a>
        </article>
      </div>
    </section>

""" + CTA_BAND + "  </main>\n"


SALONES = software_page(
    "Software para salones", "Tu salón organizado,", "con tu propia marca",
    "Un sistema en línea para salones de belleza, barberías y spas: agenda, clientes, cobros y comisiones. Entras desde la computadora o el celular, con el logo y los colores de tu salón.",
    "💇",
    [
        ("📅", "Agenda y citas", "Citas por estilista y por servicio, sin choques de horario."),
        ("📲", "Recordatorios por WhatsApp", "Tus clientes reciben un aviso antes de su cita y faltan menos."),
        ("👥", "Clientes", "Historial de cada cliente: servicios, fechas y preferencias."),
        ("💵", "Caja y cobros", "Registra pagos y cierra el día sin cuadernos."),
        ("✂️", "Comisiones", "Calcula lo que le toca a cada estilista, automáticamente."),
        ("📊", "Reportes con IA", "Ventas, horas más ocupadas y clientes que dejaron de venir."),
    ],
    "En la nube, siempre disponible",
    [
        "Tus datos guardados en la nube con respaldo diario",
        "Entras desde cualquier computadora o celular",
        "Si se va el internet, sigues trabajando y se sincroniza al volver",
        "Usuarios con permisos: dueño, recepción y estilistas",
    ],
    "desde Q250 <small>al mes por sucursal</small>",
    "Precio especial para los primeros salones que se unan. Incluye actualizaciones y soporte.",
    "¡Hola KaFeIA! Me interesa el software para salones.",
)

CLINICAS = software_page(
    "Software para clínicas", "Tu clínica en orden,", "con tu propia marca",
    "Un sistema en línea para clínicas médicas, dentales y de estética: citas, pacientes y expediente clínico. Entras desde la computadora o el celular, con el logo y los colores de tu clínica.",
    "🩺",
    [
        ("📅", "Agenda médica", "Citas por médico y por consultorio, con confirmación del paciente."),
        ("📲", "Recordatorios por WhatsApp", "El paciente recibe un aviso antes de su cita y se reducen las ausencias."),
        ("📁", "Expediente clínico", "Antecedentes, consultas, diagnósticos y archivos de cada paciente."),
        ("💊", "Recetas", "Recetas con el membrete de tu clínica, listas para imprimir o enviar."),
        ("💵", "Cobros", "Registra pagos por consulta y cierra el día con su reporte."),
        ("📊", "Reportes con IA", "Pacientes atendidos, ingresos y tendencias para planificar."),
    ],
    "En la nube y con tus datos protegidos",
    [
        "Expedientes guardados en la nube con respaldo diario",
        "Acceso con usuario y contraseña, con permisos por rol",
        "Cada médico ve solo lo que le corresponde",
        "Entras desde cualquier computadora o celular",
    ],
    "A cotizar",
    "Depende del número de médicos y consultorios. Escríbenos y te preparamos una propuesta.",
    "¡Hola KaFeIA! Me interesa el software para clínicas.",
)

PAGES = [
    ("index.html", "KaFeIA | Código, café e IA para que tu marca despierte",
     "Páginas web y software a la medida que capturan la atención: tu marca cobra vida en internet y se diferencia. Sin plantillas, con IA. Desde Guatemala para todo el mundo hispanohablante.",
     INDEX, SCHEMA),
    ("servicios.html", "Páginas web: landing page, sitio web, Premium y tienda en línea | KaFeIA",
     "Paquetes de páginas web a la medida en Guatemala: landing page desde Q2,500, sitio web de 5 páginas desde Q4,500, sitio Premium desde Q7,500 y tienda en línea desde Q8,000. Arma el tuyo como un café.",
     SERVICIOS, ""),
    ("salones.html", "Software para salones de belleza | KaFeIA",
     "Sistema en línea para salones de belleza, barberías y spas: agenda, recordatorios por WhatsApp, clientes, cobros y comisiones, con la marca de tu salón.",
     SALONES, ""),
    ("clinicas.html", "Software para clínicas | KaFeIA",
     "Sistema en línea para clínicas: citas, recordatorios por WhatsApp, expediente clínico, recetas y cobros, con la marca de tu clínica.",
     CLINICAS, ""),
    ("capacitacion.html", "Capacitación en inteligencia artificial | KaFeIA",
     "Talleres prácticos de IA en español para personas, emprendedores y empresas. Aprende a usar la inteligencia artificial para trabajar mejor y vender más.",
     CAPACITACION, ""),
    ("proyectos.html", "Proyectos y demos | KaFeIA",
     "Demos de KaFeIA: un acuario en 3D, una clínica dental, una agencia de viajes con globo terráqueo y un recorrido turístico por Guatemala.",
     PROYECTOS, ""),
    ("contacto.html", "Contacto | KaFeIA",
     "Cuéntanos tu proyecto por nuestro asistente con IA, WhatsApp o correo. Respondemos en menos de 24 horas.",
     CONTACTO, ""),
]

if __name__ == "__main__":
    for file, title, desc, body, extra in PAGES:
        html = head(file, title, desc, extra) + header(file) + "\n\n" + body + "\n" + FOOTER
        for clave, valor in {"EMAIL": EMAIL, "GITHUB_URL": GITHUB_URL, "PORTAFOLIO_URL": PORTAFOLIO_URL, "FUNDADOR": FUNDADOR}.items():
            html = html.replace(f"%%{clave}%%", valor)
        (OUT / file).write_text(html, encoding="utf-8", newline="\n")
        print("OK", file)

    (OUT / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {SITE_URL}/sitemap.xml\n", encoding="utf-8")
    urls = "\n".join(
        f"  <url><loc>{SITE_URL}/{'' if f == 'index.html' else f}</loc></url>" for f, *_ in PAGES
    )
    (OUT / "sitemap.xml").write_text(
        f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{urls}\n</urlset>\n',
        encoding="utf-8",
    )
    print("OK robots.txt, sitemap.xml")
