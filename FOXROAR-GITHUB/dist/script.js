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
    const badge = document.createElement('span');
    badge.className = 'listing-photo-badge';
    badge.setAttribute('aria-hidden', 'true');
    badge.textContent = 'eBay ↗';
    imageLink.append(image, badge);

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
    link.setAttribute('aria-label', `View ${title} on eBay`);

    article.append(imageLink, meta, heading, link);
    fragment.append(article);
  });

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
