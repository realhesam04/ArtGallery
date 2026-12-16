from django.shortcuts import render

from artworks.models import Artwork

def home(request):
    featured_artworks = (
        Artwork.objects.filter(
            is_featured=True,
            category__is_active=True
        ).prefetch_related(
            'images'
        )[:3]
    )
    context = {
        'featured_artworks': featured_artworks
    }
    return render(request, 'core/home.html', context)


def about(request):
    return render(request, 'core/about.html')


def contact(request):
    return render(request, 'core/contact.html')