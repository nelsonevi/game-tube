from django.shortcuts import render
from django.utils import timezone
from .models import Page


def index(request, pagename=''):
    pg = Page.objects.get(permalink="/" + pagename)  

    today = timezone.now().strftime("%A %d %B %Y")

    context = {
        "title": pg.title,
        "content": pg.bodytext,
        "today": today,
    }
    template = "index.html" if pagename == "" else "base.html"
    return render(request, template, context)


