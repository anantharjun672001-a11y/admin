from django.shortcuts import render,redirect
from django.http import HttpResponse,JsonResponse, HttpResponseBadRequest
from django.conf import settings
from .models import Admin
from .models import Employee
from .models import Supplier
from .models import Category
from .models import Product
from .models import Customer
from .models import Sales
from .models import Sales_Products
from django.db.models import Q
from django.contrib import messages
import os
from datetime import date
import random
from django.conf import settings
from django.core.files.storage import default_storage
# Create your views here.



def index(request):
    if request.method == "POST":
        a = request.POST.get("aname")
        b = request.POST.get("apass")
        info = Admin.objects.filter(Q(aname=a) & Q(apass=b))
        if info.exists():
            request.session["aid"] = info[0].aid
            request.session["aname"] = info[0].aname
            request.session.modified = True
            return redirect("home")
        else:
            messages.error(request, "Invalid Login")
    return render(request, "index.html")
    

    
def employee_home(request):
    return render(request,"employee_home.html")
    
def employee_customer(request):
    data = {}
    if request.method == "POST":
        b = request.POST.get('cuname')
        c = request.POST.get('contactno')
        d = request.POST.get('addr')
        e =request.session.get('ename')
        obj = Customer(cuname=b,contactno=c,addr=d,cu_status=e)
        obj.save()
        messages.success(request,"Customer Added Successfully")
    return render(request, "employee_customer.html", data)

def employee_customer_details(request):
    data = {}  
    ename = request.session.get('ename')  
    if ename:
        data["customer"] = Customer.objects.filter(cu_status=ename)
    else:
        data["customer"] = [] 
    return render(request, 'employee_customer_details.html', data)

def employee_customer_edit(request,id):
    data={}
    if request.method == 'POST':
        b=request.POST['cuname']
        c=request.POST['contactno']
        d=request.POST['addr']
        obj = Customer.objects.get(cuid=id)
        obj.cuname=b
        obj.contactno=c
        obj.addr=d
        obj.save()
        messages.success(request,"Customer Edited Successfully")
    data['customer']=Customer.objects.get(cuid=id)
    return render(request,'employee_customer_edit.html',data)
 
def no(request,id):
    data = {}
    data["no"] = Customer.objects.get(cuid=id).delete()
    messages.error(request,"CustomerDeleted Successfully")
    return redirect(employee_customer_details)
 
 
def home(request):
    return render(request,"home.html")
 
def admin_employee(request):
    data={}
    if request.method == "POST":
        a = request.POST["ename"]
        b = request.POST["epass"]
        c = request.POST["contactno"]
        obj = Employee(ename=a,epass=b,contactno=c)
        obj.save()
        messages.success(request,"Employee Added Successfully")
    return render(request,"admin_employee.html")
    
def employee_details(request):
    data={}
    data["employee"]=Employee.objects.all()
    return render(request,"employee_details.html",data)
 
def employee_edit(request,id):
    data={}
    if request.method == "POST":
        a = request.POST["ename"]
        b = request.POST["epass"]
        c = request.POST["contactno"]
        obj = Employee.objects.get(eid=id)
        obj.ename=a
        obj.epass=b
        obj.contactno=c
        obj.save()
        messages.success(request,"Employee Edited Successfully")
    data["employee"]=Employee.objects.get(eid=id)
    return render(request,"employee_edit.html",data)

def remove(request,id):
    data = {}
    data["remove"] = Employee.objects.get(eid=id).delete()
    messages.error(request,"Employee Deleted Successfully")
    return redirect(employee_details)

 
def admin_supplier(request):
    data={}
    if request.method == 'POST':
        a = request.POST["sname"]
        b = request.POST["contact"]
        obj=Supplier(sname=a,contact=b)
        obj.save()
        messages.success(request,"Supplier Added Successfully")
    return render(request,"admin_supplier.html",data)


def supplier_details(request):
    data={}
    data["supplier"]=Supplier.objects.all()
    return render(request,"supplier_details.html",data)
    
    
def supplier_edit(request,id):
    data={}
    if request.method == "POST":
        a = request.POST['sname']
        b = request.POST['contact']
        obj = Supplier.objects.get(sid=id)
        obj.sname=a
        obj.contact=b
        obj.save()
        messages.success(request,"Supplier Edited Successfully")
    data['supplier']=Supplier.objects.get(sid=id)
    return render(request,"supplier_edit.html",data)
    
def delete(request,id):
    data={}
    data['delete']=Supplier.objects.get(sid=id).delete()
    messages.error(request,"Supplier Deleted Successfully")
    return redirect(supplier_details)
    
def category(request):
    data={}
    if request.method == "POST":
        a=request.POST['cname']
        obj = Category(cname=a)
        obj.save()
        messages.success(request,"Category Added Successfully")
    return render(request,"category.html",data)

