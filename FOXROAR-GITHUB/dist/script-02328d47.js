const listingGrid = document.querySelector('[data-listing-grid]');

// Curated catalog IDs with short display labels; complete titles remain in the
// original catalog and accessible labels. Each photograph uses its own listing ID.
const collectionGroups = [
  { title: 'Crystals & minerals', id: 'crystals', items: [
    ['365027059448', 'Uruguay amethyst'],
    ['365049530100', 'Golden Healer quartz'],
    ['366301273180', 'Fairy Frost quartz'],
    ['365680476332', 'Pale green calcite'],
    ['365964467869', 'Himalayan calcite'],
    ['365744301981', 'Starbrary smoky quartz'],
    ['365529894749', 'Blue tourmaline quartz'],
    ['364975467773', 'Citrine with albite'],
    ['365057308837', 'Skeletal amethyst'],
    ['365790344548', 'Dragon Scale quartz'],
    ['365617276351', 'Chlorite quartz pair'],
    ['365036724384', 'Prophecy stone']
  ]},
  { title: 'Orgonite pyramids', id: 'orgonite-collection', items: [
    ['365425069431', 'Orgonite Giza pyramid'],
    ['365435602864', 'Amethyst & selenite pyramid'],
    ['365134084584', 'Himalayan-tipped pyramid']
  ]}
];

function renderListings() {
  if (!listingGrid || !Array.isArray(window.FOXROAR_LISTINGS)) return;
  const catalog = new Map(window.FOXROAR_LISTINGS);
  const fragment = document.createDocumentFragment();

  for (const group of collectionGroups) {
    const section = document.createElement('section');
    section.className = 'collection-group';
    section.setAttribute('aria-labelledby', 'collection-' + group.id);
    const groupHeading = document.createElement('h3');
    groupHeading.id = 'collection-' + group.id;
    groupHeading.textContent = group.title;
    const grid = document.createElement('div');
    grid.className = 'collection-grid';

    for (const [id, shortTitle] of group.items) {
      const title = catalog.get(id);
      if (!title) continue;
      const url = `https://www.ebay.com/itm/${id}`;
      const article = document.createElement('article');
      article.className = 'collection-card';

      const imageLink = document.createElement('a');
      imageLink.className = 'card-image listing-photo-link';
      imageLink.href = url;
      imageLink.setAttribute('aria-label', `View ${title} on eBay`);
      const image = document.createElement('img');
      image.loading = 'lazy';
      image.src = `./assets/listings/${id}.webp`;
      image.alt = title;
      image.decoding = 'async';
      image.width = 500;
      image.height = 500;
      imageLink.append(image);

      const heading = document.createElement('h4');
      heading.textContent = shortTitle;
      heading.title = title;

      const link = document.createElement('a');
      link.className = 'card-status';
      link.href = url;
      link.target = '_blank';
      link.rel = 'noopener noreferrer';
      link.textContent = 'View on eBay';
      link.setAttribute('aria-label', `View ${title} on eBay`);

      article.append(imageLink, heading, link);
      grid.append(article);
    }

    if (grid.childElementCount) {
      section.append(groupHeading, grid);
      fragment.append(section);
    }
  }
  listingGrid.replaceChildren(fragment);
}

renderListings();

// Immediate visual feedback for quick touches; never intercept or delay the native link.
document.querySelectorAll(".app-entry").forEach((entry) => {
  let glowTimer;
  entry.addEventListener("click", () => {
    entry.classList.add("is-pressed");
    clearTimeout(glowTimer);
    glowTimer = setTimeout(() => entry.classList.remove("is-pressed"), 420);
  });
});

// Native anchor navigation with a progressively enhanced phone disclosure.
(() => {
  const header = document.querySelector('.centered-header');
  const toggle = header?.querySelector('.studio-menu-toggle');
  const nav = header?.querySelector('#studio-navigation');
  if (!toggle || !nav) return;
  const narrow = window.matchMedia('(max-width: 760px)');
  const links = [...nav.querySelectorAll('a[href^="#"]')];
  const sections = links.map(link => ({link, section: document.getElementById(link.hash.slice(1))})).filter(item => item.section);
  const close = (restoreFocus = false) => {
    header.classList.remove('menu-open');
    toggle.setAttribute('aria-expanded','false');
    if (restoreFocus && narrow.matches) toggle.focus();
  };
  const sync = () => { close(); toggle.hidden = !narrow.matches; };
  toggle.addEventListener('click', () => {
    if (header.classList.contains('menu-open')) close();
    else { header.classList.add('menu-open'); toggle.setAttribute('aria-expanded','true'); }
  });
  nav.addEventListener('click', event => { if (event.target.closest('a')) close(true); });
  document.addEventListener('keydown', event => {
    if (event.key === 'Escape' && header.classList.contains('menu-open')) { event.preventDefault(); close(true); }
  });
  document.addEventListener('pointerdown', event => {
    if (!header.contains(event.target) && header.classList.contains('menu-open')) close();
  });
  narrow.addEventListener('change', sync);
  header.classList.add('menu-ready');
  sync();
  let pending = false;
  const updateSection = () => {
    pending = false;
    const threshold = header.getBoundingClientRect().bottom + 24;
    let current = sections[0];
    let nearest = -Infinity;
    for (const item of sections) {
      const top = item.section.getBoundingClientRect().top;
      if (top <= threshold && top > nearest) { nearest = top; current = item; }
    }
    const atBottom = window.scrollY + window.innerHeight >= document.documentElement.scrollHeight - 4;
    if (atBottom) current = sections.find(item => item.section.id === 'contact') || current;
    for (const item of sections) {
      if (item === current) item.link.setAttribute('aria-current','location');
      else item.link.removeAttribute('aria-current');
    }
  };
  const schedule = () => { if (!pending) { pending = true; requestAnimationFrame(updateSection); } };
  window.addEventListener('scroll', schedule, {passive:true});
  window.addEventListener('resize', schedule);
  window.addEventListener('hashchange', schedule);
  window.addEventListener('load', schedule, {once:true});
  updateSection();
})();
