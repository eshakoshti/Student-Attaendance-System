"""
URL configuration for salon project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from salonapp.views import *
from django.conf import settings
from django.conf.urls.static import static
urlpatterns = [
    path('admin/', admin.site.urls),
    path ('adminbase/',adminbase),
    path ('dashboard/',dashboard),
    path ('login/',login),
    path ('logout/',logout),
    path ('adminprofile/',adminprofile),
    path ('adminprofile1/<int:id>/',adminprofile1),
    path ('',home),
    
    path('state/',state),
    path('addstate/',addstate),
    path('deletestate/<int:id>/',deletestate),
    path('editstate/<int:id>/',editstate),

    path('city/<int:id>/',city),
    path('addcity/<int:id>/',addcity),
    path('editcity/<int:id>/',editcity),
    path('deletecity/<int:id>/',deletecity),

    path('area/<int:id>/',area),
    path('addarea/<int:id>/',addarea),
    path('editarea/<int:id>/',editarea),
    path('deletearea/<int:id>/',deletearea),

    path('servicecategory/',servicecategory),
    path('addservicecategory/',addservicecategory),
    path('editservicecategory/<int:id>/',editservicecategory),
    path('deleteservicecategory/<int:id>/',deleteservicecategory),

    path('service/<int:id>/',service),
    path('addservice/<int:id>/',addservice),
    path('editservice/<int:id>/',editservice),
    path('deleteservice/<int:id>/',deleteservice),

    path('offer/',offer),
    path('addoffer/',addoffer),
    path('editoffer/<int:id>/',editoffer),
    path('deleteoffer/<int:id>/',deleteoffer),

    path('customer/',customer),
    path('customerdetail/<int:id>/',customerdetail),
    path('editcustomer/<int:id>/',editcustomer),


    path('supplier/',supplier),
    path('supplierdetail/<int:id>/',supplierdetail),
    path('addsupplier/',addsupplier),
    path('editsupplier/<int:id>/',editsupplier),
    path('deletesupplier/<int:id>/',deletesupplier),

    path('brand/',brand),
    path('addbrand/',addbrand),
    path('editbrand/<int:id>/',editbrand),
    path('deletebrand/<int:id>/',deletebrand),

    path('productcategory/',productcategory),
    path('addproductcategory/',addproductcategory),
    path('editproductcategory/<int:id>/',editproductcategory),
    path('deleteproductcategory/<int:id>/',deleteproductcategory),

    path('product/<int:id>/',product),
    path('addproduct/<int:id>/',addproduct),
    path('editproduct/<int:id>/',editproduct),
    path('deleteproduct/<int:id>/',deleteproduct),

    path('productdetail/<int:id>/',productdetail),
    path('addproductdetail/<int:id>/',addproductdetail),
    path('editproductdetail/<int:id>/',editproductdetail),
    path('deleteproductdetail/<int:id>/',deleteproductdetail),

    path('productstock/',productstock),
    path('addproductstock/',addproductstock),
    path('editproductstock/<int:id>/',editproductstock),


    path('sellorder/',sellorder),
    path('editsellorder/<int:id>/',editsellorder),

    path('sellorderdetail/<int:id>/',sellorderdetail),

    path('purchaseorder/',purchaseorder),
    path('addpurchaseorder/',addpurchaseorder),
    path('editpurchaseorder/<int:id>/',editpurchaseorder),
    path('deletepurchaseorder/<int:id>/',deletepurchaseorder),

    path('purchaseorderdetail/<int:id>/',purchaseorderdetail),
    path('addpurchaseorderdetail/<int:id>/',addpurchaseorderdetail),
    path('editpurchaseorderdetail/<int:id>/',editpurchaseorderdetail),
    path('deletepurchaseorderdetail/<int:id>/',deletepurchaseorderdetail),

    path('appointment/',appointment),
    path('editappointment/<int:id>/',editappointment),
    path('editappointmentservice/<int:id>/',editappointmentservice),
    path('editappointmentpackage/<int:id>/',editappointmentpackage),
    

    path('package/',package),
    path('addpackage/',addpackage),
    path('editpackage/<int:id>/',editpackage),
    path('deletepackage/<int:id>/',deletepackage),

    path('packagedetail/<int:id>/',packagedetail),
    path('addpackagedetail/<int:id>/',addpackagedetail),
    path('editpackagedetail/<int:id>/',editpackagedetail),
    path('deletepackagedetail/<int:id>/',deletepackagedetail),

    path('invoice/',invoice),
    path('addinvoice/',addinvoice),
    path('editinvoice/<int:id>/',editinvoice),
    
    path('invoicedetail/<int:id>/',invoicedetail),
    path('addinvoicedetail/<int:id>/',addinvoicedetail),
    path('editinvoicedetail/<int:id>/',editinvoicedetail),

    path('addemployeeschedule/',addemployeeschedule),
    path('editemployeeschedule/<int:id>/',editemployeeschedule),
    path('deleteemployeeschedule/<int:id>/',deleteemployeeschedule),
    path('employeeschedule/',employeeschedule),

    path('employee/',employee),
    path('employeedetail/<int:id>/',employeedetail),
    path('addemployee/',addemployee),
    path('editemployee/<int:id>/',editemployee),
    path('deleteemployee/<int:id>/',deleteemployee),

    path('payment/',payment),
    path('addpayment/',addpayment),
    path('editpayment/<int:id>/',editpayment),

    #--------------------------Employee-------------------------------------------------

    path ('employeebase/',employeebase),
    path ('elogin/',elogin),
    path ('emp/',emp),
    path ('employeesave/<int:id>/',employeesave),
    path ('emplogout/',emplogout),
    path ('dashboard1/',dashboard1),

    path('sercat/',sercat),
    path('ser/<int:id>/',ser),

    path('pac/',pac),
    path('pacd/<int:id>/',pacd),

    path('app/',app),

    path('inv/',inv),
    path('addinv/',addinv),
    path('editinv/<int:id>/',editinv),

    path('invd/<int:id>/',invd),
    path('addinvd/<int:id>/',addinvd),
    path('editinvd/<int:id>/',editinvd),

    path('pay/',pay),
    path('addpay/',addpay),
    path('editpay/<int:id>/',editpay),

    path('employeeschedule1/',employeeschedule1),
    
    #-----------------------------Customer------------------------------------------------- 
    path('customerbase/',customerbase),
    path('registration/',registration),
    path('clogin/',clogin),
    path('custlogout/',custlogout),
    path('myprofile/',myprofile),
    path('custsave/<int:id>/',custsave),
    path('searchcat/<int:id>/',searchcat),
    path('searchservice/<int:id>/',searchservice),

    path('home/',home),
    path('aboutus/',aboutus),
    path('myappointment/',myappointment),
    path('myorder/',myorder),

    path('service1/',service1),
    path('servicedetail1/<int:id>/',servicedetail1),
    path('saveservicecart/<int:id>/',saveservicecart),
    path('servicecart/',servicecart),
    path('servicecart1/<int:id>/',servicecart1),
    path('remove1/<int:id>/',remove1),

    path('pac1/',pac1),
    path('pacd1/<int:id>/',pacd1),
    path('savepackagecart/<int:id>/',savepackagecart),
    
    path('product1/',product1),
    path('productdetail1/<int:id>/',productdetail1),
    path('productcart/',productcart),
    path('saveproductcart/<int:id>/',saveproductcart),
    path('remove/<int:id>/',remove),
    
    #path('checkout/',checkout),
    path('offer1/',offer1),
    path('saveoffer/',saveoffer),
    path('saveoffer1/',saveoffer1),
    path('productcart1/<int:id>/',productcart1),

    path('myinvoices/',myinvoices),
    path('myinvoice/<int:id>/',myinvoice),

    path('orderinvoices/',orderinvoices),
    path('orderinvoice/<int:id>/',orderinvoice),
    #path('cancelorder/',cancelorder),

#=====================================Reports=============================================

    path('productdetailrpt/',productdetailrpt),
    path('productdetailrpt1/',productdetailrpt1),
    path('servicerpt1/',servicerpt1),
    path('servicerpt/',servicerpt),
    path('sellorderrpt1/',sellorderrpt1),
    path('sellorderrpt/',sellorderrpt),
    path('appointmentrpt1/',appointmentrpt1),
    path('appointmentdetailrpt/',appointmentdetailrpt),

]+static(settings.MEDIA_URL,document_root=settings.MEDIA_ROOT)
