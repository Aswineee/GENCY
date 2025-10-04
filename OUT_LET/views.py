#from django.shortcuts import render
#from django.http import HttpResponse
# Create your views here.
#def print_heyy(request):
    #return HttpResponse("Heyy CR!!!")

from django.shortcuts import render

def home(request):
    # simple context you can expand later
    context = {"title": "Welcome to Trend Hub"}
    return render(request, "OUT_LET/home.html", context)
