# -*- coding: utf-8 -*-
"""Genera el sitio estático de Forza Legal.

Uso:  python build.py github   -> carpeta dist-github (para GitHub Pages; propuesta con noindex)
      python build.py artifact -> carpeta dist-artifact (vista previa en Claude)
      python build.py prod     -> carpeta dist-prod (versión final, indexable)
"""
import json, os, shutil, sys
from html import escape
from content import *

MODE = sys.argv[1] if len(sys.argv) > 1 else "github"  # artifact | github | prod | local
OUT = os.path.join(os.path.dirname(__file__), "..", f"dist-{MODE}")
SRC = os.path.dirname(__file__)
INDEXABLE = MODE == "prod"

ICONS = {
 "bank":'<path d="M3 10 12 4l9 6M5 10v8m4-8v8m6-8v8m4-8v8M3 20h18"/>',
 "doc":'<path d="M7 3h7l5 5v13H7zM14 3v5h5M10 13h6m-6 4h4"/>',
 "shield":'<path d="M12 3 5 6v6c0 4.5 3 7.5 7 9 4-1.5 7-4.5 7-9V6z"/><path d="m9 12 2 2 4-4"/>',
 "heart":'<path d="M12 20s-7-4.4-7-10a4 4 0 0 1 7-2.6A4 4 0 0 1 19 10c0 5.6-7 10-7 10z"/><path d="M9 11h6m-3-3v6"/>',
 "cart":'<path d="M3 4h2l2.4 11h10.2L20 8H6.2"/><circle cx="9" cy="19" r="1.4"/><circle cx="17" cy="19" r="1.4"/>',
 "lock":'<rect x="5" y="10" width="14" height="10" rx="2"/><path d="M8 10V7a4 4 0 0 1 8 0v3"/>',
 "users":'<circle cx="9" cy="8" r="3"/><path d="M3 20c0-3.3 2.7-6 6-6s6 2.7 6 6"/><path d="M16 5a3 3 0 0 1 0 6m2 3c2 .7 3 2.8 3 6"/>',
 "phone":'<path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2z"/>',
 "mail":'<rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/>',
 "pin":'<path d="M12 21s-7-6.2-7-11a7 7 0 0 1 14 0c0 4.8-7 11-7 11z"/><circle cx="12" cy="10" r="2.5"/>',
 "ig":'<rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.5" cy="6.5" r="1"/>',
 "clock":'<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
}
def icon(n): return f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ICONS[n]}</svg>'

WA_SVG = '<svg viewBox="0 0 32 32" fill="currentColor" aria-hidden="true"><path d="M16 3a13 13 0 0 0-11.2 19.6L3 29l6.6-1.7A13 13 0 1 0 16 3zm0 23.7c-2 0-4-.6-5.7-1.6l-.4-.2-3.9 1 1-3.8-.3-.4A10.7 10.7 0 1 1 16 26.7zm5.9-8c-.3-.2-1.9-1-2.2-1s-.5-.2-.7.2-.8 1-1 1.2-.4.2-.7 0a8.8 8.8 0 0 1-4.4-3.8c-.3-.6.3-.5.9-1.7.1-.2 0-.4 0-.6l-1-2.4c-.3-.6-.5-.5-.7-.5h-.6a1.2 1.2 0 0 0-.9.4 3.7 3.7 0 0 0-1.1 2.7 6.4 6.4 0 0 0 1.3 3.4 14.7 14.7 0 0 0 5.7 5c2.1.9 2.9 1 4 .8a3.4 3.4 0 0 0 2.2-1.6 2.8 2.8 0 0 0 .2-1.6c-.1-.2-.3-.3-.7-.5z"/></svg>'

MARK = ('<svg class="mark" viewBox="0 0 40 40" aria-hidden="true"><rect width="40" height="40" rx="10" fill="#39250E"/>'
        '<path d="M11 33V17a9 9 0 0 1 18 0v16" fill="none" stroke="#F4EFE9" stroke-width="2.6"/>'
        '<path d="M20 33V10.5l9 6.5v16z" fill="#BD9C77"/></svg>')

def wa_link(text="Hola Gabriela, quiero agendar una primera sesión."):
    from urllib.parse import quote
    return f"https://wa.me/{WA_NUM}?text={quote(text)}"

def rel(depth): return "../" * depth

def photo_src(depth):
    """Vista previa: recorte local de la foto. GitHub/producción: la foto original de su sitio."""
    return rel(depth) + "assets/abogada.jpg" if MODE in ("artifact", "local") else PHOTO

