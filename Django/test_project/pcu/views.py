from django.http import HttpResponse

def hello_word(request):
    return HttpResponse("Hello Pune")

def hello(request):
    return HttpResponse("Hello India")
