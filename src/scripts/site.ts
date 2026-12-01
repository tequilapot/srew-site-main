// Header behaviour: sticky shadow, desktop mega menus, mobile drawer, lite YouTube, lead forms.
const header = document.querySelector<HTMLElement>('[data-header]');
const onScroll = () => header?.classList.toggle('is-stuck', window.scrollY > 8);
addEventListener('scroll', onScroll, { passive: true });
onScroll();

const megas = Array.from(document.querySelectorAll<HTMLElement>('[data-mega]'));
const closeAll = (except?: HTMLElement) =>
  megas.forEach((m) => {
    if (m === except) return;
    m.classList.remove('is-open');
    m.querySelector('[data-mega-btn]')?.setAttribute('aria-expanded', 'false');
  });
megas.forEach((m) => {
  const btn = m.querySelector<HTMLButtonElement>('[data-mega-btn]');
  btn?.addEventListener('click', (e) => {
    e.stopPropagation();
    const open = !m.classList.contains('is-open');
    closeAll(m);
    m.classList.toggle('is-open', open);
    btn.setAttribute('aria-expanded', String(open));
  });
  let t: number | undefined;
  m.addEventListener('mouseenter', () => { if (matchMedia('(hover:hover)').matches) { clearTimeout(t); closeAll(m); m.classList.add('is-open'); btn?.setAttribute('aria-expanded', 'true'); } });
  m.addEventListener('mouseleave', () => { if (matchMedia('(hover:hover)').matches) { t = window.setTimeout(() => { m.classList.remove('is-open'); btn?.setAttribute('aria-expanded', 'false'); }, 120); } });
});
document.addEventListener('click', (e) => { if (!(e.target as HTMLElement).closest('[data-mega]')) closeAll(); });
document.addEventListener('keydown', (e) => { if (e.key === 'Escape') { closeAll(); closeNav(); } });

const nav = document.querySelector<HTMLElement>('[data-mnav]');
const burger = document.querySelector<HTMLButtonElement>('[data-burger]');
function openNav() { if (!nav) return; nav.hidden = false; requestAnimationFrame(() => nav.classList.add('is-open')); document.documentElement.classList.add('no-scroll'); burger?.setAttribute('aria-expanded', 'true'); nav.querySelector<HTMLElement>('[data-mnav-close]')?.focus(); }
function closeNav() { if (!nav || nav.hidden) return; nav.classList.remove('is-open'); document.documentElement.classList.remove('no-scroll'); burger?.setAttribute('aria-expanded', 'false'); setTimeout(() => (nav.hidden = true), 250); }
burger?.addEventListener('click', openNav);
nav?.querySelector('[data-mnav-close]')?.addEventListener('click', closeNav);

// Lite YouTube: load the iframe only on click.
document.querySelectorAll<HTMLButtonElement>('[data-yt]').forEach((b) =>
  b.addEventListener('click', () => {
    const id = b.dataset.yt!;
    const f = document.createElement('iframe');
    f.src = `https://www.youtube-nocookie.com/embed/${id}?autoplay=1&rel=0`;
    f.title = b.getAttribute('aria-label') || 'Video';
    f.allow = 'accelerometer; autoplay; encrypted-media; gyroscope; picture-in-picture';
    f.allowFullscreen = true;
    b.replaceWith(f);
  }),
);

// Lead forms -> existing /api/leads serverless function (same contract as the legacy site).
document.querySelectorAll<HTMLFormElement>('form[data-lead]').forEach((form) => {
  const started = Date.now();
  form.addEventListener('submit', async (e) => {
    e.preventDefault();
    const status = form.querySelector<HTMLElement>('[data-status]');
    const btn = form.querySelector<HTMLButtonElement>('button[type=submit]');
    if (!form.reportValidity()) return;
    const data: Record<string, any> = Object.fromEntries(new FormData(form).entries());
    data.formType = form.dataset.lead || 'quote';
    data.formStartedAt = started;
    data.pageContext = { page: location.pathname, title: document.title, referrer: document.referrer };
    if (btn) { btn.disabled = true; btn.dataset.label = btn.textContent || ''; btn.textContent = 'Sending…'; }
    try {
      const r = await fetch('/api/leads', { method: 'POST', headers: { 'Content-Type': 'application/json', Accept: 'application/json' }, body: JSON.stringify(data) });
      const p = await r.json().catch(() => ({}));
      if (!r.ok || !p.ok) throw new Error(p.error || 'We could not send the enquiry. Please call or WhatsApp us.');
      (window as any).gtag?.('event', 'generate_lead', { method: data.formType, lead_reference: p.leadId || '' });
      form.reset();
      if (status) { status.textContent = `Thank you. Enquiry received${p.leadId ? `, reference ${p.leadId}` : ''}. Our team will call you shortly.`; status.dataset.state = 'ok'; }
    } catch (err: any) {
      if (status) { status.textContent = err.message; status.dataset.state = 'err'; }
    } finally {
      if (btn) { btn.disabled = false; btn.textContent = btn.dataset.label || 'Send'; }
    }
  });
});
