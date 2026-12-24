(() => {
  const viewer = document.querySelector('#bowl-photo-viewer');
  if (!viewer || typeof viewer.showModal !== 'function') return;
  const image = viewer.querySelector('#bowl-photo-enlarged');
  const title = viewer.querySelector('#bowl-photo-title');
  const closeButton = viewer.querySelector('#bowl-photo-close');
  let source;
  document.querySelectorAll('.bowl-study-photo').forEach(link => {
    link.addEventListener('click', event => {
      if (event.ctrlKey || event.metaKey || event.shiftKey || event.altKey) return;
      event.preventDefault();
      source = link;
      const thumbnail = link.querySelector('img');
      image.src = link.href;
      image.alt = thumbnail.alt;
      title.textContent = thumbnail.alt;
      viewer.showModal();
      closeButton.focus();
    });
  });
  closeButton.addEventListener('click', () => viewer.close());
  viewer.addEventListener('click', event => {
    if (event.target === viewer) {
      const box = viewer.getBoundingClientRect();
      if (event.clientX < box.left || event.clientX > box.right || event.clientY < box.top || event.clientY > box.bottom) viewer.close();
    }
  });
  viewer.addEventListener('close', () => {
    image.removeAttribute('src');
    image.alt = '';
    if (source) source.focus();
  });
})();