def category_details(request):
    data={}
    data["category"]=Category.objects.all()
    return render(request,"category_details.html",data)

def category_edit(request,id):
    data={}
    if request.method == "POST":
        a=request.POST["cname"]
        obj = Category.objects.get(cid=id)
        obj.cname=a
        obj.save()
        messages.success(request,"Category Edited Successfully")
    data['category']=Category.objects.get(cid=id)
    return render(request,'category_edit.html',data)

def cancel(request,id):
    data = {}
    data['cancel'] = Category.objects.get(cid=id).delete()
    messages.error(request,"Category Deleted Successfully")
    return redirect(category_details)

def product(request):
    data={}
    if request.method == 'POST':
        a=request.POST['cid']
        b=request.POST['pname']
        c=request.POST['rate']
        d=request.POST['sid']
        obj = Product(cid=a,pname=b,rate=c,sid=d)
        obj.save()
        messages.success(request,"Product Added Successfully")
    data['category']=Category.objects.all()
    data['supplier']=Supplier.objects.all()
    return render(request,"product.html",data)
    
    
def products_details(request):
    data={}
    data['product']=Product.objects.raw("select * from tbl_product p inner join tbl_category c on p.cid=c.cid inner join tbl_supplier s on p.sid=s.sid")
    return render(request,'products_details.html',data)

def product_edit(request,id):
    data={}
    if request.method == "POST":
        a=request.POST['cid']
        b=request.POST['pname']
        c=request.POST['rate']
        d=request.POST['sid']
        obj = Product.objects.get(pid=id)
        obj.cid=a
        obj.pname=b
        obj.rate=c
        obj.sid=d
        obj.save()
        messages.success(request,"Product Edited Successfully")
    data['product']=Product.objects.get(pid=id)
    data['category']=Category.objects.all()
    data['supplier']=Supplier.objects.all()
    return render(request,'product_edit.html',data)
 
def can(request,id):
    data = {}
    data['can'] = Product.objects.get(pid=id).delete()
    messages.error(request,"Product Deleted Successfully")
    return redirect(products_details)

 
 
def customer(request):
    data={}
    if request.method == "POST":
        b=request.POST['cuname']
        c=request.POST['contactno']
        d=request.POST['addr']
        e='admin'
        obj = Customer(cuname=b,contactno=c,addr=d,cu_status=e)
        obj.save()
        messages.success(request,"Customer Added Successfully")
    return render(request,"customer.html",data)
 
 
def customer_details(request):
    data={}
    data["customer"]=Customer.objects.all()
    return render(request,'customer_details.html',data)
 
def customer_edit(request,id):
    data={}
    if request.method == 'POST':
        b=request.POST['cuname']
        c=request.POST['contactno']
        d=request.POST['addr']
        obj = Customer.objects.get(cuid=id)
        obj.cuname=b
        obj.contactno=c
        obj.addr=d
        obj.save()
        messages.success(request,"Customer Edited Successfully")
    data['customer']=Customer.objects.get(cuid=id)
    return render(request,'customer_edit.html',data)
 
def dele(request,id):
    data = {}
    data['dele'] = Customer.objects.get(cuid=id).delete()
    messages.error(request,"Customer Deleted Successfully")
    return redirect(customer_details)
 
def sales(request):
    data = {}

    if request.method == 'POST':
        bill = request.POST.get('bill_no')
        date = request.POST.get('date')
        customer = request.POST.get('cuid')
        total_amt = request.POST.get('total_amt')
        
      
        sale = Sales(bill_no=bill, date=date, cuid=customer, status='admin', total_amt=total_amt)
        sale.save()

       
        pids = request.POST.getlist('pid[]')
        rates = request.POST.getlist('rate[]')
        qtys = request.POST.getlist('qty[]')
        subtots = request.POST.getlist('sub_tot[]')

        for pid, rate, qty, sub_tot in zip(pids, rates, qtys, subtots):
            if pid:
                Sales_Products.objects.create(
                    sale_id=sale.sale_id,
                    pid=pid,
                    rate=rate,
                    qty=qty,
                    sub_tot=sub_tot
                )


        messages.success(request, "Sales Added Successfully")
        return redirect('sales')

    # Auto-generate bill number
    last_sale = Sales.objects.all().last()
    new_sale = int(last_sale.bill_no) + 1 if last_sale else 1
    data["count"] = new_sale

    # Load product & customer data
    data['customer'] = Customer.objects.all()
    data['product'] = Product.objects.all()
    data['sales'] = Sales.objects.all()
    
    return render(request, "sales.html", data)


