from django.shortcuts import render
from django.views import View
from django.contrib.auth.decorators import login_required
# Create your views here.


@login_required(login_url='/login/')
def index(request):
    return render(request, 'index.html')

class HomeView(View):
    def get(self, request):
        return render(request, 'home.html')

def login_view(request):
    return render(request, 'login.html')