from django.shortcuts import render
from django.http import HttpResponse
from . models import Page
# Create your views here.

def index(request):
    pg = Page.objects.get(permalink='/')
    context = {
	'title': pg.title,
	'content': pg.bodytext
    }
    return render(request, 'index.html', context)
def history(request):
    pg = Page.objects.get(permalink='/history')
    return HttpResponse(pg.bodytext)
def languages(request):
    pg = Page.objects.get(permalink='/languages')
    return HttpResponse(pg.bodytext)
def references(request):
    pg = Page.objects.get(permalink='/references')
    return HttpResponse(pg.bodytext)