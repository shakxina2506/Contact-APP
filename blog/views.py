from django.shortcuts import render
from .models import Contact
def contact(request):
    contacts = Contact.objects.all()
    return render(request, 'contact.html', {'contacts': contacts})
