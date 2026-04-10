# \simple_test_root\pages\views.py
from django.shortcuts import render
# from django.http import HttpResponse
from . models import Page
from datetime import date
def index(request, pagename=''):
    pagename = '/' + pagename
    pg = Page.objects.get(permalink=pagename)
    t = date.today()
    day = t.strftime('%A')
    dates = t.strftime('%d')
    month = t.strftime('%B')
    year = t.year
    context = {
        'title': pg.title,
        'content': pg.bodytext,
        'last_updated': pg.update_date,
        'page_list': Page.objects.all(),
        'time_of_year': f"{day} {dates} {month} {year}",
    }
    return render(request, 'pages/page.html', context)