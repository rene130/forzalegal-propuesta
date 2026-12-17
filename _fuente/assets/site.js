// Forza Legal: medición de clics a WhatsApp y formulario que abre WhatsApp con el mensaje listo.
{
  const track = (name, params) => { try { if (window.gtag) gtag('event', name, params || {}); } catch (e) {} };

  document.addEventListener('click', e => {
    const a = e.target.closest('[data-wa]');
    if (a) track('click_whatsapp', { page: location.pathname });
  });

  const form = document.getElementById('caso');
  if (form) {
    form.addEventListener('submit', e => {
      e.preventDefault();
      const v = id => (document.getElementById(id).value || '').trim();
      const missing = ['nombre', 'telefono', 'mensaje'].filter(id => !v(id));
      missing.forEach(id => document.getElementById(id).setAttribute('aria-invalid', 'true'));
      if (missing.length) { document.getElementById(missing[0]).focus(); return; }
      const text = `Hola Gabriela, te escribo desde forzalegal.cl.\n\nNombre: ${v('nombre')}\nTeléfono: ${v('telefono')}\nCorreo: ${v('email') || '-'}\nÁrea: ${v('area')}\n\n${v('mensaje')}`;
      const url = 'https://wa.me/56989640359?text=' + encodeURIComponent(text);
      document.getElementById('sentlink').href = url;
      form.style.display = 'none';
      document.getElementById('sent').classList.add('on');
      track('generate_lead', { area: v('area') });
      try { window.open(url, '_blank', 'noopener'); } catch (err) {}
    });
  }
}
