from django.shortcuts import render
from django.http import HttpResponse
from django.http import JsonResponse

# Create your views here.

def view1(request):
    print(request.method) 
    return HttpResponse("Hello this is from view1")

def view2(request):
    return HttpResponse("This is from view2")

def view3(request):
    return JsonResponse({"name":"Swapna","message":"hello"})

def dynamicview(request):
    # queryparameter
    qp1=request.GET.get('name','World')
    return HttpResponse(f"Hello {qp1}")

def personInfo(request):
    name=request.GET.get('name','Swapna')
    city=request.GET.get('city','Hyderabad')
    role=request.GET.get('role','Trainer')
    info={"name":name,"city":city,"role":role}
    return JsonResponse({"Status":"Success","data":info})

def moviebooking(request):
    movie=request.GET.get('movie','Akanda')
    showtime=request.GET.get('showtime','6 pm')
    ticketcost=int(request.GET.get('ticketcost',250))
    no_of_tickets=int(request.GET.get('no_of_tickets',4))
    total_price = ticketcost*no_of_tickets
    bookinginfo={"movie":movie,"showtime":showtime,"ticketcost":ticketcost,"no_of_tickets":no_of_tickets,"totalprice":total_price}
    return JsonResponse({"Status":"Success","data":bookinginfo})

def temp1(request):
    return render(request,"./simple.html")

def temp2(request):
    return render(request,"./temp2.html")