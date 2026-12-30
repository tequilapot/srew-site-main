// Header behaviour: sticky shadow, desktop mega menus, mobile drawer, lite YouTube, lead forms.
const header = document.querySelector<HTMLElement>('[data-header]');
const desktopHomepage = matchMedia('(min-width: 1025px)');
const filmHeader = matchMedia('(min-width: 768px)');
const homeFilm = document.querySelector<HTMLVideoElement>('main > .hero > .hero__film');
const onScroll = () => {
  if (!header) return;
  let pastHero = window.scrollY > 8;
  if (filmHeader.matches && homeFilm && !homeFilm.hidden) {
    // Keep the video visible behind the navigation until it clears the fixed header.
    pastHero = homeFilm.getBoundingClientRect().bottom <= header.getBoundingClientRect().bottom;
  }
  header.classList.toggle('is-stuck', pastHero);
};
addEventListener('scroll', onScroll, { passive: true });
if (homeFilm) {
  addEventListener('resize', onScroll, { passive: true });
  new MutationObserver(onScroll).observe(homeFilm, { attributes: true, attributeFilter: ['hidden'] });
}
onScroll();

// Swap the two desktop equipment sections in the DOM, preserving keyboard and reading order.
const categorySection = document.querySelector('main > section#equipment');
const featuredSection = document.querySelector('main > section > .wrap > .grid.featured')?.closest('section');
if (homeFilm && categorySection && featuredSection && categorySection.parentElement === featuredSection.parentElement) {
  const syncEquipmentOrder = () => {
    const categoryFirst = Boolean(categorySection.compareDocumentPosition(featuredSection) & Node.DOCUMENT_POSITION_FOLLOWING);
    if (categoryFirst !== desktopHomepage.matches) return;
    const slot = document.createComment('equipment section position');
    categorySection.replaceWith(slot);
    featuredSection.replaceWith(categorySection);
    slot.replaceWith(featuredSection);
  };
  desktopHomepage.addEventListener('change', syncEquipmentOrder);
  syncEquipmentOrder();
}

const megas = document.querySelectorAll<HTMLElement>('[data-mega]');
let openMenu: HTMLElement | null = null;
let hoverOnly = false;
let menuTimer: number | undefined;

function showMenu(menu: HTMLElement | null, preview = false) {
  clearTimeout(menuTimer);
  openMenu = menu;
  hoverOnly = preview;
  megas.forEach((item) => {
    item.classList.toggle('is-open', item === menu);
    item.querySelector('[data-mega-btn]')?.setAttribute('aria-expanded', String(item === menu));
  });
}

megas.forEach((item) => {
  const button = item.querySelector<HTMLButtonElement>('[data-mega-btn]');
  button?.addEventListener('click', () => {
    // The first click confirms a hover preview. A second click closes it.
    showMenu(openMenu === item && !hoverOnly ? null : item);
  });
  item.addEventListener('click', (event) => {
    if (event.target instanceof Element && event.target.closest('a')) showMenu(null);
  });
  item.addEventListener('pointerenter', (event) => {
    if (event.pointerType !== 'mouse') return;
    clearTimeout(menuTimer);
    if (openMenu === item) return;
    // Allow diagonal movement across a neighbouring trigger on the way into a panel.
    if (openMenu) menuTimer = window.setTimeout(() => showMenu(item, true), 200);
    else showMenu(item, true);
  });
  item.addEventListener('pointerleave', (event) => {
    if (event.pointerType !== 'mouse') return;
    clearTimeout(menuTimer);
    menuTimer = window.setTimeout(() => {
      if (!openMenu?.querySelector(':focus-visible')) showMenu(null);
    }, 300);
  });
});
function dismissOutside(event: Event) {
  if (openMenu && event.target instanceof Node && !openMenu.contains(event.target)) showMenu(null);
}
document.addEventListener('click', dismissOutside);
document.addEventListener('focusin', dismissOutside);
document.addEventListener('keydown', (event) => {
  if (event.key !== 'Escape' || !openMenu) return;
  openMenu.querySelector<HTMLButtonElement>('[data-mega-btn]')?.focus();
  showMenu(null);
});

const nav = document.querySelector<HTMLDialogElement>('[data-mnav]');
const burger = document.querySelector<HTMLButtonElement>('[data-burger]');
burger?.addEventListener('click', () => {
  if (!nav) return;
  nav.showModal();
  document.documentElement.classList.add('no-scroll');
  burger.setAttribute('aria-expanded', 'true');
});
nav?.querySelector('[data-mnav-close]')?.addEventListener('click', () => nav.close());
nav?.addEventListener('close', () => {
  document.documentElement.classList.remove('no-scroll');
  burger?.setAttribute('aria-expanded', 'false');
});
matchMedia('(max-width: 1024px)').addEventListener('change', () => {
  showMenu(null);
  nav?.close();
});

// Keep the mobile contact bar CSS-pinned. Only hide the desktop WhatsApp
// shortcut when the footer already displays the same action.
const footer = document.querySelector('.ftr');
const footerActions = footer?.querySelector('.ftr__cta-btns');
if (footer && footerActions) {
  const desktopContact = matchMedia('(min-width: 761px)');
  let footerActionsVisible = false;
  const syncDesktopContact = () => {
    footer.classList.toggle('has-visible-actions', desktopContact.matches && footerActionsVisible);
  };
  new IntersectionObserver(([entry]) => {
    footerActionsVisible = entry.isIntersecting;
    syncDesktopContact();
  }, { rootMargin: '-72px 0px -68px' }).observe(footerActions);
  desktopContact.addEventListener('change', syncDesktopContact);
}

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