def sales_edit(request,id):
    data={}
    if request.method == 'POST':
        
        a = request.POST['bill_no']
        b = request.POST['date']
        c = request.POST['cuid']
        login = 'admin'
        d = request.POST['total_amt']
        
        obj = Sales.objects.get(sale_id=id)
        obj.bill_no=a
        obj.date=b
        obj.cuid=c
        obj.status=login
        obj.total_amt=d
        obj.save()
        
        Sales_Products.objects.filter(sale_id=id).delete()
       
        pids = request.POST.getlist('pid[]')
        rates = request.POST.getlist('rate[]')
        qtys = request.POST.getlist('qty[]')
        subtots = request.POST.getlist('sub_tot[]')

        for pid, rate, qty, sub_tot in zip(pids, rates, qtys, subtots):
            if pid:
                Sales_Products.objects.create(
                    sale_id=id,
                    pid=pid,
                    rate=rate,
                    qty=qty,
                    sub_tot=sub_tot
                )
                
        print(request.POST.items())        
        messages.success(request, "Sales updated successfully")
      

    data['customer'] = Customer.objects.all()
    data['product'] = Product.objects.all()
    data['sales'] = Sales.objects.get(sale_id=id)
    data['sales_products'] = Sales_Products.objects.filter(sale_id=id)
    return render(request, "sales_edit.html", data)
    
    
def ajax_update_sales(request):
    if request.method == 'POST' and request.headers.get('x-requested-with') == 'XMLHttpRequest':
        try:
            print(request.POST)
            sale_id = request.POST.get('sale_id')
            bill_no = request.POST.get('bill_no')
            date = request.POST.get('date')
            cuid = request.POST.get('cuid')
            total_amt = request.POST.get('total_amt')

            obj = Sales.objects.get(sale_id=sale_id)
            obj.bill_no = bill_no
            obj.date = date
            obj.cuid = cuid
            obj.status = 'admin'
            obj.total_amt = total_amt
            obj.save()

            # Delete old sale products
            Sales_Products.objects.filter(sale_id=sale_id).delete()

            # Re-create sales products
            pids = request.POST.getlist('pid[]')
            rates = request.POST.getlist('rate[]')
            qtys = request.POST.getlist('qty[]')
            subtots = request.POST.getlist('sub_tot[]')

            for pid, rate, qty, sub_tot in zip(pids, rates, qtys, subtots):
                print(f"Inserting: pid={pid}, rate={rate}, qty={qty}, sub_tot={sub_tot}")
                if pid:
                    Sales_Products.objects.create(
                        sale_id=sale_id,
                        pid=pid,
                        rate=rate,
                        qty=qty,
                        sub_tot=sub_tot
                    )

            return JsonResponse({'message': 'Sales updated successfully'})
        
        except Exception as e:
            return JsonResponse({'error': str(e)}, status=500)

    return JsonResponse({'error': 'Invalid request'}, status=400)


    
def employee_sales(request):
    data = {}

    if request.method == 'POST':
        bill = request.POST.get('bill_no')
        date = request.POST.get('date')
        customer = request.POST.get('cuid')
        total_amt = request.POST.get('total_amt')
        employee=request.session["ename"] 
        # Create the sales record
        sale = Sales(bill_no=bill, date=date, cuid=customer, status=employee, total_amt=total_amt)
        sale.save()

        # Get product entry lists
        pids = request.POST.getlist('pid[]')
        rates = request.POST.getlist('rate[]')
        qtys = request.POST.getlist('qty[]')
        subtots = request.POST.getlist('sub_tot[]')

        for pid, rate, qty, sub_tot in zip(pids, rates, qtys, subtots):
            if pid:
                Sales_Products.objects.create(
                    sale_id=sale.sale_id,
                    pid=pid,
                    rate=rate,
                    qty=qty,
                    sub_tot=sub_tot
                )


        messages.success(request, "Sales Added Successfully")
        return redirect('employee_sales')

    # Auto-generate bill number
    last_sale = Sales.objects.all().last()
    new_sale = int(last_sale.bill_no) + 1 if last_sale else 1
    data["count"] = new_sale

    # Load product & customer data
    data['customer'] = Customer.objects.all()
    data['product'] = Product.objects.all()
    data['sales'] = Sales.objects.all()

    return render(request, "employee_sales.html", data)


def view_sales(request):
    data={}
    data['sales']=Sales.objects.all()
    return render(request,'view_sales.html', data)
 
 

def cancel_data(request,id):
    data={}
    data['cancel_data'] = Sales.objects.get(sale_id=id).delete()
    messages.error(request,"Sales Deleted Successfully")
    return redirect(view_sales)