def href(slug, depth, anchor=""):
    """Enlace interno. En GitHub/prod usa URLs limpias; en la vista previa apunta a index.html."""
    base = rel(depth) + (f"{slug}/" if slug else "")
    if MODE == "artifact": base += "index.html"
    elif not base: base = "./"
    return base + anchor

def canon(slug): return f"{SITE}/{slug + '/' if slug else ''}"

def head(title, desc, slug, depth, schema, og_type="website"):
    robots = "index, follow" if INDEXABLE else "noindex, nofollow"
    extra = ""
    if MODE == "artifact":
        extra = f'\n<meta name="claude:search" content="{escape("Propuesta de sitio web para un estudio jurídico de una abogada en Santiago de Chile: portada, páginas por servicio (fraude bancario, licencias médicas rechazadas, sumarios administrativos), blog y contacto por WhatsApp. Diseño en tonos café y arena con tipografía serif. Maqueta navegable de un sitio de abogados.")}">'
    lds = "\n".join(f'<script type="application/ld+json">{json.dumps(s, ensure_ascii=False)}</script>' for s in schema)
    return f"""<!DOCTYPE html>
<html lang="es-CL">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{escape(title)}</title>{extra}
<meta name="description" content="{escape(desc)}">
<!-- Propuesta: noindex para que Google no indexe la maqueta. La versión final (build.py prod) queda indexable. -->
<meta name="robots" content="{robots}">
<link rel="canonical" href="{canon(slug)}">
<meta property="og:type" content="{og_type}">
<meta property="og:locale" content="es_CL">
<meta property="og:site_name" content="Forza Legal">
<meta property="og:title" content="{escape(title)}">
<meta property="og:description" content="{escape(desc)}">
<meta property="og:url" content="{canon(slug)}">
<meta property="og:image" content="{SITE}/og-forza-legal.jpg">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#39250E">
<link rel="icon" href="{rel(depth)}favicon.svg" type="image/svg+xml">
<link rel="preload" href="{rel(depth)}assets/fonts/libre-baskerville-latin-700-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{rel(depth)}assets/site.css">
{lds}
<!-- Google Analytics 4: reemplazar G-XXXXXXX por el ID real y descomentar.
<script async src="https://www.googletagmanager.com/gtag/js?id=G-XXXXXXX"></script>
<script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments)}}gtag('js',new Date());gtag('config','G-XXXXXXX');</script>
-->
</head>
<body>
<a class="skip" href="#main">Saltar al contenido</a>
"""

def header(depth):
    links = [
        ("Servicios", href("", depth, "#servicios")),
        ("Licencias médicas", href("licencia-medica-rechazada", depth)),
        ("Sobre mí", href("", depth, "#sobre-mi")),
        ("Blog", href("blog", depth)),
        ("Contacto", href("", depth, "#contacto")),
    ]
    nav = "".join(f'<a href="{u}">{t}</a>' for t, u in links)
    nav += f'<a class="btn btn-acc" data-wa href="{wa_link()}">Agendar sesión</a>'
    return f"""<header class="top"><div class="wrap">
<a class="logo" href="{href('', depth)}" aria-label="Forza Legal, inicio">{MARK}<b>Forza Legal</b><span>Gabriela Muñoz Nieto<br>Abogada</span></a>
<nav class="nav" aria-label="Principal">{nav}</nav>
<details class="menu"><summary aria-label="Abrir menú">Menú</summary><nav class="nav" aria-label="Móvil">{nav}</nav></details>
</div></header>
<main id="main">
"""

def footer(depth):
    svc = "".join(f'<li><a href="{href(s["slug"], depth)}">{s["name"]}</a></li>' for s in SERVICES)
    return f"""</main>
<section class="cta"><div class="wrap">
<h2>¿Tienes dudas sobre tu caso? Conversemos.</h2>
<a class="btn" data-wa href="{wa_link()}">{WA_SVG.replace('<svg','<svg width="22" height="22"')} Escríbeme por WhatsApp</a>
</div></section>
<footer><div class="wrap">
<div class="grid">
<div><a class="logo" href="{href('', depth)}">{MARK}<b style="color:#F4EFE9">Forza Legal</b></a>
<p style="margin-top:14px">Estudio jurídico de Gabriela Muñoz Nieto. Defensa frente a bancos, servicios públicos y empresas, con estrategia clara y acompañamiento directo.</p></div>
<div><h3>Servicios</h3><ul>{svc}</ul></div>
<div><h3>Recursos</h3><ul><li><a href="{href('blog', depth)}">Blog</a></li><li><a href="{href('', depth, '#preguntas')}">Preguntas frecuentes</a></li><li><a href="{href('politica-de-privacidad', depth)}">Política de privacidad</a></li></ul></div>
<div><h3>Contacto</h3><ul>
<li><a data-wa href="{wa_link()}">WhatsApp {PHONE_TXT}</a></li>
<li><a href="mailto:{EMAIL}">{EMAIL}</a></li>
<li><a href="{IG}">Instagram @forzalegal</a></li>
<li>Santiago · atención online en todo Chile</li>
<li>Lunes a viernes, 9:00 a 19:00</li></ul></div>
</div>
<div class="legal"><span>© 2026 Forza Legal · Gabriela Muñoz Nieto, abogada</span><span>La información de este sitio es general y no reemplaza una asesoría para tu caso.</span></div>
</div></footer>
<a class="float" data-wa href="{wa_link()}" aria-label="Escribir por WhatsApp">{WA_SVG}</a>
<script src="{rel(depth)}assets/site.js"></script>
"""

