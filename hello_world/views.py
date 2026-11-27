from django.shortcuts import render
from django.http import HttpResponse


# Create your views here.
def index(request):
    if request.method == "POST":
        return HttpResponse("You must have POSTed something")
    else:
        return HttpResponse(request.method)


def math(request, operation, x, y):
    if operation == 'add':
        return HttpResponse(x+y)
    else:
        return HttpResponse(f"'{operation}' is not a valid operation.")