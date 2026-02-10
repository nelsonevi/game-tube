from django.shortcuts import render
from django.http import HttpResponse
from . models import Page
from datetime import datetime
# Create your views here.

def index(request, permalink=''):
    pg = Page.objects.get(permalink='/')
    title = pg.title
    bodytxt = pg.bodytext
    today = datetime.now().strftime("%A %d %B %Y")
    context = {
		'title': pg.title,
		'content': pg.bodytext, # note the end-of-line comma
		'page_list': Page.objects.all(),
	}
    return render(request, 'pages/page.html', {'title': title, 'content': bodytxt, 'today': today,})
def history(request):
    pg = Page.objects.get(permalink='/history')
    title = pg.title
    bodytxt = pg.bodytext
    return render(request, 'base.html', {'title': title, 'content': bodytxt})
def languages(request):
    pg = Page.objects.get(permalink='/languages')
    title = pg.title
    bodytxt = pg.bodytext
    return render(request, 'base.html', {'title': title, 'content': bodytxt})
def references(request):
    pg = Page.objects.get(permalink='/references')
    title = pg.title
    bodytxt = pg.bodytext
    return render(request, 'base.html', {'title': title, 'content': bodytxt})