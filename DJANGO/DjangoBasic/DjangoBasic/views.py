from django.http import HttpResponse

def hello(request):
    return HttpResponse("hello i am daksh")