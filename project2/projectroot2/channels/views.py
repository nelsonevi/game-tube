from django.shortcuts import render
from .models import Channel


def channel_list(request):
    channels = Channel.objects.all()
    featured_channels = Channel.objects.filter(featured=True)

    context = {
        'channels': channels,
        'featured_channels': featured_channels,
    }

    return render(request, 'channels/channel_list.html', context)
