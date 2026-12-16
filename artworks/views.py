from django.shortcuts import render, get_object_or_404
from .models import Artwork, Category


def artwork_list(request):
    categories = Category.objects.filter(is_active=True)

    artworks = (
        Artwork.objects
        .filter(category__is_active=True)
        .select_related('category')
        .prefetch_related('images')
    )

    selected_category = None
    category_slug = request.GET.get('category')

    if category_slug:
        selected_category = get_object_or_404(
            categories,
            slug=category_slug
        )
        artworks = artworks.filter(category=selected_category)

    context = {
        'artworks': artworks,
        'categories': categories,
        'selected_category': selected_category,
    }

    return render(request, 'artworks/gallery.html', context)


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