from django.db import models

# Create your models here.


class Admin(models.Model):
    aid=models.AutoField(primary_key=True)
    aname=models.CharField(max_length=150)
    apass=models.CharField(max_length=150)
    
    class Meta:
        db_table="tbl_admin"

class Employee(models.Model):
    eid=models.AutoField(primary_key=True)
    ename=models.CharField(max_length=100)
    epass=models.CharField(max_length=100)
    contactno=models.CharField(max_length=100)
    
    class Meta:
        db_table="tbl_employee"
        
class Supplier(models.Model):
    sid=models.AutoField(primary_key=True)
    sname=models.CharField(max_length=100)
    contact=models.CharField(max_length=100)
    
    class Meta:
        db_table="tbl_supplier"
        
class Category(models.Model):
    cid=models.AutoField(primary_key=True)
    cname=models.CharField(max_length=100)
    
    class Meta:
        db_table="tbl_category"
        
class Product(models.Model):
    pid=models.AutoField(primary_key=True)
    cid=models.IntegerField()
    pname=models.CharField(max_length=100)
    rate=models.CharField(max_length=50)
    sid=models.CharField(max_length=100)
    
    class Meta:
        db_table="tbl_product"
        
class Customer(models.Model):
    cuid=models.AutoField(primary_key=True)
    cuname=models.CharField(max_length=100)
    contactno=models.CharField(max_length=100)
    addr=models.CharField(max_length=100)
    cu_status=models.CharField(max_length=100)
    
    class Meta:
        db_table='tbl_customer'
        
        
class Sales(models.Model):
    sale_id=models.AutoField(primary_key=True)
    bill_no=models.CharField(max_length=100)
    date = models.DateField()
    cuid=models.IntegerField()
    total_amt=models.CharField(max_length=100)
    status=models.CharField(max_length=50)
    
    class Meta:
        db_table='tbl_sales'
        
class Sales_Products(models.Model):
    spid=models.AutoField(primary_key=True)
    sale_id=models.IntegerField()
    pid=models.IntegerField()
    rate=models.CharField(max_length=100)
    qty=models.CharField(max_length=100)
    sub_tot=models.CharField(max_length=100)
    
    class Meta:
        db_table="tbl_sales_products"
    