// Microsoft Clarity events: name the actions that matter to sales. No personal details are sent.
const track = (name: string, tags: Record<string, string> = {}) => {
  const c = (window as any).clarity;
  if (typeof c !== 'function') return;
  Object.entries(tags).forEach(([k, v]) => c('set', k, v));
  c('event', name);
};
document.addEventListener('click', (e) => {
  const href = (e.target as Element | null)?.closest?.('a[href]')?.getAttribute('href') || '';
  if (href.startsWith('tel:')) track('call_click');
  else if (href.startsWith('https://wa.me/')) track('whatsapp_click');
  else if (href.startsWith('mailto:')) track('email_click');
  else if (/^\/contact(?:[?#]|$)/.test(href)) track('quote_click');
}, { capture: true });
document.querySelectorAll<HTMLFormElement>('form[data-lead]').forEach((f) => f.addEventListener('focusin', () => track('lead_form_started', { lead_form: f.dataset.lead || 'quote' }), { once: true }));

// Lead forms -> existing /api/leads serverless function (same contract as the legacy site).
document.querySelectorAll<HTMLFormElement>('form[data-lead]').forEach((form) => {
  const started = Date.now();
  form.addEventListener('submit', (e: any) => {
    e.preventDefault();
    const done = send();
    // WebMCP: an AI agent that submitted the form gets the same message the page shows.
    if (e.agentInvoked && typeof e.respondWith === 'function') e.respondWith(done);
  });
  const send = async (): Promise<string> => {
    const status = form.querySelector<HTMLElement>('[data-status]');
    const btn = form.querySelector<HTMLButtonElement>('button[type=submit]');
    if (!form.reportValidity()) return 'Not sent: name, phone and email are required.';
    const data: Record<string, any> = Object.fromEntries(new FormData(form).entries());
    data.formType = form.dataset.lead || 'quote';
    data.formStartedAt = started;
    data.pageContext = { page: location.pathname, title: document.title, referrer: document.referrer };
    if (btn) { btn.disabled = true; btn.dataset.label = btn.textContent || ''; btn.textContent = 'Sending…'; }
    try {
      const r = await fetch('/api/leads', { method: 'POST', headers: { 'Content-Type': 'application/json', Accept: 'application/json' }, body: JSON.stringify(data) });
      const p = await r.json().catch(() => ({}));
      if (!r.ok || !p.ok) throw new Error(p.error || 'We could not send the enquiry. Please call or WhatsApp us.');
      track('lead_submitted', { lead_form: data.formType });
      (window as any).clarity?.('upgrade', 'lead submitted');
      (window as any).gtag?.('event', 'generate_lead', { method: data.formType, lead_reference: p.leadId || '' });
      form.reset();
      const msg = data.formType === 'brochure'
        ? 'Thank you. Your download is starting.'
        : `Thank you. Enquiry received${p.leadId ? `, reference ${p.leadId}` : ''}. Our team will call you shortly.`;
      form.dispatchEvent(new CustomEvent('lead:ok'));
      if (status) { status.textContent = msg; status.dataset.state = 'ok'; }
      return msg;
    } catch (err: any) {
      if (status) { status.textContent = err.message; status.dataset.state = 'err'; }
      return err.message;
    } finally {
      if (btn) { btn.disabled = false; btn.textContent = btn.dataset.label || 'Send'; }
    }
  };
});

// Download form: spec sheets and brochures ask for name and phone once per visit, save the
// request to the brochure downloads sheet through the brochure lead form, then download.
const gate = document.querySelector<HTMLDialogElement>('[data-dlgate]');
if (gate && typeof gate.showModal === 'function') {
  const gform = gate.querySelector<HTMLFormElement>('form')!;
  const label = gate.querySelector<HTMLElement>('[data-dlgate-name]')!;
  let file: HTMLAnchorElement | null = null;
  const fetchFile = (a: HTMLAnchorElement) => {
    const t = document.createElement('a'); t.href = a.href; t.download = ''; document.body.appendChild(t); t.click(); t.remove();
    track('file_download');
    (window as any).gtag?.('event', 'file_download', { file_name: a.pathname, link_text: a.dataset.gate || '' });
  };
  document.querySelectorAll<HTMLAnchorElement>('a[data-gate]').forEach((a) => a.addEventListener('click', (e) => {
    try { if (sessionStorage.getItem('srew-dl')) return; } catch {}
    e.preventDefault();
    file = a;
    const name = a.dataset.gate || 'Specification sheet';
    label.textContent = name.replace(/^download\s+/i, '').toLowerCase();
    (gform.elements.namedItem('interest') as HTMLInputElement).value = `Download: ${name} (${a.pathname})`;
    (gform.elements.namedItem('subject') as HTMLInputElement).value = `Download: ${name}`;
    const st = gform.querySelector<HTMLElement>('[data-status]'); if (st) { st.textContent = ''; delete st.dataset.state; }
    gate.showModal();
    gform.querySelector<HTMLInputElement>('input[name=name]')?.focus();
  }));
  gform.addEventListener('lead:ok', () => {
    try { sessionStorage.setItem('srew-dl', '1'); } catch {}
    if (file) fetchFile(file);
    setTimeout(() => gate.close(), 1500);
  });
  gate.querySelector('[data-dlgate-close]')!.addEventListener('click', () => gate.close());
  gate.addEventListener('click', (e) => { if (e.target === gate) gate.close(); });
  gate.addEventListener('close', () => file?.focus());
}
