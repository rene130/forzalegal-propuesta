# Propuesta de sitio – Forza Legal

Maqueta navegable del nuevo sitio de Forza Legal (Gabriela Muñoz Nieto, abogada), preparada por René Cazenave.

**No es el sitio oficial.** El sitio oficial es [forzalegal.cl](https://forzalegal.cl).

## Qué incluye
- Portada + una página por servicio (fraude bancario, licencias médicas rechazadas, sumarios y Ley Karin, salud, consumidor, datos personales, capacitaciones).
- Blog con 2 artículos de ejemplo.
- SEO técnico: título y descripción por página, canonical, Open Graph, datos estructurados (LegalService, Person, Service, FAQPage, BreadcrumbList, BlogPosting), sitemap.xml, una sola H1 por página.
- Formulario que abre WhatsApp con el mensaje listo (no necesita servidor) y medición de clics a WhatsApp para Google Analytics 4.
- Diseño adaptable a celular, modo oscuro y accesibilidad (contraste, foco visible, saltar al contenido).

## Importante
- Esta propuesta lleva `noindex` a propósito, para que Google no indexe la maqueta. La versión final se genera con `python _fuente/build.py prod` y queda indexable.
- Pendientes de confirmar: testimonios (copiar textos reales), correo contacto@forzalegal.cl (por crear), horario, valor de la primera sesión, imagen para compartir (og-forza-legal.jpg) e ID de Google Analytics.
- Los textos legales son una base: Gabriela debe revisarlos antes de publicar.

## Editar
Todo el texto está en `_fuente/content.py`; el diseño en `_fuente/assets/site.css`. Ejecuta `python _fuente/build.py github` para regenerar.
