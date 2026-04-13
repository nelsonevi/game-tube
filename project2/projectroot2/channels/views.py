from django.shortcuts import render, get_object_or_404
from .models import Channel


def channel_list(request):
    channels = Channel.objects.all()
    featured_channels = Channel.objects.filter(featured=True)

    context = {
        'channels': channels,
        'featured_channels': featured_channels,
    }

    return render(request, 'channels/channel_list.html', context)


def channel_detail(request, slug):
    channel = get_object_or_404(Channel, slug=slug)

    context = {
        'channel': channel,
    }

    return render(request, 'channels/channel_detail.html', context)
