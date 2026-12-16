
from django.urls import path
from django.http import HttpResponse
from . import views

urlpatterns = [
    path(
        '',
        lambda request: HttpResponse('Artwork Gallery'),
        name='artwork_list'
    ),

    path(
        '<slug:slug>/',
        views.artwork_detail,
        name='artwork_detail'
    ),
]
