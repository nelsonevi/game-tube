from django.shortcuts import render
from .contact import ContactForm


def contact(request):
    submitted = False

    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            submitted = True
            form = ContactForm()
    else:
        form = ContactForm()
        if 'submitted' in request.GET:
            submitted = True

    context = {
        'form': form,
        'submitted': submitted,
    }

    return render(request, 'pages/contact.html', context)


def references(request):
    return render(request, 'pages/references.html')