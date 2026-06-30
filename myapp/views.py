from django.shortcuts import render

def home(request):
    return render(request, "home.html")

def contact(request):
    return render(request, "contact.html")

def team(request):
    return render(request, "team.html")

def analysis(request):
    return render(request, "analysis.html")