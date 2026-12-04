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

// Mobile browser toolbars can move the visible bottom independently of the fixed layout.
const contactBar = document.querySelector<HTMLElement>('.mbar');
const visibleViewport = window.visualViewport;
if (contactBar && visibleViewport) {
  const mobileBar = matchMedia('(max-width: 760px)');
  let frame = 0;
  let offset = 0;
  const alignContactBar = () => {
    if (frame) return;
    frame = requestAnimationFrame(() => {
      frame = 0;
      // Don't move the bar over an open keyboard or interfere with pinch zoom.
      const editing = document.activeElement?.matches('input, textarea, select, [contenteditable="true"]');
      let next = 0;
      if (mobileBar.matches && visibleViewport.scale === 1 && !editing) {
        const fixedBottom = contactBar.getBoundingClientRect().bottom + offset;
        const visibleBottom = visibleViewport.offsetTop + visibleViewport.height;
        next = Math.round(fixedBottom - visibleBottom);
      }
      if (next === offset) return;
      offset = next;
      contactBar.style.setProperty('--mbar-viewport-offset', `${offset}px`);
    });
  };
  visibleViewport.addEventListener('resize', alignContactBar);
  visibleViewport.addEventListener('scroll', alignContactBar);
  window.addEventListener('scroll', alignContactBar, { passive: true });
  mobileBar.addEventListener('change', alignContactBar);
  document.addEventListener('focusin', alignContactBar);
  document.addEventListener('focusout', alignContactBar);
  alignContactBar();
}

// The footer provides the same actions once its contact area scrolls into view.
const footer = document.querySelector('.ftr');
const footerActions = footer?.querySelector('.ftr__cta-btns');
if (footer && footerActions) {
  new IntersectionObserver(([entry]) => {
    footer.classList.toggle('has-visible-actions', entry.isIntersecting);
  }, { rootMargin: '-72px 0px -68px' }).observe(footerActions);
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