HOT = """<script type="module">const h=self.claude?.hot,$=i=>document.getElementById(i),v=e=>/checkbox|radio/.test(e.type)?e.checked:e.value,was={},t={},L=new Promise(r=>addEventListener('DOMContentLoaded',r)).then(()=>document.querySelectorAll('input,textarea,select').forEach(e=>{if(/^[cr]|-o/.test(e.type)||!/[^a-z](file|select-m.*|pass(wd|words?|code|phrase|port)?|pwd|[a-z]*(secret|token)|(api|private)[\\W_]*keys?|cc(n.*)?|(credit|debit)?card(n.*)?|cv[vc]|security[\\W_]*(code|num.*)|ssn|iban|pin(code)?|t?otp|(account|routing)[\\W_]*n(um(ber)?|o)|one-time)[^a-z]/i.test(['',e.type,e.id,e.name,e.autocomplete,e.ariaLabel,e.placeholder,e.labels?.[0]?.textContent,''].join().replace(/[A-Z]+/g,c=>' '+c)))was[e.id]=v(e)}));let n=0;for(const x of['keydown','pointerdown'])addEventListener(x,e=>e.isTrusted&&(n=0),true);addEventListener('input',e=>{t[e.target.id]=1;h?.snapshot(()=>({_:Object.keys(t).filter(i=>i in was&&$(i)).map(i=>[i,was[i],v($(i))]),n:n+1}))},true);h?.ready(async d=>{await L;if((n=d.n|0)<9)d._?.forEach(([i,a,b])=>{const e=$(i),c=e&&v(e);if(e&&was[i]===a&&c!==b)if(b===!!b)e.click();else if(e.value=b,e.value!==b)e.value=c;else for(const x of['input','change'])e.dispatchEvent(new Event(x,{bubbles:true}))})})</script>"""

def close(with_form=False):
    return (HOT if (with_form and MODE == "artifact") else "") + "\n</body>\n</html>\n"

# ---------- Datos estructurados ----------
ORG = {
  "@context":"https://schema.org","@type":"LegalService","@id":f"{SITE}/#estudio",
  "name":"Forza Legal","url":f"{SITE}/","telephone":"+56989640359","email":EMAIL,
  "image":PHOTO,"priceRange":"$$",
  "address":{"@type":"PostalAddress","addressLocality":"Santiago","addressRegion":"Región Metropolitana","addressCountry":"CL"},
  "areaServed":{"@type":"Country","name":"Chile"},
  "openingHoursSpecification":[{"@type":"OpeningHoursSpecification","dayOfWeek":["Monday","Tuesday","Wednesday","Thursday","Friday"],"opens":"09:00","closes":"19:00"}],
  "sameAs":[IG],
  "founder":{"@id":f"{SITE}/#gabriela"},
  "knowsAbout":[s["name"] for s in SERVICES],
}
PERSON = {
  "@context":"https://schema.org","@type":"Person","@id":f"{SITE}/#gabriela",
  "name":"Gabriela Muñoz Nieto","jobTitle":"Abogada","image":PHOTO,"worksFor":{"@id":f"{SITE}/#estudio"},
  "alumniOf":[{"@type":"CollegeOrUniversity","name":"Universidad de Salamanca"},{"@type":"CollegeOrUniversity","name":"Universidad de los Andes"}],
}
def crumbs_ld(items):
    return {"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[
        {"@type":"ListItem","position":i+1,"name":n,"item":u} for i,(n,u) in enumerate(items)]}
