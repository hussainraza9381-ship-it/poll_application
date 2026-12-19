from django.http import HttpResponse

def index(request):
    return HttpResponse("Hello World! Mera pehla Django page chal gaya!")
