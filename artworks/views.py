from django.shortcuts import render, get_object_or_404
from .models import Artwork


def artwork_detail(request, slug):
    artwork = get_object_or_404(
        Artwork.objects
        .select_related('category')
        .prefetch_related('images'),
        slug=slug
    )

    context = {
        'artwork': artwork
    }

    return render(request, 'artworks/artwork_detail.html', context)
