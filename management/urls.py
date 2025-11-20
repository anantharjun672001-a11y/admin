from django.contrib import admin
from django.urls import path
from . import views
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('', views.index, name='index'),
    path('index', views.index, name='index'),
    path('employee_login', views.employee_login, name='employee_login'),
    path('employee_home', views.employee_home, name='employee_home'),
    path('employee_customer',views.employee_customer,name='employee_customer'),
    path('employee_customer_details',views.employee_customer_details,name='employee_customer_details'),
    path('employee_customer_edit/<int:id>',views.employee_customer_edit,name='employee_customer_edit'),
    path('no/<int:id>',views.no,name='no'),
    path('home', views.home, name='home'),
    path('admin_employee',views.admin_employee,name='admin_employee'),
    path('employee_details',views.employee_details,name='employee_details'),
    path('employee_edit/<int:id>',views.employee_edit,name='employee_edit'),
    path('remove/<int:id>',views.remove,name='remove'),
    path('admin_supplier',views.admin_supplier,name='admin_supplier'),
    path('supplier_details',views.supplier_details,name='supplier_details'),
    path('supplier_edit/<int:id>',views.supplier_edit,name='supplier_edit'),
    path('delete/<int:id>', views.delete,name='delete'),
    path('category',views.category,name='category'),
    path('category_details',views.category_details,name='category_details'),
    path('category_edit/<int:id>',views.category_edit,name='category_edit'),
    path('cancel/<int:id>', views.cancel,name='cancel'),
    path('product',views.product,name='product'),
    path('products_details',views.products_details,name='products_details'),
    path('product_edit/<int:id>',views.product_edit,name='product_edit'),
    path('customer',views.customer,name='customer'),
    path('customer_details',views.customer_details,name='customer_details'),
    path('customer_edit/<int:id>',views.customer_edit,name='customer_edit'),
    path('dele/<int:id>',views.dele,name='dele'),
    path('can/<int:id>',views.can,name='can'),
    path('sales',views.sales,name='sales'),
    path('employee_sales',views.employee_sales,name='employee_sales'),
    path('sales_report',views.sales_report,name='sales_report'),
    path('view_sales',views.view_sales,name='view_sales'),
    path('sales_edit/<int:id>',views.sales_edit,name='sales_edit'),
    path('cancel_data/<int:id>',views.cancel_data,name='cancel_data'),
    path('sales_customerwise',views.sales_customerwise,name='sales_customerwise'),
    path('employee_sales_report',views.employee_sales_report,name='employee_sales_report'),
    path('employee_sales_edit/<int:id>',views.employee_sales_edit,name='employee_sales_edit'),
    path('employee_sales_details',views.employee_sales_details,name='employee_sales_details'),
    path('logout',views.logout,name='logout'),
    path('employee_logout',views.employee_logout,name='employee_logout'),
    path('ajax_update_sales',views.ajax_update_sales,name='ajax_update_sales'),
    path('pdf/<int:id>',views.pdf,name='pdf'),
]

if settings.DEBUG:#take files in static folder
    urlpatterns.extend(static(settings.STATIC_URL,document_root=settings.STATIC_ROOT))
    urlpatterns.extend(static(settings.MEDIA_URL,document_root=settings.MEDIA_ROOT))
    