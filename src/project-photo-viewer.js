const gallery = document.querySelector('.workshop-list');
const viewer = document.getElementById('workshop-viewer');

if (gallery && typeof viewer?.showModal === 'function') {
  const stage = viewer.querySelector('.viewer-frame');
  const title = viewer.querySelector('#viewer-title');

  gallery.addEventListener('click', (event) => {
    const link = event.target.closest('a.workshop-photo');
    if (!link || event.ctrlKey || event.metaKey || event.shiftKey || event.altKey) return;
    event.preventDefault();

    const image = new Image();
    image.alt = link.querySelector('img').alt;
    image.src = link.href;
    stage.replaceChildren(image);
    stage.classList.toggle('workshop-frame--rotated', Boolean(link.querySelector('.workshop-frame--rotated')));
    title.textContent = link.querySelector('.workshop-caption').firstChild.textContent.trim();
    viewer.showModal();
  });
}
