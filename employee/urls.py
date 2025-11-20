from django.contrib import admin
from django.urls import path
from . import views
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('employee_login', views.employee_login, name='employee_login'),
    path('employee_home', views.employee_home, name='employee_home'),
    path('employee_customer',views.employee_customer,name='employee_customer'),
    #path('employee_customer_details',views.employee_customer_details,name='employee_customer_details'),
]

if settings.DEBUG:
    urlpatterns.extend(static(settings.STATIC_URL,document_root=settings.STATIC_ROOT))
    urlpatterns.extend(static(settings.MEDIA_URL,document_root=settings.MEDIA_ROOT))
    