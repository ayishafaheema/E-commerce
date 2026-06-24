from django.shortcuts import render


# Create your views here.
def home(request):
    return render(request, 'index.html')
def dashboard(request):
    return render(request, 'dashboard.html')
def Login(request):
    return render(request, 'login.html')
