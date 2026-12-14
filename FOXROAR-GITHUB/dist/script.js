const listingGrid = document.querySelector('[data-listing-grid]');
const featuredListingIds = [
  '364907875599',
  '365027059448',
  '365049530100',
  '366301273180',
  '365425069431',
  '365680476332'
];

function listingType(title) {
  if (/orgonite/i.test(title)) return 'Handmade orgonite';
  if (/painting|geometry/i.test(title)) return 'Encoded artwork';
  return 'Natural specimen';
}

function renderListings() {
  if (!listingGrid || !Array.isArray(window.FOXROAR_LISTINGS)) return;
  const fragment = document.createDocumentFragment();
  const featuredListings = featuredListingIds
    .map(id => window.FOXROAR_LISTINGS.find(([listingId]) => listingId === id))
    .filter(Boolean);

  featuredListings.forEach(([id, title], index) => {
    const url = `https://www.ebay.com/itm/${id}`;
    const article = document.createElement('article');
    article.className = 'collection-card';

    const imageLink = document.createElement('a');
    imageLink.className = 'card-image';
    imageLink.href = url;
    imageLink.target = '_blank';
    imageLink.rel = 'noopener noreferrer';
    imageLink.setAttribute('aria-label', `${title} on eBay`);

    const image = document.createElement('img');
    image.src = `./assets/listings/${id}.webp`;
    image.alt = title;
    image.loading = index < 3 ? 'eager' : 'lazy';
    image.decoding = 'async';
    image.width = 500;
    image.height = 500;
    imageLink.append(image);

    const meta = document.createElement('p');
    meta.className = 'card-index';
    meta.textContent = `${String(index + 1).padStart(2, '0')} / ${listingType(title)}`;

    const heading = document.createElement('h3');
    heading.textContent = title;

    const link = document.createElement('a');
    link.className = 'card-status';
    link.href = url;
    link.target = '_blank';
    link.rel = 'noopener noreferrer';
    link.textContent = 'View on eBay';

    article.append(imageLink, meta, heading, link);
    fragment.append(article);
  });

  listingGrid.replaceChildren(fragment);
}

renderListings();

const previewButton = document.querySelector('[data-preview-toggle]');
const mappingVideo = document.querySelector('[data-mapping-video]');
let previewPlaying = false;
let previewTimeout;

function sendVideoCommand(func, args = []) {
  mappingVideo?.contentWindow?.postMessage(JSON.stringify({event: 'command', func, args}), '*');
}

function setPreviewState(playing) {
  previewPlaying = playing;
  previewButton?.setAttribute('aria-pressed', String(playing));
  previewButton?.classList.toggle('is-previewing', playing);
  document.body.classList.toggle('is-sounding', playing);
  const label = previewButton?.querySelector('[data-preview-label]');
  const icon = previewButton?.querySelector('.play-icon');
  if (label) label.textContent = playing ? 'Pause 30-second excerpt' : 'Preview “Mapping Light Realms”';
  if (icon) icon.textContent = playing ? '■' : '▶';
}

function stopPreview() {
  window.clearTimeout(previewTimeout);
  sendVideoCommand('pauseVideo');
  setPreviewState(false);
}

previewButton?.addEventListener('click', () => {
  if (previewPlaying) {
    stopPreview();
    return;
  }

  sendVideoCommand('seekTo', [0, true]);
  sendVideoCommand('playVideo');
  setPreviewState(true);
  previewTimeout = window.setTimeout(stopPreview, 30000);
});

const floatingPortals = document.querySelectorAll('.worlds-float');
const particleMap = [
  [-264,-168,0],[-208,-238,70],[-146,-118,130],[-318,-72,190],[-94,-286,250],
  [-236,-34,310],[-176,-194,370],[-62,-156,430],[-286,-226,490],[-128,-248,550],
  [-344,-138,610],[-42,-222,670],[-218,-112,730],[-116,-72,790],[-304,-18,850],
  [-72,-304,910],[-194,-276,970],[-252,-156,1030],[-38,-94,1090],[-152,-216,1150],
  [-332,-252,1210],[-102,-132,1270],[-276,-96,1330],[-52,-262,1390],[-184,-54,1450],
  [-226,-310,1510],[-124,-176,1570],[-292,-188,1630],[-76,-42,1690],[-168,-332,1750]
];

floatingPortals.forEach((portal) => {
  const particles = portal.querySelector('[data-portal-particles]');
  if (!particles) return;

  particleMap.forEach(([x, y, delay], index) => {
    const particle = document.createElement('i');
    const direction = portal.classList.contains('guidance-float') ? -1 : 1;
    particle.style.setProperty('--x', `${x * direction}px`);
    particle.style.setProperty('--y', `${y}px`);
    particle.style.setProperty('--delay', `${delay}ms`);
    particle.style.setProperty('--size', `${index % 7 === 0 ? 6 : index % 3 === 0 ? 4 : 3}px`);
    particles.append(particle);
  });

  if (window.matchMedia('(prefers-reduced-motion: reduce)').matches) {
    portal.classList.add('is-coalescing', 'is-formed');
  } else {
    requestAnimationFrame(() => portal.classList.add('is-coalescing'));
    window.setTimeout(() => portal.classList.add('is-formed'), 3000);
  }
});

document.querySelector('[data-signup-form]').addEventListener('submit', event => {
  event.preventDefault();
  const input = event.currentTarget.querySelector('input');
  document.querySelector('[data-form-message]').textContent = 'The studio list will open with The First Signal.';
  input.value = '';
});
