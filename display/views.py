from django.shortcuts import render
from django.http import HttpResponse
from display.models import *
# Create your views here.


# here we have used multiple select dropdown list
def select_multiple(request):
    ATO=Topic.objects.all()
    d={'ATO':ATO}
    if request.method=='POST':
        LTN=request.POST.getlist('LTN')# grtlist() is a method 
        EWQS=Webpage.objects.none() # none() is a method
        for TN in LTN:
            EWQS=EWQS|Webpage.objects.filter(topic_name=TN)
        d1={'EWQS':EWQS}
        return render(request,'display_webpage.html',d1)
    return render (request,'select_multiple.html',d)


# here we have used the checkbox for taking multiple element and navigating url from following one to upper one .
def multiple_select(request):
    ATO=Topic.objects.all()
    d={'ATO':ATO}
    return render(request,'multiple_select.html',d)



# mutiple selection by using dropdown list 
def select_mul_name(request):
    AWO=Webpage.objects.all()
    d={'AWO':AWO}
    if request.method=='POST':
        LWN=request.POST.getlist('LWN')
        EARQS=AccessRecord.objects.none()
        for WN in LWN:
            EARQS=EARQS|AccessRecord.objects.filter(name=WN)
        d1={'EARQS':EARQS}
        return render (request,'display_AccessR.html',d1)
    return render(request,'select_mul_name.html',d)

#mutiple selection using checkbox and navigate to another url as from here to the above one 

def multiple_ARselect(request):
    AWO=Webpage.objects.all()
    d={'AWO':AWO}
    return render(request,'multiple_ARselect.html',d)