
function changeArtworkImage(button) {
    const mainImage = document.getElementById('mainArtworkImage');

    if (!mainImage) return;

    const newImage = button.dataset.image;
    const newAlt = button.dataset.alt;

    mainImage.style.opacity = '0';

    setTimeout(() => {
        mainImage.src = newImage;
        mainImage.alt = newAlt;
        mainImage.style.opacity = '1';
    }, 200);

    document.querySelectorAll('.detail-thumbnail').forEach(item => {
        item.classList.remove('active');
    });

    button.classList.add('active');
}