def sales_customerwise(request):
    data = {}
    data['customer'] = Customer.objects.all()
    data["total"]=0

    if request.method == 'POST':
        cuid = request.POST.get('cuid')  

        if cuid and cuid != 'Select':  
            data['sales'] = Sales.objects.raw("SELECT s.sale_id, s.bill_no, c.cuname, s.date, s.total_amt, s.status FROM tbl_sales s INNER JOIN tbl_customer c ON s.cuid = c.cuid WHERE s.cuid = %s",[cuid])
            
            for row in data['sales']:
                data['total']+=float(row.total_amt)

        else:
            data['sales'] = []  

    return render(request, 'sales_customerwise.html', data)


def sales_report(request):
    data = {}
    data["total"]=0
    if request.method == 'POST':
        start_date = request.POST.get('start_date')
        end_date = request.POST.get('end_date')
        
        if start_date and end_date:
            data['sales'] = Sales.objects.raw("select a.sale_id, a.bill_no, a.date, c.cuname, a.total_amt, a.status " "from tbl_sales a " "INNER JOIN tbl_customer c ON a.cuid = c.cuid " "where a.date >= %s AND a.date <= %s", [start_date, end_date] )
            for row in data['sales']:
                data['total']+=float(row.total_amt)
        else:
            data['sales'] = Sales.objects.raw("SELECT a.sale_id, a.bill_no, a.date, c.cuname, a.total_amt, a.status " "FROM tbl_sales a " "INNER JOIN tbl_customer c ON a.cuid = c.cuid" )
    
    return render(request, "sales_report.html", data)


def pdf(request,id):
    data={}
    data['sales']=Sales.objects.get(sale_id=id)
    data['sales_products']=Sales_Products.objects.raw(" SELECT p.spid,s.status,s.bill_no,s.date,a.pname,s.total_amt,p.rate,p.qty,p.sub_tot FROM `tbl_sales_products`p inner join tbl_sales s on p.sale_id=s.sale_id inner join tbl_product a on p.pid=a.pid where s.sale_id='%s'",[id])
    return render(request, "pdf.html",data)
   

def employee_sales_report(request):
    data = {}  
    ename = request.session.get('ename')  
    if ename:
        data["sales"] = Sales.objects.filter(status=ename)
        data['sales']=Customer.objects.raw("Select * from tbl_customer c inner join tbl_sales s on c.cuid = s.cuid where s.status =%s ",[ename])
    else:
        data["sales"] = [] 
 
    return render(request, "employee_sales_report.html", data)

def employee_sales_details(request):
    data={}
    ename = request.session.get('ename')  
    if ename:
        data["sales"] = Sales.objects.filter(status=ename)
        
    else:
        data["sales"] = [] 
        
    return render(request, 'employee_sales_details.html', data)

def employee_sales_edit(request, id):
    data = {}

    if request.method == 'POST':
        a = request.POST['bill_no']
        b = request.POST['date']
        c = request.POST['cuid']
        d = request.POST['total_amt']
        employee = request.session["ename"]

        # Update sale
        obj = Sales.objects.get(sale_id=id)
        obj.bill_no = a
        obj.date = b
        obj.cuid = c
        obj.status = employee
        obj.total_amt = d
        obj.save()

        # Remove old products
        Sales_Products.objects.filter(sale_id=id).delete()

        # Insert updated product rows
        pids = request.POST.getlist('pid[]')
        rates = request.POST.getlist('rate[]')
        qtys = request.POST.getlist('qty[]')
        subtots = request.POST.getlist('sub_tot[]')

        for pid, rate, qty, sub_tot in zip(pids, rates, qtys, subtots):
            if pid:
                try:
                    Sales_Products.objects.create(
                        sale_id=id,
                        pid=pid,
                        rate=float(rate or 0),
                        qty=int(qty or 0),
                        sub_tot=float(sub_tot or 0)
                    )
                except Exception as e:
                    print("Row insert error:", e)


        messages.success(request, "Sales updated successfully")
        return redirect('employee_sales_details')

    # Load data for GET
    data['customer'] = Customer.objects.all()
    data['product'] = Product.objects.all()
    data['sales'] = Sales.objects.get(sale_id=id)
    data['sales_products'] = Sales_Products.objects.filter(sale_id=id)
    return render(request, "employee_sales_edit.html", data)

 
def logout(request):
    request.session.pop("aid", None)
    request.session.pop("aname", None)
    request.session.modified = True
    return redirect("index")

    
def employee_login(request):
    if request.method == "POST":
        a = request.POST["ename"]
        b = request.POST["epass"]
        info = Employee.objects.filter(Q(ename=a) & Q(epass=b)).first()
        if info:
            request.session["eid"] = info.eid
            request.session["ename"] = info.ename
            request.session.modified = True
            return redirect("employee_home")
        else:
            messages.error(request, "Invalid Login")
    return render(request, "employee_login.html")

def employee_logout(request):
    request.session.pop("eid", None)
    request.session.pop("ename", None)
    request.session.modified = True
    return redirect("employee_login")