from django.urls import path
from . import views

urlpatterns = [
    path('', views.references, name='references'),
]