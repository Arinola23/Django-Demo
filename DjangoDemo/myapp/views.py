from django.shortcuts import render, HttpResponse
from .models import TodoItem

# Create your views here.
def home(request): 
    # return  HttpResponse("hello maryam")
    return render(request, "home.html")

def todos(request):
    items = TodoItem.objects.all()
    return render(request, "todos.html", {"todos": items})
# connect the above to the app through a root or url