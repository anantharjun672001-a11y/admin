from django.shortcuts import render,redirect
from django.http import HttpResponse
from django.conf import settings
from management.models import Customer
from management.models import Sales
from management.models import Sales_Products
from django.db.models import Q
from django.contrib import messages
import os
import random
from datetime import date
from django.conf import settings
from django.core.files.storage import default_storage
# Create your views here.

def employee_login(request):
    if request.method=="POST":
        a = request.POST["ename"]
        b = request.POST["epass"]
        info = Admin.objects.filter(Q(ename=a) & Q(epass=b))
        if info:
            request.session["eid"]=info[0].eid
            request.session["ename"]=info[0].ename
            request.session.modified = True
            return redirect("employee_home")
        else:
            messages.error(request,"Invalid Login")        
    return render(request,"employee_login.html")
    
def employee_home(request):
    return render(request,"employee_home.html")
    
def employee_customer(request):
    data={}
    if request.method == "POST":
        b=request.POST['cuname']
        c=request.POST['contactno']
        d=request.POST['addr']
        e='employee'
        obj = Customer(cuname=b,contactno=c,addr=d,cu_status=e)
        obj.save()
        messages.success(request,"Customer Added Successfully")
    return render(request,"employee_customer.html",data)