from django.shortcuts import render
from django.http import HttpResponse


# Create your views here.



def index(request):
    return HttpResponse("This would be the about page")

def about_me(request):
    # This is a simple test function to ensure the URL is working.
    return HttpResponse("<h1>This is the About Me page!</h1>")