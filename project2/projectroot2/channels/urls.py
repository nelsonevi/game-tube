from django.urls import path
from . import views

urlpatterns = [
    path('', views.channel_list, name='channel_list'),

    path('categories/', views.CategoryListView.as_view(), name='category_list'),
    path('categories/add/', views.CategoryCreateView.as_view(), name='category_add'),
    path('categories/<slug:slug>/', views.CategoryDetailView.as_view(), name='category_detail'),
    path('categories/<slug:slug>/edit/', views.CategoryUpdateView.as_view(), name='category_edit'),
    path('categories/<slug:slug>/delete/', views.CategoryDeleteView.as_view(), name='category_delete'),

    path('add/', views.ChannelCreateView.as_view(), name='channel_add'),
    path('<slug:slug>/edit/', views.ChannelUpdateView.as_view(), name='channel_edit'),
    path('<slug:slug>/delete/', views.ChannelDeleteView.as_view(), name='channel_delete'),
    path('<slug:slug>/review/', views.add_review, name='add_review'),
    path('<slug:slug>/', views.channel_detail, name='channel_detail'),
]