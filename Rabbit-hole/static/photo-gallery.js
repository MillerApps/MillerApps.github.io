const dialog = document.createElement('dialog');
if (dialog.showModal) {
  dialog.className = 'image-viewer';
  dialog.setAttribute('aria-label', 'Enlarged image');
  const close = document.createElement('button');
  close.setAttribute('aria-label', 'Close image');
  close.textContent = '×';
  const photo = new Image();
  dialog.append(close, photo);
  document.body.append(dialog);

  for (const link of document.querySelectorAll('.photo-gallery a, .project-previews figure > a')) {
    const preview = link.querySelector('img');
    if (!preview) continue;
    link.addEventListener('click', event => {
      if (event.ctrlKey || event.metaKey || event.shiftKey || event.altKey) return;
      event.preventDefault();
      photo.alt = preview.alt;
      photo.src = link.href;
      dialog.showModal();
    });
  }

  dialog.addEventListener('click', () => dialog.close());
  dialog.addEventListener('close', () => photo.removeAttribute('src'));
}
