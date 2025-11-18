# Create your views here.
from django.shortcuts import render
from django.http import HttpResponse

# View for the Homepage (renders the template)
def homepage_view(request):
    return render(request, 'homepage.html')

def login_view(request):
    return render(request, 'loginpage.html')

def about_view(request):
    # Renders the about_us.html template
    return render(request, 'about_us.html')

def contact_view(request):
    # Renders the contact_us.html template
    return render(request, 'contact_us.html')