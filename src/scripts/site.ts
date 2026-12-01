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

// YouTube Short modal: 9:16 player, iframe created on click and removed on close.
const ytm = document.querySelector<HTMLDialogElement>('[data-ytm]');
const ytmPlayer = ytm?.querySelector<HTMLElement>('[data-ytm-player]');
let ytmReturn: HTMLElement | null = null;
function closeYtm() { if (!ytm) return; if (ytm.open) ytm.close(); }
ytm?.addEventListener('close', () => { if (ytmPlayer) ytmPlayer.innerHTML = ''; document.documentElement.classList.remove('no-scroll'); ytmReturn?.focus(); });
ytm?.addEventListener('click', (e) => { if (e.target === ytm) closeYtm(); });
ytm?.querySelector('[data-ytm-close]')?.addEventListener('click', closeYtm);
document.querySelectorAll<HTMLElement>('[data-ytmodal]').forEach((b) =>
  b.addEventListener('click', (e) => {
    const id = b.dataset.ytmodal!;
    if (!ytm || !ytmPlayer || typeof ytm.showModal !== 'function') { location.href = `https://www.youtube.com/shorts/${id}`; return; }
    e.preventDefault();
    ytmReturn = b;
    const f = document.createElement('iframe');
    f.src = `https://www.youtube-nocookie.com/embed/${id}?autoplay=1&rel=0&playsinline=1`;
    f.title = b.dataset.title || 'Video';
    f.allow = 'accelerometer; autoplay; encrypted-media; gyroscope; picture-in-picture';
    f.allowFullscreen = true;
    ytmPlayer.replaceChildren(f);
    ytm.showModal();
    document.documentElement.classList.add('no-scroll');
  }),
);

// Lightbox for galleries and in-content photos (no library).
const lbItems = Array.from(document.querySelectorAll<HTMLElement>('.gal a, .pfig img, .prose .fig-grid figure img, .prose .item-card figure img, .prose figure:not(.leader__photo) > img'));
if (lbItems.length) {
  const lb = document.createElement('dialog');
  lb.className = 'lb';
  lb.setAttribute('aria-label', 'Image viewer');
  lb.innerHTML = '<button type="button" class="lb__x" aria-label="Close">&times;</button><button type="button" class="lb__nav lb__nav--p" aria-label="Previous image">&#8249;</button><button type="button" class="lb__nav lb__nav--n" aria-label="Next image">&#8250;</button><figure><img alt="" /><figcaption></figcaption></figure>';
  document.body.appendChild(lb);
  const img = lb.querySelector('img')!; const cap = lb.querySelector('figcaption')!;
  let idx = 0;
  const srcOf = (el: HTMLElement) => { const i = el.tagName === 'IMG' ? (el as HTMLImageElement) : el.querySelector('img'); return { src: (el as HTMLAnchorElement).href || i?.currentSrc || i?.src || '', alt: i?.alt || '' }; };
  const show = (n: number) => { idx = (n + lbItems.length) % lbItems.length; const s = srcOf(lbItems[idx]); img.src = s.src; img.alt = s.alt; cap.textContent = s.alt; };
  lbItems.forEach((el, i) => { el.setAttribute('data-lb', ''); el.addEventListener('click', (e) => { if (typeof lb.showModal !== 'function') return; e.preventDefault(); show(i); lb.showModal(); }); });
  lb.querySelector('.lb__x')!.addEventListener('click', () => lb.close());
  lb.querySelector('.lb__nav--p')!.addEventListener('click', () => show(idx - 1));
  lb.querySelector('.lb__nav--n')!.addEventListener('click', () => show(idx + 1));
  lb.addEventListener('click', (e) => { if (e.target === lb) lb.close(); });
  lb.addEventListener('keydown', (e) => { if (e.key === 'ArrowLeft') show(idx - 1); if (e.key === 'ArrowRight') show(idx + 1); });
  if (lbItems.length < 2) lb.querySelectorAll<HTMLElement>('.lb__nav').forEach((b) => (b.hidden = true));
}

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
