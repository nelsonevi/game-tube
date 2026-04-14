from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.views.generic import ListView, DetailView
from .models import Channel, Category
from .forms import ReviewForm
from django.urls import reverse_lazy
from django.views.generic.edit import CreateView, UpdateView, DeleteView
from .models import Channel, Category, Review
from django.contrib.auth.mixins import LoginRequiredMixin
from django.db.models import Avg

def home(request):
    featured_channels = Channel.objects.filter(featured=True).annotate(avg_rating=Avg('reviews__rating'))[:3]
    categories = Category.objects.all()[:6]
    latest_reviews = Review.objects.all().order_by('-created_at')[:3]

    context = {
        'featured_channels': featured_channels,
        'categories': categories,
        'latest_reviews': latest_reviews,
    }

    return render(request, 'channels/home.html', context)


def channel_list(request):
    channels = Channel.objects.all().annotate(avg_rating=Avg('reviews__rating'))
    featured_channels = Channel.objects.filter(featured=True).annotate(avg_rating=Avg('reviews__rating'))
    categories = Category.objects.all()

    search_query = request.GET.get('q')
    category_id = request.GET.get('category')

    if search_query:
        channels = channels.filter(title__icontains=search_query)
        featured_channels = featured_channels.filter(title__icontains=search_query)

    if category_id:
        channels = channels.filter(category_id=category_id)
        featured_channels = featured_channels.filter(category_id=category_id)

    context = {
        'channels': channels,
        'featured_channels': featured_channels,
        'categories': categories,
        'search_query': search_query,
        'selected_category': category_id,
    }

    return render(request, 'channels/channel_list.html', context)


class CategoryListView(ListView):
    model = Category
    template_name = 'channels/category_list.html'
    context_object_name = 'categories'


class CategoryDetailView(DetailView):
    model = Category
    template_name = 'channels/category_detail.html'
    context_object_name = 'category'
    slug_field = 'slug'
    slug_url_kwarg = 'slug'


class CategoryCreateView(CreateView):
    model = Category
    template_name = 'channels/category_form.html'
    fields = ['name', 'slug', 'description']
    success_url = reverse_lazy('category_list')
    login_url = '/accounts/login/'


class CategoryUpdateView(UpdateView):
    model = Category
    template_name = 'channels/category_form.html'
    fields = ['name', 'slug', 'description']
    slug_field = 'slug'
    slug_url_kwarg = 'slug'
    success_url = reverse_lazy('category_list')
    login_url = '/accounts/login/'


class CategoryDeleteView(DeleteView):
    model = Category
    template_name = 'channels/category_confirm_delete.html'
    success_url = reverse_lazy('category_list')
    slug_field = 'slug'
    slug_url_kwarg = 'slug'
    login_url = '/accounts/login/'


class ChannelCreateView(LoginRequiredMixin, CreateView):
    model = Channel
    template_name = 'channels/channel_form.html'
    fields = ['title', 'slug', 'description', 'creator', 'category', 'youtube_link', 'year_started', 'image', 'featured']
    success_url = reverse_lazy('channel_list')
    login_url = '/accounts/login/'


class ChannelUpdateView(LoginRequiredMixin, UpdateView):
    model = Channel
    template_name = 'channels/channel_form.html'
    fields = ['title', 'slug', 'description', 'creator', 'category', 'youtube_link', 'year_started', 'image', 'featured']
    slug_field = 'slug'
    slug_url_kwarg = 'slug'
    success_url = reverse_lazy('channel_list')
    login_url = '/accounts/login/'


class ChannelDeleteView(LoginRequiredMixin, DeleteView):
    model = Channel
    template_name = 'channels/channel_confirm_delete.html'
    slug_field = 'slug'
    slug_url_kwarg = 'slug'
    success_url = reverse_lazy('channel_list')
    login_url = '/accounts/login/'


def channel_detail(request, slug):
    channel = get_object_or_404(Channel, slug=slug)
    reviews = channel.reviews.all().order_by('-created_at')
    form = ReviewForm()

    average_rating = reviews.aggregate(Avg('rating'))['rating__avg']
    review_count = reviews.count()

    context = {
        'channel': channel,
        'reviews': reviews,
        'form': form,
        'average_rating': average_rating,
        'review_count': review_count,
    }

    return render(request, 'channels/channel_detail.html', context)


@login_required
def add_review(request, slug):
    channel = get_object_or_404(Channel, slug=slug)

    if request.method == 'POST':
        form = ReviewForm(request.POST)
        if form.is_valid():
            review = form.save(commit=False)
            review.channel = channel
            review.user = request.user
            review.save()
            return redirect(f'/channels/{channel.slug}/')

    return redirect(f'/channels/{channel.slug}/')
