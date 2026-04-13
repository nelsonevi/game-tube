from django.urls import path
from . import views

urlpatterns = [
    path('', views.channel_list, name='channel_list'),
    path('<slug:slug>/', views.channel_detail, name='channel_detail'),
    path('<slug:slug>/review/', views.add_review, name='add_review'),
]