def faq_ld(faqs):
    return {"@context":"https://schema.org","@type":"FAQPage","mainEntity":[
        {"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in faqs]}

def proof_html(s):
    if not s.get("proof"): return ""
    items = "".join(f'<li><a href="{u}" rel="noopener">{escape(t)}</a></li>' for t,u in s["proof"])
    return f'<div class="proof"><h3>Lo que están resolviendo los tribunales</h3><ul>{items}</ul></div>'

def faq_html(faqs):
    return "".join(f"<details><summary>{escape(q)}</summary><p>{escape(a)}</p></details>" for q,a in faqs)

DOOR_SVG = """<svg viewBox="0 0 400 500" aria-hidden="true">
<defs><linearGradient id="lt" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#BD9C77" stop-opacity=".6"/><stop offset="1" stop-color="#BD9C77" stop-opacity="0"/></linearGradient></defs>
<path d="M48 500V190a152 152 0 0 1 304 0v310" fill="none" stroke="#BD9C77" stroke-opacity=".4" stroke-width="2"/>
<path d="M352 500 400 470V210l-48-20z" fill="#2a1a08"/>
<path d="M352 190 400 210v260l-48 30z" fill="url(#lt)"/>
</svg>"""

# ---------- Páginas ----------
def page_home():
    d = 0
    schema = [ORG, PERSON, {"@context":"https://schema.org","@type":"WebSite","name":"Forza Legal","url":f"{SITE}/","inLanguage":"es-CL"}, faq_ld(HOME_FAQS)]
    h = head("Abogada en Santiago · Fraude bancario, sumarios y licencias médicas | Forza Legal",
             "Gabriela Muñoz Nieto, abogada. Defensa en fraudes bancarios, sumarios administrativos, Ley Karin y licencias médicas rechazadas. Primera sesión online o presencial. Respuesta en 24 h hábiles.",
             "", d, schema)
    cards = ""
    for s in SERVICES:
        cls = "card new" if s.get("new") else "card"
        tag = '<span class="tag">Nuevo servicio</span>' if s.get("new") else ""
        cards += f'<a class="{cls}" href="{href(s["slug"], d)}">{tag}<div class="ico">{icon(s["icon"])}</div><h3>{s["name"]}</h3><p>{s["card"]}</p><span class="more">Ver más →</span></a>'
    reasons = "".join(f'<div class="card"><h3>{t}</h3><p>{p}</p></div>' for t,p in REASONS)
    steps = "".join(f"<li><h3>{t}</h3><p>{p}</p></li>" for t,p in STEPS)
    tests = "".join(f'<div class="tcard"><div class="area">{a}</div><div class="who">{n}</div><div style="font-size:14px;color:var(--mute)">{r}</div><p class="ph">Aquí va el testimonio de {n}, copiado tal cual del sitio actual.</p></div>' for n,r,a in TESTIMONIALS)
    opts = "".join(f"<option>{s['name']}</option>" for s in SERVICES) + "<option>Contratación pública</option><option>Otro</option>"
    body = header(d) + f"""
<section class="hero"><div class="wrap">
<div>
<p class="kicker">Abogada en Santiago · atención online en todo Chile</p>
<h1>El sistema te cerró la puerta. <em>Yo sé cómo abrirla.</em></h1>
<p class="lead">Defiendo a personas frente a bancos, servicios públicos y empresas: fraudes bancarios, sumarios administrativos, licencias médicas rechazadas y derechos del consumidor. Estrategia clara, lenguaje simple y acompañamiento en cada etapa.</p>
<div class="btns"><a class="btn btn-acc" data-wa href="{wa_link()}">Agenda tu primera sesión</a><a class="btn btn-ghost" href="#servicios">Ver servicios</a></div>
<div class="facts"><div><b>+10</b><span>años litigando</span></div><div><b>8</b><span>años en el sector público</span></div><div><b>24 h</b><span>hábiles para responderte</span></div></div>
</div>
<figure class="door" style="margin:0">{DOOR_SVG}
<div class="photo"><div class="mono">GM</div><img src="{photo_src(d)}" alt="Gabriela Muñoz Nieto, abogada fundadora de Forza Legal" width="600" height="750" onerror="this.remove()"></div>
<figcaption><b>Gabriela Muñoz Nieto</b>Abogada fundadora · docente universitaria</figcaption>
</figure>
</div></section>

<section class="band" id="servicios"><div class="wrap">
<div class="head"><p class="kicker">Servicios</p><h2>¿En qué te puedo ayudar?</h2><p class="lead">Cada área tiene su propia página con plazos, preguntas frecuentes y qué hacer primero.</p></div>
<div class="grid gsvc">{cards}</div>
</div></section>

<section class="band wine"><div class="wrap">
<div class="head"><p class="kicker">Licencias médicas</p><h2>Te rechazaron la licencia y te descontaron el sueldo. Esa no siempre es la última palabra.</h2>
<p class="lead">El rechazo se puede reclamar, pero los plazos son cortos. El camino depende de tu sistema de salud:</p></div>
<div class="routes">
<div class="route"><h3>Si eres de Fonasa</h3><ol><li>Reposición ante la COMPIN.</li><li>Si la vuelve a rechazar, apelación ante la SUSESO.</li></ol></div>
<div class="route"><h3>Si eres de Isapre</h3><ol><li>Reclamo ante la COMPIN dentro de 15 días hábiles.</li><li>Reposición ante la COMPIN.</li><li>Apelación ante la SUSESO.</li></ol></div>
<div class="route"><h3>Si eres funcionario público</h3><ol><li>Revisamos el efecto del rechazo en tu cargo.</li><li>Te defendemos si hay sumario o declaración de salud incompatible.</li></ol></div>
</div>
<div class="btns"><a class="btn btn-acc" href="{href('licencia-medica-rechazada', d)}">Cómo reclamar tu licencia</a><a class="btn btn-ghost" data-wa href="{wa_link('Hola Gabriela, me rechazaron una licencia médica y quiero revisar mi caso.')}">Escríbeme por WhatsApp</a></div>
</div></section>

<section class="band" id="sobre-mi"><div class="wrap about">
<div><p class="kicker">Sobre mí</p><h2>Conozco el sistema por dentro</h2>
<p class="quote">“La primera sesión es para que sepas exactamente cuál es el escenario jurídico en el que estás.”</p></div>
<div><p>Soy Gabriela Muñoz Nieto, abogada fundadora de Forza Legal. Trabajé más de 8 años en el sector público mientras litigaba causas de consumidor y fraude bancario. Esa doble mirada, desde la institución y desde la persona afectada, es la que pongo al servicio de cada caso.</p>
<p>Combino la práctica con la academia: soy docente universitaria y me mantengo en formación permanente.</p>
<ul class="creds">
<li>Magíster en Política Criminal, Universidad de Salamanca</li>
<li>Magíster en Derecho Administrativo (en curso), Universidad de los Andes</li>
<li>Diplomados de especialización</li>
<li>Docente universitaria</li>
</ul></div>
</div></section>

<section class="band soft"><div class="wrap">
<div class="head"><p class="kicker">Por qué elegirme</p><h2>Un estudio pequeño, con atención directa</h2></div>
<div class="grid g3">{reasons}</div>
</div></section>

<section class="band" id="proceso"><div class="wrap">
<div class="head"><p class="kicker">Cómo trabajo</p><h2>De tu primer mensaje a la defensa, en 5 pasos</h2></div>
<ol class="steps">{steps}</ol>
</div></section>

<section class="band soft" id="testimonios"><div class="wrap">
<div class="head"><p class="kicker">Testimonios</p><h2>Lo que dicen mis clientes</h2></div>
<div class="grid g3">{tests}</div>
<p class="note">Maqueta: los textos de los testimonios se copian del sitio actual. Ideal sumar reseñas de Google.</p>
</div></section>

<section class="band" id="blog"><div class="wrap">
<div class="head"><p class="kicker">Blog</p><h2>Guías claras para problemas legales reales</h2><p class="lead">Qué hacer, en qué plazo y ante quién. Un artículo nuevo cada dos semanas.</p></div>
<div class="grid g2">{post_cards(d, POSTS[2:6])}</div>
<div class="btns"><a class="btn btn-ghost" href="{href('blog', d)}">Ver todos los artículos</a></div>
</div></section>

<section class="band soft" id="preguntas"><div class="wrap" style="max-width:860px">
<div class="head"><p class="kicker">Preguntas frecuentes</p><h2>Antes de escribirme</h2></div>
<div class="faq">{faq_html(HOME_FAQS)}</div>
</div></section>

<section class="band soft" id="contacto"><div class="wrap contact">
<div><p class="kicker">Contacto</p><h2>Cuéntame tu caso</h2>
<p class="lead">Respondo en un máximo de 24 horas hábiles. Todo lo que me cuentes es confidencial.</p>
<ul class="clist">
<li>{icon('phone')}<span><b>WhatsApp</b><br><a data-wa href="{wa_link()}">{PHONE_TXT}</a></span></li>
<li>{icon('mail')}<span><b>Correo</b><br><a href="mailto:{EMAIL}">{EMAIL}</a></span></li>
<li>{icon('ig')}<span><b>Instagram</b><br><a href="{IG}">@forzalegal</a></span></li>
<li>{icon('pin')}<span><b>Dónde atiendo</b><br>Santiago, presencial · online en todo Chile</span></li>
<li>{icon('clock')}<span><b>Horario</b><br>Lunes a viernes, 9:00 a 19:00</span></li>
</ul>
<p class="note">Maqueta: el correo y el horario son sugeridos, hay que confirmarlos.</p></div>
<div class="card">
<form id="caso" novalidate>
<div class="two"><label for="nombre">Nombre completo<input id="nombre" name="nombre" autocomplete="name" required></label>
<label for="telefono">Teléfono<input id="telefono" name="telefono" type="tel" autocomplete="tel" required></label></div>
<label for="email">Correo<input id="email" name="email" type="email" autocomplete="email"></label>
<label for="area">Área<select id="area" name="area">{opts}</select></label>
<label for="mensaje">Cuéntame brevemente qué pasó<textarea id="mensaje" name="mensaje" required></textarea></label>
<button class="btn btn-wa" type="submit">{WA_SVG.replace('<svg','<svg width="22" height="22"')} Enviar por WhatsApp</button>
<p class="note" style="margin:0">Tu consulta se abre en WhatsApp con el mensaje listo. Al enviarla aceptas la <a href="{href('politica-de-privacidad', d)}">política de privacidad</a>.</p>
</form>
<div class="sent" id="sent" role="status"><b>Tu mensaje está listo.</b><p>Si WhatsApp no se abrió solo, tócalo aquí:</p><a class="btn btn-wa" id="sentlink" href="#">Abrir WhatsApp</a></div>
</div>
</div></section>
""" + footer(d)
    return h + body + close(True)

def post_cards(d, posts=None):
    posts = POSTS if posts is None else posts
    return "".join(f'<a class="card" href="{href("blog/"+p["slug"], d)}"><span class="tag">{next(s["name"] for s in SERVICES if s["slug"]==p["service"])}</span><h3>{p["title"]}</h3><p>{p["desc"]}</p><span class="more">Leer · {p["read"]} →</span></a>' for p in posts)

def page_service(s):
    d = 1
    url = canon(s["slug"])
    schema = [
      {"@context":"https://schema.org","@type":"Service","name":s["name"],"description":s["desc"],"provider":{"@id":f"{SITE}/#estudio"},"areaServed":{"@type":"Country","name":"Chile"},"url":url},
      crumbs_ld([("Inicio", f"{SITE}/"), (s["name"], url)]),
      faq_ld(s["faqs"]), ORG,
    ]
    h = head(s["title"], s["desc"], s["slug"], d, schema)
    sit = "".join(f"<li>{x}</li>" for x in s["situations"])
    how = "".join(f"<li><h3>{t}</h3><p>{p}</p></li>" for t,p in s["how"])
    rel_posts = [p for p in POSTS if p["service"] == s["slug"]]
    blog = ""
    if rel_posts:
        blog = '<h2>Para leer</h2><ul>' + "".join(f'<li><a href="{href("blog/"+p["slug"], d)}">{p["title"]}</a></li>' for p in rel_posts) + '</ul>'
    others = "".join(f'<li><a href="{href(o["slug"], d)}">{o["name"]}</a></li>' for o in SERVICES if o is not s)
    wa = wa_link(f"Hola Gabriela, quiero consultar por un caso de {s['name'].lower()}.")
    body = header(d) + f"""
<section class="phero"><div class="wrap">
<nav class="crumbs" aria-label="Ruta"><a href="{href('', d)}">Inicio</a> / {s['name']}</nav>
<h1>{s['h1']}</h1>
<p class="lead">{s['intro']}</p>
<div class="btns"><a class="btn btn-acc" data-wa href="{wa}">Agenda tu primera sesión</a><a class="btn btn-ghost" href="#plazos">Ver plazos</a></div>
</div></section>
<section class="band"><div class="wrap cols">
<article class="prose">
<h2>¿Te pasó alguna de estas situaciones?</h2>
<ul>{sit}</ul>
<div class="deadline" id="plazos"><p>{s['deadline']}</p></div>
{proof_html(s)}
<h2>Cómo te ayudo</h2>
<ol class="steps" style="grid-template-columns:repeat(auto-fit,minmax(min(100%,220px),1fr))">{how}</ol>
<h2 id="preguntas">Preguntas frecuentes</h2>
<div class="faq">{faq_html(s['faqs'])}</div>
{blog}
</article>
<aside class="aside">
<h3>Revisemos tu caso</h3>
<p style="color:var(--mute);font-size:15.5px">Primera sesión de una hora, online o presencial. Sales con un diagnóstico y una propuesta de honorarios por escrito.</p>
<a class="btn btn-wa" data-wa href="{wa}">{WA_SVG.replace('<svg','<svg width="20" height="20"')} WhatsApp</a>
<a class="btn btn-ghost" href="{href('', d, '#contacto')}">Formulario de contacto</a>
<h3 style="margin-top:26px;font-size:17px">Otros servicios</h3>
<ul style="padding-left:18px;font-size:15.5px;margin:0">{others}</ul>
</aside>
</div></section>
""" + footer(d)
    return h + body + close()

def page_blog_index():
    d = 1
    schema = [{"@context":"https://schema.org","@type":"Blog","name":"Blog Forza Legal","url":canon("blog")}, crumbs_ld([("Inicio", f"{SITE}/"), ("Blog", canon("blog"))])]
    h = head("Blog: fraude bancario, licencias médicas y sumarios | Forza Legal",
             "Guías prácticas y comentarios de fallos recientes sobre fraude bancario, licencias médicas rechazadas, sumarios administrativos y derechos del consumidor.",
             "blog", d, schema)
    cards = "".join(f'<a class="card" href="{href("blog/"+p["slug"], d)}"><span class="tag">{next(s["name"] for s in SERVICES if s["slug"]==p["service"])}</span><h3>{p["title"]}</h3><p>{p["desc"]}</p><span class="more">Leer · {p["read"]} →</span></a>' for p in POSTS)
    body = header(d) + f"""
<section class="phero"><div class="wrap">
<nav class="crumbs" aria-label="Ruta"><a href="{href('', d)}">Inicio</a> / Blog</nav>
<h1>Guías claras para problemas legales reales</h1>
<p class="lead">Qué hacer, en qué plazo y ante quién. Escrito para que lo entienda cualquier persona.</p>
</div></section>
<section class="band"><div class="wrap"><div class="grid g2">{cards}</div>
<p class="note">Propuesta: publicar 2 artículos al mes, cada uno enlazado a su página de servicio.</p></div></section>
""" + footer(d)
    return h + body + close()

def page_post(p):
    d = 2
    slug = "blog/" + p["slug"]
    svc = next(s for s in SERVICES if s["slug"] == p["service"])
    schema = [
      {"@context":"https://schema.org","@type":"Article","headline":p["title"],"description":p["desc"],"datePublished":p["date"],"dateModified":p["date"],"inLanguage":"es-CL",
       "author":{"@type":"Person","@id":f"{SITE}/#gabriela","name":"Gabriela Muñoz Nieto"},"publisher":{"@id":f"{SITE}/#estudio"},"mainEntityOfPage":canon(slug)},
      faq_ld(p["faqs"]),
      crumbs_ld([("Inicio", f"{SITE}/"), ("Blog", canon("blog")), (p["title"], canon(slug))]),
    ]
    h = head(p["seo"] + " | Forza Legal", p["desc"], slug, d, schema, "article")
    toc = "".join(f'<li><a href="#{i}">{escape(t)}</a></li>' for i,t,_ in p["sections"])
    secs = "".join(f'<h2 id="{i}">{escape(t)}</h2>{body}' for i,t,body in p["sections"])
    srcs = "".join(f'<li><a href="{u}" rel="noopener">{escape(t)}</a></li>' for t,u in p["sources"])
    others = sorted([o for o in POSTS if o is not p], key=lambda o: o["service"] != p["service"])[:4]
    more = "".join(f'<li><a href="{href("blog/"+o["slug"], d)}">{o["title"]}</a></li>' for o in others)
    wa = wa_link(p["wa"])
    body = header(d) + f"""
<section class="phero"><div class="wrap">
<nav class="crumbs" aria-label="Ruta"><a href="{href('', d)}">Inicio</a> / <a href="{href('blog', d)}">Blog</a></nav>
<h1>{p['title']}</h1>
<p class="lead">{p['desc']}</p>
<p class="post-meta">Gabriela Muñoz Nieto, abogada · {p['date_txt']} · {p['read']} de lectura</p>
</div></section>
<section class="band"><div class="wrap cols">
<article class="article">
<nav class="toc" aria-label="En este artículo"><b>En este artículo</b><ol>{toc}</ol></nav>
{secs}
<h2 id="preguntas">Preguntas frecuentes</h2>
<div class="faq">{faq_html(p['faqs'])}</div>
<div class="deadline"><p><b>¿Te está pasando ahora?</b> Revisamos tu caso en una primera sesión y te digo qué opciones tienes antes de que venzan los plazos.</p>
<div class="btns" style="margin-top:14px"><a class="btn btn-wa" data-wa href="{wa}">{WA_SVG.replace('<svg','<svg width="20" height="20"')} Escríbeme por WhatsApp</a></div></div>
<h2>Fuentes</h2><ul class="src">{srcs}</ul>
<h2>Más artículos</h2><ul>{more}</ul>
<p class="disclaimer">Este artículo es información general y no reemplaza una asesoría para tu caso. Los plazos pueden variar según la fecha de los hechos y la normativa vigente.</p>
</article>
<aside class="aside">
<h3>¿Te está pasando?</h3>
<p style="color:var(--mute);font-size:15.5px">Revisamos tu caso en una primera sesión y te digo qué opciones tienes.</p>
<a class="btn btn-acc" href="{href(svc['slug'], d)}">{svc['name']}</a>
<a class="btn btn-wa" data-wa href="{wa}">{WA_SVG.replace('<svg','<svg width="20" height="20"')} WhatsApp</a>
</aside>
</div></section>
""" + footer(d)
    return h + body + close()

def page_privacy():
    d = 1
    h = head("Política de privacidad | Forza Legal", "Cómo Forza Legal trata los datos personales que recibe por su sitio web, formulario y WhatsApp.", "politica-de-privacidad", d, [ORG])
    body = header(d) + f"""
<section class="phero"><div class="wrap"><nav class="crumbs"><a href="{href('', d)}">Inicio</a> / Privacidad</nav><h1>Política de privacidad</h1></div></section>
<section class="band"><div class="wrap article">
<p class="note">Borrador para revisión de Gabriela.</p>
<h2>Responsable</h2><p>Gabriela Muñoz Nieto, abogada (Forza Legal), con domicilio en Santiago de Chile. Contacto: {EMAIL}.</p>
<h2>Qué datos recibo</h2><p>Los que tú entregas por el formulario, WhatsApp, correo o Instagram: nombre, teléfono, correo y la descripción de tu consulta.</p>
<h2>Para qué los uso</h2><p>Solo para responder tu consulta, agendar la primera sesión y, si me contratas, prestar el servicio. No los vendo ni los cedo a terceros.</p>
<h2>Secreto profesional</h2><p>La información de tu caso está protegida por el secreto profesional del abogado.</p>
<h2>Tus derechos</h2><p>Puedes pedir acceso, rectificación, cancelación u oposición al tratamiento de tus datos escribiendo a {EMAIL}, conforme a la Ley 19.628 y a la Ley 21.719 cuando entre en vigencia.</p>
<h2>Cuánto tiempo los guardo</h2><p>Mientras sean necesarios para responder tu consulta o por el plazo que exija la ley si hay un servicio contratado.</p>
</div></section>
""" + footer(d)
    return h + body + close()

def page_404():
    d = 0
    h = head("Página no encontrada | Forza Legal", "La página que buscas no existe.", "404", d, [])
    h = h.replace(f'<link rel="canonical" href="{canon("404")}">', "")
    links = "".join(f'<li><a href="{href(s["slug"], d)}">{s["name"]}</a></li>' for s in SERVICES)
    body = header(d) + f"""
<section class="phero"><div class="wrap"><h1>Esta puerta no lleva a ninguna parte</h1><p class="lead">La página que buscas no existe o cambió de dirección. Estas sí:</p></div></section>
<section class="band"><div class="wrap"><ul style="font-size:18px">{links}</ul><a class="btn btn-acc" href="{href('', d)}">Volver al inicio</a></div></section>
""" + footer(d)
    return h + body + close()

def write(path, text):
    full = os.path.join(OUT, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w", encoding="utf-8") as f: f.write(text)

def main():
    if os.path.exists(OUT): shutil.rmtree(OUT)
    os.makedirs(OUT)
    shutil.copytree(os.path.join(SRC, "assets"), os.path.join(OUT, "assets"))
    write("favicon.svg", MARK.replace(' class="mark"', ' xmlns="http://www.w3.org/2000/svg"'))
    write("index.html", page_home())
    for s in SERVICES: write(f"{s['slug']}/index.html", page_service(s))
    write("blog/index.html", page_blog_index())
    for p in POSTS: write(f"blog/{p['slug']}/index.html", page_post(p))
    write("politica-de-privacidad/index.html", page_privacy())
    write("404.html", page_404())
    urls = [""] + [s["slug"] for s in SERVICES] + ["blog"] + ["blog/"+p["slug"] for p in POSTS] + ["politica-de-privacidad"]
    sm = "".join(f"<url><loc>{canon(u)}</loc><lastmod>2026-12-17</lastmod></url>" for u in urls)
    write("sitemap.xml", f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{sm}</urlset>\n')
    write("robots.txt", ("User-agent: *\nAllow: /\n" if INDEXABLE else "User-agent: *\nDisallow: /\n") + f"Sitemap: {SITE}/sitemap.xml\n")
    if MODE != "artifact": write(".nojekyll", "")
    print("OK", OUT)

main()
