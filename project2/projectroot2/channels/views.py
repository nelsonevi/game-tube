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
from django.contrib import messages
from django.core.paginator import Paginator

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
    sort_option = request.GET.get('sort')

    if search_query:
        channels = channels.filter(title__icontains=search_query)
        featured_channels = featured_channels.filter(title__icontains=search_query)

    if category_id:
        channels = channels.filter(category_id=category_id)
        featured_channels = featured_channels.filter(category_id=category_id)

    if sort_option == 'title_asc':
        channels = channels.order_by('title')
    elif sort_option == 'title_desc':
        channels = channels.order_by('-title')
    elif sort_option == 'rating_desc':
        channels = channels.order_by('-avg_rating')
    elif sort_option == 'rating_asc':
        channels = channels.order_by('avg_rating')

    total_channels = channels.count()

    paginator = Paginator(channels, 6)   # 6 channels per page
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    context = {
        'page_obj': page_obj,
        'featured_channels': featured_channels,
        'categories': categories,
        'search_query': search_query,
        'selected_category': category_id,
        'selected_sort': sort_option,
        'total_channels': total_channels,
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

    def form_valid(self, form):
        messages.success(self.request, 'Category created successfully.')
        return super().form_valid(form)


class CategoryUpdateView(UpdateView):
    model = Category
    template_name = 'channels/category_form.html'
    fields = ['name', 'slug', 'description']
    slug_field = 'slug'
    slug_url_kwarg = 'slug'
    success_url = reverse_lazy('category_list')
    login_url = '/accounts/login/'

    def form_valid(self, form):
        messages.success(self.request, 'Category updated successfully.')
        return super().form_valid(form)


class CategoryDeleteView(DeleteView):
    model = Category
    template_name = 'channels/category_confirm_delete.html'
    success_url = reverse_lazy('category_list')
    slug_field = 'slug'
    slug_url_kwarg = 'slug'
    login_url = '/accounts/login/'

    def form_valid(self, form):
        messages.success(self.request, 'Category deleted successfully.')
        return super().form_valid(form)


class ChannelCreateView(LoginRequiredMixin, CreateView):
    model = Channel
    template_name = 'channels/channel_form.html'
    fields = ['title', 'slug', 'description', 'creator', 'category', 'youtube_link', 'year_started', 'image', 'featured']
    success_url = reverse_lazy('channel_list')
    login_url = '/accounts/login/'

    def form_valid(self, form):
        messages.success(self.request, 'Channel created successfully.')
        return super().form_valid(form)


class ChannelUpdateView(LoginRequiredMixin, UpdateView):
    model = Channel
    template_name = 'channels/channel_form.html'
    fields = ['title', 'slug', 'description', 'creator', 'category', 'youtube_link', 'year_started', 'image', 'featured']
    slug_field = 'slug'
    slug_url_kwarg = 'slug'
    success_url = reverse_lazy('channel_list')
    login_url = '/accounts/login/'

    def form_valid(self, form):
        messages.success(self.request, 'Channel updated successfully.')
        return super().form_valid(form)


class ChannelDeleteView(LoginRequiredMixin, DeleteView):
    model = Channel
    template_name = 'channels/channel_confirm_delete.html'
    slug_field = 'slug'
    slug_url_kwarg = 'slug'
    success_url = reverse_lazy('channel_list')
    login_url = '/accounts/login/'

    def form_valid(self, form):
        messages.success(self.request, 'Channel deleted successfully.')
        return super().form_valid(form)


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
            messages.success(request, 'Your review was added successfully.')
            return redirect(f'/channels/{channel.slug}/')

    messages.error(request, 'There was a problem submitting your review.')
    return redirect(f'/channels/{channel.slug}/')
