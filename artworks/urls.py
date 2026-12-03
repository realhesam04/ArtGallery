from django.urls import path
from django.http import HttpResponse

urlpatterns = [
    path(
        '',
        lambda request: HttpResponse('Artwork Gallery'),
        name='artwork_list'
    ),
]