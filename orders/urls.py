
from django.urls import path
from . import views

urlpatterns = [
    path(
        '',
        views.commission_create,
        name='commission_create'
    ),

    path(
        'success/',
        views.commission_success,
        name='commission_success'
    ),
]
