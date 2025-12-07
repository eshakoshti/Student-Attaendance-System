from django.shortcuts import render,redirect
from salonapp.models import *
from django.core.files.storage import FileSystemStorage
import datetime 
from datetime import date
from django.contrib.auth import logout as logouts


def adminbase(request):
    return render(request,"admin/adminbase.html")

def dashboard(request):
    cust=Customer.objects.all()
    emp=Employee.objects.all()
    sell=SellOrder.objects.all()
    sup=Supplier.objects.all()
    sercat=Service.objects.all()
    pro=ProductDetail.objects.all()
    offer=Offer.objects.all()
    appser=AppointmentServiceDetail.objects.all()
    ccount=0
    ecount=0
    scount=0
    supcount=0
    sercount=0
    pcount=0
    ocount=0
    appsercount=0
    for i in cust:
        if i.status == 'Active':
            ccount=ccount+1
    for i in emp:
        ecount=ecount+1
    for i in sup:
        supcount=supcount+1
    for i in sell:
        if i.status == 'Pending':
            scount=scount+1
    for i in sercat:
        sercount=sercount+1
    for i in pro:
        pcount=pcount+1
    for i in offer:
        if i.status == 'Active':
            ocount=ocount+1
    for i in appser:
        if i.status == 'Pending':
            appsercount=appsercount+1
    return render(request,"admin/dashboard.html",{"ccount":ccount,"ecount":ecount,"scount":scount,"supcount":supcount,"sercount":sercount,"pcount":pcount,"ocount":ocount,"appsercount":appsercount})

def login(request):
    if request.method=="POST":
        email=request.POST.get("email")
        pwd=request.POST.get("password")
        admins=Admin.objects.filter(email_id=email,password=pwd)
        for admin in admins:
            request.session['aid']=admin.admin_id
            # msg1="Login Successful"
            # return render(request,"admin/dashboard.html",{"msg1":msg1})
            return redirect("/dashboard/")
        msg="Your password is wrong"
        #return redirect("/login/")
        return render(request,"login.html",{"msg":msg})
    msg=""
    return render(request,"login.html",{"msg":msg})

#logout

def logout(request):
    aobj=request.session['aid']
    addobj=Admin.objects.get(admin_id=aobj)
    msg1="You are successfully logout"
    logouts(request)
    return render(request,"login.html",{"msg1":msg1})
        
def adminprofile(request):
    if request.session.has_key('aid')==False:
        return redirect("/login/")
    if request.method=="POST":
        email=request.POST.get("email")
        password=request.POST.get("password")
        cimage=request.FILES['image']
        fss=FileSystemStorage()
        sfile=fss.save(cimage.name,cimage)
        surl=fss.url(sfile)
        admin=Admin(email_id=email,password=password,profile_pic=surl)
        admin.save()
    aid=request.session.get('aid')
    ad=Admin.objects.get(admin_id=aid)
    return render(request,"admin/profile.html",{"ad":ad})

def adminprofile1(request,id):
    if request.method=="POST":
        email=request.POST.get("email")
        password=request.POST.get("password")
        cimage=request.FILES['image']
        fss=FileSystemStorage()
        sfile=fss.save(cimage.name,cimage)
        surl=fss.url(sfile)
        admin=Admin.objects.get(admin_id=id)
        admin.email_id=email
        admin.password=password
        admin.profile_pic=surl
        admin.save()
        return redirect("/adminprofile/")

#State

def state(request):
    if request.session.has_key('aid')==False:
        return redirect("/login/")

    state=State.objects.all()
    return render(request,"admin/state/state.html",{"state":state})
def addstate(request):
    if request.method=="POST":
        name=request.POST.get("name")
        state=State(name=name)
        state.save()
        return redirect("/state/")
def editstate(request,id):
    if request.method=="POST":
        name=request.POST.get("name")
        state=State.objects.get(state_id=id)
        state.name=name
        state.save()
        return redirect("/state/")
    state=State.objects.get(state_id=id)
    return render(request,"admin/state/editstate.html",{"state":state})
def deletestate(request,id):
    state=State.objects.get(state_id=id)
    state.delete()
    return redirect("/state/")

#City

def city(request,id):
    if request.session.has_key('aid')==False:
        return redirect("/login/")
    state=State.objects.get(state_id=id)
    city=City.objects.filter(state=state)
    return render(request,"admin/city/city.html",{"city":city,"state":state})
def addcity(request,id):
    if request.method=="POST":
        name=request.POST.get("name")
        state=State.objects.get(state_id=id)
        city=City(state=state,name=name)
        city.save()
        return redirect("/city/"+str(id)+"/")
def editcity(request,id):
    if request.method=="POST":
        name=request.POST.get('name')
        city=City.objects.get(city_id=id)
        city.name=name
        city.save()
        return redirect("/city/"+str(city.state.state_id)+"/")
    city=City.objects.get(city_id=id)
    return render(request,"admin/city/editcity.html",{"city":city})
def deletecity(request,id):
    city=City.objects.get(city_id=id)
    city.delete()
    return redirect("/city/"+str(city.state.state_id)+"/")

#Area

def area(request,id): 
    if request.session.has_key('aid')==False:
        return redirect("/login/")
    city=City.objects.get(city_id=id)
    area=Area.objects.filter(city=city)
    return render(request,"admin/area/area.html",{"area":area,"city":city})
def addarea(request,id):
    if request.method=="POST":
        code=request.POST.get("code")
        name=request.POST.get("name")
        servicable=request.POST.get("servicable")
        charge=request.POST.get("charge")
        city=City.objects.get(city_id=id)
        area=Area(pincode=code,city=city,name=name,servicable=servicable,delivery_charge=charge)
        area.save()
        return redirect("/area/"+str(id)+"/")
def editarea(request,id):
    if request.method=="POST":
        name=request.POST.get('name')
        servicable=request.POST.get("servicable")
        charge=request.POST.get("charge")
        area=Area.objects.get(pincode=id)
        area.name=name
        area.servicable=servicable
        area.delivery_charge=charge
        area.save()
        return redirect("/area/"+str(area.city.city_id)+"/")
    area=Area.objects.get(pincode=id)
    return render(request,"admin/area/editarea.html",{"area":area})
def deletearea(request,id):
    area=Area.objects.get(pincode=id)
    area.delete()
    return redirect("/area/"+str(area.city.city_id)+"/")

#service Category

def servicecategory(request):
    if request.session.has_key('aid')==False:
        return redirect("/login/")
    ser=ServiceCategory.objects.all()
    return render(request,"admin/servicecategory/servicecategory.html",{"ser":ser})
def addservicecategory(request):
    if request.method=="POST":
        name=request.POST.get("name")
        ser=ServiceCategory(name=name)
        ser.save()
        return redirect("/servicecategory/")
def editservicecategory(request,id):
    if request.method=="POST":
        name=request.POST.get("name")
        ser=ServiceCategory.objects.get(ser_cat_id=id)
        ser.name=name
        ser.save()
        return redirect("/servicecategory/")
    ser=ServiceCategory.objects.get(ser_cat_id=id)
    return render(request,"admin/servicecategory/editservicecategory.html",{"ser":ser})
def deleteservicecategory(request,id):
    ser=ServiceCategory.objects.get(ser_cat_id =id)
    ser.delete()
    return redirect("/servicecategory/")

#Service

def service(request,id):
    if request.session.has_key('aid')==False:
        return redirect("/login/")
    sercat=ServiceCategory.objects.get(ser_cat_id=id)
    ser=Service.objects.filter(ser_cat=sercat)
    return render(request,"admin/service/service.html",{"ser":ser,"sercat":sercat})
def addservice(request,id):
    if request.method=="POST":
        name=request.POST.get("name")
        price=request.POST.get("price")
        duration=request.POST.get("duration")
        description=request.POST.get("description")

        cimage=request.FILES['image']
        fss=FileSystemStorage()
        sfile=fss.save(cimage.name,cimage)
        surl=fss.url(sfile)
        
        sercat=ServiceCategory.objects.get(ser_cat_id=id)
        ser=Service(ser_cat=sercat,name=name,price=price,duration=duration,description=description,image=surl)
        ser.save()
        return redirect("/service/"+str(id)+"/")
def editservice(request,id):
    if request.method=="POST":
        name=request.POST.get("name")
        price=request.POST.get("price")
        duration=request.POST.get("duration")
        description=request.POST.get("description")
        
        ser=Service.objects.get(ser_id=id)
        ser.name=name
        ser.price=price
        ser.duration=duration
        ser.description=description
        
        if len(request.FILES)>0:
            cimage=request.FILES['image']
            fss=FileSystemStorage()
            sfile=fss.save(cimage.name,cimage)
            surl=fss.url(sfile)
            ser.image=surl
        
        ser.save()
        return redirect("/service/"+str(ser.ser_cat.ser_cat_id)+"/")
    ser=Service.objects.get(ser_id=id)
    return render(request,"admin/service/editservice.html",{"ser":ser})
def deleteservice(request,id):
    ser=Service.objects.get(ser_id =id)
    ser.delete()
    return redirect("/service/"+str(ser.ser_cat.ser_cat_id)+"/")

# Offer

def offer(request):
    if request.session.has_key('aid')==False:
        return redirect("/login/")
    offer=Offer.objects.all()

    return render(request,"admin/offer/offer.html",{"offer":offer})
def addoffer(request):
    if request.method=="POST":
        code=request.POST.get("code")
        discount=request.POST.get("discount")
        amount=request.POST.get("amount")
        max=request.POST.get("maxdiscount")
        status=request.POST.get("status")

        cimage=request.FILES['image']
        fss=FileSystemStorage()
        sfile=fss.save(cimage.name,cimage)
        surl=fss.url(sfile)

        offer=Offer(offer_code=code, discount_per=discount, min_amount=amount, max_discount=max,status=status,image=image)
        offer.save()
        return redirect("/offer/")
def editoffer(request,id):
    if request.method=="POST":
        code=request.POST.get('code')
        discount=request.POST.get('discount')
        amount=request.POST.get('amount')
        maxdiscount=request.POST.get('maxdiscount')
        status=request.POST.get('status')
        offer=Offer.objects.get(offer_id=id)
        offer.offer_code=code
        offer.discount_per=discount
        offer.min_amount=amount
        offer.max_discount=maxdiscount
        offer.status=status

        if len(request.FILES)>0:
            cimage=request.FILES['image']
            fss=FileSystemStorage()
            sfile=fss.save(cimage.name,cimage)
            surl=fss.url(sfile)
            offer.image=surl

        offer.save()
        return redirect("/offer/")
    offer=Offer.objects.get(offer_id=id)
    return render(request,"admin/offer/editoffer.html",{"offer":offer})
def deleteoffer(request,id):
    offer=Offer.objects.get( offer_id=id)
    offer.delete()
    return redirect("/offer/")

# Customer

def customer(request):
    if request.session.has_key('aid')==False:
        return redirect("/login/")
    cust=Customer.objects.all()
    return render(request,"admin/customer/customer.html",{"cust":cust})
def customerdetail(request,id):
    cust=Customer.objects.get(cust_id=id)
    return render(request,"admin/customer/customerdetails.html",{"cust":cust}   )
def editcustomer(request,id):
    if request.method=="POST":
        status=request.POST.get("status")
        cust=Customer.objects.get(cust_id=id)
        cust.status=status
        cust.save()
        return redirect("/customer/")
    cust=Customer.objects.get(cust_id=id)
    return render(request,"admin/customer/editcustomer.html",{"cust":cust})

#Supplier

def supplier(request):
    if request.session.has_key('aid')==False:
        return redirect("/login/")
    sup=Supplier.objects.all()
    area=Area.objects.all()
    brand=Brand.objects.all()
    return render(request,"admin/supplier/supplier.html",{"sup":sup,"area":area,"brand":brand})
def supplierdetail(request,id):
    sup=Supplier.objects.get(sup_id=id)
    return render(request,"admin/supplier/supplierdetail.html",{"sup":sup})
def addsupplier(request):
    if request.method=="POST":
        name=request.POST.get("name")
        gender=request.POST.get("gender")
        contactno=request.POST.get("contactno")
        email=request.POST.get("email")
        cname=request.POST.get("cname")
        address=request.POST.get("address")
        area=request.POST.get("area")
        aobj=Area.objects.get(pincode=area)
        cobj=Brand.objects.get(brand_id=cname)
        sup=Supplier(contact_name=name,gender=gender,contact_no=contactno,email_id=email,company_name=cobj,address=address,area=aobj)
        sup.save()
        return redirect("/supplier/")
def editsupplier(request,id):
    if request.method=="POST":
        name=request.POST.get('name')
        contactno=request.POST.get("contactno")
        gender=request.POST.get("gender")
        cname=request.POST.get('cname')
        email=request.POST.get('email')
        area=request.POST.get('area')
        address=request.POST.get('address')
        aobj=Area.objects.get(pincode=area)
        sup=Supplier.objects.get(sup_id=id)
        sup.contact_name=name
        sup.contact_no=contactno
        sup.gender=gender
        sup.company_name=cname
        sup.email_id=email
        sup.area=aobj
        sup.address=address
        sup.save()
        return redirect("/supplier/")
    sup=Supplier.objects.get(sup_id=id)
    brand=Brand.objects.all()
    area=Area.objects.all()
    return render(request,"admin/supplier/editsupplier.html",{"sup":sup,"brand":brand,"area":area})
def deletesupplier(request,id):
    sup=Supplier.objects.get(sup_id=id)
    sup.delete()
    return redirect("/supplier/")


#Brand

def brand(request):
    if request.session.has_key('aid')==False:
        return redirect("/login/")
    brand=Brand.objects.all()
    return render(request,"admin/brand/brand.html",{"brand":brand})
def addbrand(request):
    if request.method=="POST":
        name=request.POST.get("name")
        brand=Brand(name=name)
        brand.save()
        return redirect("/brand/")
def deletebrand(request,id):
    brand=Brand.objects.get(brand_id=id)
    brand.delete()
    return redirect("/brand/")
def editbrand(request,id):
    if request.method=="POST":
        name=request.POST.get("name")
        brand=Brand.objects.get(brand_id=id)
        brand.name=name
        brand.save()
        return redirect("/brand/")
    brand=Brand.objects.get(brand_id=id)
    return render(request,"admin/brand/editbrand.html",{"brand":brand})

# Product Category

def productcategory(request):
    if request.session.has_key('aid')==False:
        return redirect("/login/")
    pro=ProductCategory.objects.all()
    return render(request,"admin/productcategory/productcategory.html",{"pro":pro})
def addproductcategory(request):
    if request.method=="POST":
        name=request.POST.get("name")
        pro=ProductCategory(name=name)
        pro.save()
        return redirect("/productcategory/")
def editproductcategory(request,id):
    if request.method=="POST":
        name=request.POST.get("name")
        procat=ProductCategory.objects.get(pro_cat_id=id)
        procat.name=name
        procat.save()
        return redirect("/productcategory/")
    procat=ProductCategory.objects.get(pro_cat_id=id)
    return render(request,"admin/productcategory/editproductcategory.html",{"procat":procat})
def deleteproductcategory(request,id):
    pro=ProductCategory.objects.get(pro_cat_id =id)
    pro.delete()
    return redirect("/productcategory/")

#Product

def product(request,id):
    if request.session.has_key('aid')==False:
        return redirect("/login/")
    procat=ProductCategory.objects.get(pro_cat_id=id)
    pro=Product.objects.filter(pro_cat=procat)
    brand=Brand.objects.all()
    return render(request,"admin/product/product.html",{"pro":pro,"procat":procat,"brand":brand})
def addproduct(request,id):
    if request.method=="POST":
        name=request.POST.get("name")
        brand=request.POST.get("brand")
        bobj=Brand.objects.get(brand_id=brand)
        procat=ProductCategory.objects.get(pro_cat_id=id)
        pro=Product(name=name,brand=bobj,pro_cat=procat)
        pro.save()
        return redirect("/product/"+str(id)+"/")
def editproduct(request,id):
    if request.method=="POST":
        name=request.POST.get("name")
        brand=request.POST.get("brand")
        bobj=Brand.objects.get(brand_id=brand)
        pro=Product.objects.get(pro_id=id)
        pro.name=name
        pro.brand=bobj
        pro.save()
        return redirect("/product/"+str(pro.pro_cat.pro_cat_id)+"/")
    pro=Product.objects.get(pro_id=id)
    brand=Brand.objects.all()
    return render(request,"admin/product/editproduct.html",{"pro":pro,"brand":brand})
def deleteproduct(request,id):
    pro=Product.objects.get(pro_id =id)
    pro.delete()
    return redirect("/product/"+str(pro.pro_cat.pro_cat_id)+"/")

#Product Detail

def productdetail(request,id):
    if request.session.has_key('aid')==False:
        return redirect("/login/")
    pro=Product.objects.get(pro_id=id)
    prod=ProductDetail.objects.filter(pro=pro)
    return render(request,"admin/productdetail/productdetail.html",{"prod":prod,"pro":pro})
def addproductdetail(request,id):
    if request.method=="POST":
        qty=request.POST.get("qty")
        price=request.POST.get("price")
        cimage=request.FILES['image']
        fss=FileSystemStorage()
        sfile=fss.save(cimage.name,cimage)
        surl=fss.url(sfile)
        pro=Product.objects.get(pro_id=id)
        prod=ProductDetail(quantity=qty,price=price,pro=pro,image=surl)
        prod.save()
        return redirect("/productdetail/"+str(id)+"/")
def editproductdetail(request,id):
    if request.method=="POST":
        qty=request.POST.get("qty")
        price=request.POST.get("price")
        prod=ProductDetail.objects.get(pro_d_id=id)
        prod.quantity=qty
        prod.price=price
        if len(request.FILES)>0:
            cimage=request.FILES['image']
            fss=FileSystemStorage()
            sfile=fss.save(cimage.name,cimage)
            surl=fss.url(sfile)
            prod.image=surl
        prod.save()
        return redirect("/productdetail/"+str(prod.pro.pro_id)+"/")
    prod=ProductDetail.objects.get(pro_d_id=id)
    return render(request,"admin/productdetail/editproductdetail.html",{"prod":prod})
def deleteproductdetail(request,id):
    prod=ProductDetail.objects.get(pro_d_id =id)
    prod.delete()
    return redirect("/productdetail/"+str(prod.pro.pro_id)+"/")

#Product Stock

def productstock(request):
    if request.session.has_key('aid')==False:
        return redirect("/login/")
    stock=ProductStock.objects.all()
    pro=ProductDetail.objects.all()
    return render(request,"admin/productstock/productstock.html",{"stock":stock,"pro":pro})
def addproductstock(request):
    if request.method=="POST":
        pro=request.POST.get("pro")
        mfg=request.POST.get("mfg")
        exp=request.POST.get("exp")
        qty=request.POST.get("qty")
        pobj=ProductDetail.objects.get(pro_d_id=pro)
        stock=ProductStock(pro_d=pobj,mfg_date=mfg,exp_date=exp,quantity=qty)
        stock.save()
        return redirect("/productstock/")
def editproductstock(request,id):
    if request.method=="POST":
        qty=request.POST.get("qty")
        mfg=request.POST.get("mfg")
        exp=request.POST.get("exp")
        stock=ProductStock.objects.get(stiock_id=id)
        stock.quantity=qty
        stock.mfg_date=mfg
        stock.exp_date=exp
        stock.save()
        return redirect("/productstock/")
    stock=ProductStock.objects.get(stiock_id=id)
    return render(request,"admin/productstock/editproductstock.html",{"stock":stock})

#Sell Order

def sellorder(request):
    if request.session.has_key('aid')==False:
        return redirect("/login/")
    sell=SellOrder.objects.all()
    return render(request,"admin/sellorder/sellorder.html",{"sell":sell})
def editsellorder(request,id):
    if request.method=="POST":
        status=request.POST.get("status")
        url=request.POST.get("url")
        sell=SellOrder.objects.get(sell_id=id)    
        sell.status=status
        sell.track_url=url
        sell.save()
        return redirect("/sellorder/")
    sell=SellOrder.objects.get(sell_id=id)
    return render(request,"admin/sellorder/editsellorder.html",{"sell":sell})

#Sell Order detail

def sellorderdetail(request,id):
    if request.session.has_key('aid')==False:
        return redirect("/login/")
    sell=SellOrder.objects.get(sell_id=id)
    selld=SellOrderDetail.objects.filter(sell=sell)
    return render(request,"admin/sellorderdetail/sellorderdetail.html",{"selld":selld})

#Purchase Order

def purchaseorder(request):
    if request.session.has_key('aid')==False:
        return redirect("/login/")
    pur=PurchaseOrder.objects.all()
    sup=Supplier.objects.all()
    return render(request,"admin/purchaseorder/purchaseorder.html",{"pur":pur,"sup":sup})
def addpurchaseorder(request):
    if request.method=="POST":
        date=request.POST.get("date")
        sup=request.POST.get("sup")
        sobj=Supplier.objects.get(sup_id=sup)
        pur=PurchaseOrder(date=date,sup=sobj,amount=00)
        pur.save()
        return redirect("/purchaseorder/")
def editpurchaseorder(request,id):
    if request.method=="POST":
        date=request.POST.get('date')
        sup=request.POST.get('sup')
        amount=request.POST.get('amount')
        sobj=Supplier.objects.get(sup_id=sup)
        pur=PurchaseOrder.objects.get(pur_id=id)
        pur.date=date
        pur.sup=sobj
        pur.amount=amount
        pur.save()
        return redirect("/purchaseorder/")
    pur=PurchaseOrder.objects.get(pur_id=id)
    sup=Supplier.objects.all()
    return render(request,"admin/purchaseorder/editpurchaseorder.html",{"pur":pur,"sup":sup})
def deletepurchaseorder(request,id):
    pur=PurchaseOrder.objects.get(pur_id=id)
    pur.delete()
    return redirect("/purchaseorder/")

#Purchase Order Detail

def purchaseorderdetail(request,id):
    if request.session.has_key('aid')==False:
        return redirect("/login/")
    pur=PurchaseOrder.objects.get(pur_id=id)
    purd=PurchaseOrderDetail.objects.filter(pur=pur)
    prod=ProductDetail.objects.all()
    return render(request,"admin/purchaseorderdetail/purchaseorderdetail.html",{"purd":purd,"prod":prod,"pur":pur})
def addpurchaseorderdetail(request,id):
    if request.method=="POST":
        prod=request.POST.get("prod")
        qty=request.POST.get("qty")
        price=request.POST.get("price")
        amount=int(qty)*int(price)
        objp=ProductDetail.objects.get(pro_d_id=prod)
        pur=PurchaseOrder.objects.get(pur_id=id)
        pur.amount=pur.amount+amount
        pur.save()
        purd=PurchaseOrderDetail(pur=pur,pro_d=objp,quantity=qty,price=price)
        purd.save()
        return redirect("/purchaseorderdetail/"+str(id)+"/")
def editpurchaseorderdetail(request,id):
    if request.method=="POST":
        prod=request.POST.get('prod')
        qty=request.POST.get('qty')
        price=request.POST.get('price')
        pobj=ProductDetail.objects.get(pro_d_id=prod)
        purd=PurchaseOrderDetail.objects.get(pur_d_id=id)
        
        oldamount=int(purd.quantity)*int(purd.price)
        pur=purd.pur
        newamount=int(qty)*int(price)

        pur.amount=pur.amount-oldamount+newamount
        pur.save()
        purd.pro_d=pobj
        purd.quantity=qty
        purd.price=price
        purd.save()
        return redirect("/purchaseorderdetail/"+str(purd.pur.pur_id)+"/")
    purd=PurchaseOrderDetail.objects.get(pur_d_id=id)
    prod=ProductDetail.objects.all()
    return render(request,"admin/purchaseorderdetail/editpurchaseorderdetail.html",{"purd":purd,"prod":prod})
def deletepurchaseorderdetail(request,id):
    pur=PurchaseOrderDetail.objects.get(pur_d_id=id)
    pur.delete()
    return redirect("/purchaseorderdetail/"+str(pur.pur.pur_id)+"/")

#Appointment

def appointment(request):
    if request.session.has_key('aid')==False:
        return redirect("/login/")
    app=Appointment.objects.all()
    ser=AppointmentServiceDetail.objects.all()
    pac=AppointmentPackageDetail.objects.all()
    return render(request,"admin/appointment/appointment.html",{"app":app,"ser":ser,"pac":pac})
def editappointment(request,id):
    if request.method=="POST":
        date=request.POST.get("date")
        app=Appointment.objects.get(app_id=id)
        app.datetime=date
        app.save()
        return redirect("/appointment/")
    app=Appointment.objects.get(app_id=id)
    return render(request,"admin/appointment/editappointment.html",{"app":app})
def editappointmentservice(request,id):
    if request.method=="POST":
        status=request.POST.get("status")
        serapp=AppointmentServiceDetail.objects.get(a_s_id=id)
        serapp.status=status
        serapp.save()
        return redirect("/appointment/")
    serapp=AppointmentServiceDetail.objects.get(a_s_id=id)
    return render(request,"admin/appointment/editappointmentservice.html",{"serapp":serapp})
def editappointmentpackage(request,id):
    if request.method=="POST":
        status=request.POST.get("status")
        pacapp=AppointmentPackageDetail.objects.get(a_p_id=id)
        pacapp.status=status
        pacapp.save()
        return redirect("/appointment/")
    pacapp=AppointmentPackageDetail.objects.get(a_p_id=id)
    return render(request,"admin/appointment/editappointmentpackage.html",{"pacapp":pacapp})


#Package

def package(request):
    if request.session.has_key('aid')==False:
        return redirect("/login/")
    pac=Package.objects.all()
    return render(request,"admin/package/package.html",{"pac":pac})
def addpackage(request):
    if request.method=='POST':
        name=request.POST.get("name")
        session=request.POST.get("session")
        price=request.POST.get("price")
        cimage=request.FILES['image']
        fss=FileSystemStorage()
        sfile=fss.save(cimage.name,cimage)
        surl=fss.url(sfile)
        pac=Package(name=name,session=session,price=price,image=surl)
        pac.save()
        return redirect("/package/")
def editpackage(request,id):
    if request.method=="POST":
        name=request.POST.get('name')
        session=request.POST.get('session')
        price=request.POST.get('price')
        pac=Package.objects.get(pac_id=id)
        pac.name=name
        pac.session=session
        pac.price=price
        if len(request.FILES)>0:
            cimage=request.FILES['image']
            fss=FileSystemStorage()
            sfile=fss.save(cimage.name,cimage)
            surl=fss.url(sfile)
            pac.image=surl
        pac.save()
        return redirect("/package/")
    pac=Package.objects.get(pac_id=id)
    return render(request,"admin/package/editpackage.html",{"pac":pac})

def deletepackage(request,id):
    pac=Package.objects.get(pac_id=id)
    pacd=PackageDetail.objects.filter(pac=pac)
    pacd.delete()
    pac.delete()
    return redirect("/package/")

#Package Detail

def packagedetail(request,id):
    if request.session.has_key('aid')==False:
        return redirect("/login/")
    pac=Package.objects.get(pac_id=id)
    pacd=PackageDetail.objects.filter(pac=pac)
    ser=Service.objects.all()
    return render(request,"admin/packagedetail/packagedetail.html",{"pacd":pacd,"ser":ser,"pac":pac})
def addpackagedetail(request,id):
    if request.method=="POST":
        name=request.POST.get("name")
        qty=request.POST.get("qty")
        sobj=Service.objects.get(ser_id=name)
        pac=Package.objects.get(pac_id=id)
        pacd=PackageDetail(pac=pac,ser=sobj,quantitty=qty)
        pacd.save()
        return redirect("/packagedetail/"+str(id)+"/")
def editpackagedetail(request,id):
    if request.method=="POST":
        name=request.POST.get('name')
        qty=request.POST.get('qty')
        sobj=Service.objects.get(ser_id=name)
        pacd=PackageDetail.objects.get(pac_d_id=id)
        pacd.ser=sobj
        pacd.quantitty=qty
        pacd.save()
        return redirect("/packagedetail/"+str(pacd.pac.pac_id)+"/")
    pacd=PackageDetail.objects.get(pac_d_id=id)
    ser=Service.objects.all()
    return render(request,"admin/packagedetail/editpackagedetail.html",{"pacd":pacd,"ser":ser})
    
def deletepackagedetail(request,id):
    pacd=PackageDetail.objects.get(pac_d_id=id)
    pacd.delete()
    return redirect("/packagedetail/"+str(pacd.pac.pac_id)+"/")

#Invoice

def invoice(request):
    if request.session.has_key('aid')==False:
        return redirect("/login/")
    invo=Invoice.objects.all()
    app=Appointment.objects.all()
    offer=Offer.objects.all()
    return render(request,"admin/invoice/invoice.html",{"invo":invo,"app":app,"offer":offer})
def addinvoice(request):
    if request.method=="POST":
        cust=request.POST.get("cname")
        date=request.POST.get("date")
        cobj=Appointment.objects.get(app_id=cust)
        invo=Invoice(app=cobj,date=date,amount=00,net_price=00)
        invo.save()
        return redirect("/invoice/")
def editinvoice(request,id):
    if request.method=="POST":
        cust=request.POST.get('cname')
        price=request.POST.get('price')
        amount=request.POST.get('amount')
        date=request.POST.get('date')
        cobj=Customer.objects.get(cust_id=cust)
        invo=Invoice.objects.get(inv_id=id)
        invo.cust=cobj
        invo.net_price=price
        invo.amount=amount
        invo.date=date
        invo.save()
        return redirect("/invoice/")
    invo=Invoice.objects.get(inv_id=id)
    cust=Customer.objects.all()
    return render(request,"admin/invoice/editinvoice.html",{"invo":invo,"cust":cust})


#Invoice Detail

def invoicedetail(request,id):
    if request.session.has_key('aid')==False:
        return redirect("/login/")
    invo=Invoice.objects.get(inv_id=id)
    invod=InvoiceDetail.objects.filter(inv_id=invo)
    appser=AppointmentServiceDetail.objects.all()
    apppac=AppointmentPackageDetail.objects.all()
    return render(request,"admin/invoicedetail/invoicedetail.html",{"invo":invo,"invod":invod,"appser":appser,"apppac":apppac}) 
def addinvoicedetail(request,id):
    if request.method=="POST":
        choice=request.POST.get("choice")
        #price=request.POST.get("price")
        if (choice=='serappointment'):
            serapp=request.POST.get("appser")
            invo=Invoice.objects.get(inv_id=id)
            sobj=AppointmentServiceDetail.objects.get(a_s_id=serapp)
            fobj=Appointment.objects.get(app_id=sobj.app.app_id)
            print(fobj)
            #offer=sobj.app.offer
            offer=fobj.offer
            print(offer)
            if offer == None:
                invo.net_price=invo.net_price+(sobj.ser.price*sobj.quantity)
                invo.save()
                invd=InvoiceDetail(inv_id=invo,app_ser=sobj,price=sobj.ser.price,quantity=sobj.quantity)
                invd.save()
                return redirect("/invoicedetail/"+str(id)+"/")
            else:
                #print(offer)
                invo.net_price=invo.net_price+(sobj.ser.price*sobj.quantity)
                disper=offer.discount_per
                if int(offer.min_amount)>invo.net_price:
                    dis=0
                else:
                    dis=int(invo.net_price)*int(disper)/100
                if dis>int(offer.max_discount):
                    dis=offer.max_discount
                    
                invo.offer_field=offer
                invo.discount=dis
                invo.amount=int(invo.net_price)-dis
                invo.save()
                invd=InvoiceDetail(inv_id=invo,app_ser=sobj,price=sobj.ser.price,quantity=sobj.quantity)
                invd.save()
                return redirect("/invoicedetail/"+str(id)+"/")
            # invd=InvoiceDetail(inv_id=invo,app_ser=sobj,price=sobj.ser.price,quantity=sobj.quantity)
            # invd.save()
            # return redirect("/invoicedetail/"+str(id)+"/")
        #elif (choice=='pacappointment'):
        else:
            pacapp=request.POST.get("apppac")
            invo=Invoice.objects.get(inv_id=id)
            pobj=AppointmentPackageDetail.objects.get(a_p_id=pacapp)
            fobj=Appointment.objects.get(app_id=pobj.app.app_id)
            offer=fobj.offer
            if offer == None:
                invo.net_price=invo.net_price+(pobj.pac.price*pobj.quantity)
                invo.save()
                invd=InvoiceDetail(inv_id=invo,app_pac_field=pobj,price=pobj.pac.price,quantity=pobj.quantity)
                invd.save()
                return redirect("/invoicedetail/"+str(id)+"/")
            else:
                invo.net_price=invo.net_price+(pobj.pac.price*pobj.quantity)
                disper=offer.discount_per
                if int(offer.min_amount)>invo.net_price:
                    dis=0
                else:
                    dis=int(invo.net_price)*int(disper)/100
                if dis>int(offer.max_discount):
                    dis=offer.max_discount
                    
                invo.offer_field=offer
                invo.discount=dis
                invo.amount=int(invo.net_price)-dis
                invo.save()
                invd=InvoiceDetail(inv_id=invo,app_pac_field=pobj,price=pobj.pac.price,quantity=pobj.quantity)
                invd.save()
                return redirect("/invoicedetail/"+str(id)+"/")
        # else:
        #     serapp=request.POST.get("appser")
        #     pacapp=request.POST.get("apppac")
        #     invo=Invoice.objects.get(inv_id=id)
        #     sobj=AppointmentServiceDetail.objects.get(a_s_id=serapp)
        #     pobj=AppointmentPackageDetail.objects.get(a_p_id=pacapp)
        #     invod=InvoiceDetail(inv_id=invo,app_ser=sobj,app_pac_field=pobj,price=price)
        #     invod.save()
        #     return redirect("/invoicedetail/"+str(id)+"/")
def editinvoicedetail(request,id):
    if request.method=="POST":
        choice=request.POST.get("choice")
        #price=request.POST.get("price")
        if (choice=='serappointment'):
            appser=request.POST.get("appser")
            sobj=AppointmentServiceDetail.objects.get(a_s_id=appser)
            invod=InvoiceDetail.objects.get(inv_d_id=id)
            invod.app_ser=sobj
            invod.quantity=sobj.quantity
            invod.price=sobj.ser.price
            invod.save()
            return redirect("/invoicedetail/"+str(invod.inv_id.inv_id)+"/")
        else:
            pacapp=request.POST.get("apppac")
            pobj=AppointmentPackageDetail.objects.get(a_p_id=apppac)
            invod=InvoiceDetail.objects.get(inv_d_id=id)
            invod.app_pac_field=pobj
            invod.price=pobj.pac.price
            invod.quantity=pobj.quantity
            invod.save()
            return redirect("/invoicedetail/"+str(invod.inv_id.inv_id)+"/")
        
        
        
    invod=InvoiceDetail.objects.get(inv_d_id=id)
    appser=AppointmentServiceDetail.objects.all()
    apppac=AppointmentPackageDetail.objects.all()
    return render(request,"admin/invoicedetail/editinvoicedetail.html",{"invod":invod,"appser":appser,"apppac":apppac})

#Employee Schedule

def employeeschedule(request):
    if request.session.has_key('aid')==False:
        return redirect("/login/")
    emps=EmployeeSchedule.objects.all()
    emp=Employee.objects.all()
    ser=Service.objects.all()
    app=Appointment.objects.all()
    return render(request,"admin/employeeschedule/employeeschedule.html",{"app":app,"emps":emps,"emp":emp,"ser":ser})
def addemployeeschedule(request):
    if request.method=="POST":
        emp=request.POST.get("emp")
        ser=request.POST.get("ser")
        app=request.POST.get("app")
        status=request.POST.get("status")
        eobj=Employee.objects.get(emp_id=emp)
        sobj=Service.objects.get(ser_id=ser)
        aobj=Appointment.objects.get(app_id=app)
        emps=EmployeeSchedule(emp=eobj,ser=sobj,app=aobj,status=status)
        emps.save()
        return redirect("/employeeschedule/")
def editemployeeschedule(request,id):
    if request.method=="POST":
        emp=request.POST.get("emp")
        ser=request.POST.get("ser")
        app=request.POST.get("app")
        status=request.POST.get("status")
        eobj=Employee.objects.get(emp_id=emp)
        sobj=Service.objects.get(ser_id=ser)
        aobj=Appointment.objects.get(app_id=app)
        emps=EmployeeSchedule.objects.get(emp_s_id=id)
        emps.emp=eobj
        emps.ser=sobj
        emps.app=aobj
        emps.status=status
        emps.save()
        return redirect("/employeeschedule/")
    emps=EmployeeSchedule.objects.get(emp_s_id=id)
    emp=Employee.objects.all()
    ser=Service.objects.all()
    app=Appointment.objects.all()
    return render(request,"admin/employeeschedule/editemployeeschedule.html",{"emps":emps,"emp":emp,"ser":ser,"app":app})
def deleteemployeeschedule(request,id):
    emps=EmployeeSchedule.objects.get(emp_s_id=id)
    emps.delete()
    return redirect("/employeeschedule/")  


#Employee

def employee(request):
    if request.session.has_key('aid')==False:
        return redirect("/login/")
    emp=Employee.objects.all()
    area=Area.objects.all()
    return render(request,"admin/employee/employee.html",{"emp":emp,"area":area})
def employeedetail(request,id):
    emp=Employee.objects.get(emp_id=id)
    return render(request,"admin/employee/employeedetail.html",{"emp":emp})
def addemployee(request):
    if request.method=="POST":
        name=request.POST.get("name")
        dob=request.POST.get("dob")
        gender=request.POST.get("gender")
        contactno=request.POST.get("contactno")
        address=request.POST.get("address")
        area=request.POST.get("area")
        email=request.POST.get("email")
        password=request.POST.get("password")
        joining=request.POST.get("joining")
        aobj=Area.objects.get(pincode=area)
        emp=Employee(name=name,dob=dob,gender=gender,contact_no=contactno,address=address,area=aobj,email_id=email,password=password,joining_date=joining)
        emp.save()
        return redirect("/employee/")
def deleteemployee(request,id):
    emp=Employee.objects.get(emp_id=id)
    emp.delete()
    return redirect("/employee/")
def editemployee(request,id):
    if request.method=="POST":
        contactno=request.POST.get("contactno")
        address=request.POST.get("address")
        area=request.POST.get("area")
        email=request.POST.get("email")
        status=request.POST.get("status")
        aobj=Area.objects.get(pincode=area)
        emp=Employee.objects.get(emp_id=id)
        emp.contact_no=contactno
        emp.address=address
        emp.area=aobj
        emp.status=status
        emp.email_id=email
        emp.save()
        return redirect("/employee/")
    emp=Employee.objects.get(emp_id=id)
    area=Area.objects.all()
    return render(request,"admin/employee/editemployee.html",{"area":area,"emp":emp})

#Payment

def payment(request):
    if request.session.has_key('aid')==False:
        return redirect("/login/")
    pay=Payment.objects.all()
    sell=SellOrder.objects.all()
    app=Appointment.objects.all()
    return render(request,"admin/customerpayment/customerpayment.html",{"pay":pay,"sell":sell,"app":app})
def addpayment(request):
    if request.method=="POST":
        date=request.POST.get("date")
        description=request.POST.get("description")
        choice=request.POST.get("choice")
        amount=request.POST.get("amount")
        status=request.POST.get("status")
        if (choice=='sellorder'):
            sname=request.POST.get("sname")
            sobj=SellOrder.objects.get(sell_id=sname)
            pay=Payment(date=date,sell_id=sobj,status=status,description=description)
            pay.save()
            return redirect("/payment/")
        elif (choice=='sappointment'):
            aname=request.POST.get("aname")
            aobj=Appointment.objects.get(app_id=aname)
            pay=Payment(date=date,app=aobj,status=status,description=description)
            pay.save()
            return redirect("/payment/")
        else:
            aname=request.POST.get("aname")
            aobj=Appointment.objects.get(app_id=aname)
            pay=Payment(date=date,app=aobj,status=status,description=description,amount=amount)
            pay.save()
            return redirect("/payment/")
        # else:
        #     sname=request.POST.get("sname")
        #     aname=request.POST.get("aname")
        #     sobj=SellOrder.objects.get(sell_id=sname)
        #     aobj=Appointment.objects.get(app_id=aname)
        #     pay=Payment(date=date,sell_id=sobj,app=aobj,status=status,description=description)
        #     pay.save()
        #     return redirect("/payment/")
def editpayment(request,id):
    if request.method=="POST":
        status=request.POST.get("status")
        description=request.POST.get("description")
        amount=request.POST.get("amount")
        pay=Payment.objects.get(p_id=id)
        pay.status=status
        pay.amount=amount
        pay.description=description
        pay.save()
        return redirect("/payment/")
    pay=Payment.objects.get(p_id=id)
    sell=SellOrder.objects.all()
    app=Appointment.objects.all()
    return render(request,"admin/customerpayment/editcustomerpayment.html",{"pay":pay,"sell":sell,"app":app})

def employeebase(request):
    if request.session.has_key('eid')==False:
        return redirect("/elogin/")
    id=request.session.get('eid')
    emp=Employee.objects.get(emp_id=id)
    return render(request,"employee/employeebase.html",{"emp":emp})

#-----------------------------------Employee-----------------------------------------------

#Employee Login

def elogin(request):
    if request.method=="POST":
        email=request.POST.get("email")
        pwd=request.POST.get("password")
        emps=Employee.objects.filter(email_id=email,password=pwd)
        for emp in emps:
            request.session['eid']=emp.emp_id
            emp.status="active"
            emp.save()
            return redirect("/dashboard1/")
        msg="Your Password is Wrong"     
        return render(request,"elogin.html",{"msg":msg})   
    msg=""
    return render(request,"elogin.html",{"msg":msg})

#logout

def emplogout(request):
    empobj=request.session['eid']
    empidobj=Employee.objects.get(emp_id=empobj)
    empidobj.status="Inactive"
    empidobj.save()
    msg1="You are successfully logout"
    logouts(request)
    return render(request,"elogin.html",{"msg1":msg1})
    

#Dashboard

def dashboard1(request):
    if request.session.has_key('eid')==False:
        return redirect("/elogin/")
    id=request.session.get('eid')
    emp=Employee.objects.get(emp_id=id)
    return render(request,"employee/dashboard.html",{"emp":emp})

# Employee

def emp(request):
    if request.session.has_key('eid')==False:
        return redirect("/elogin/")
    id=request.session.get('eid')
    emp=Employee.objects.get(emp_id=id)
    return render(request,"employee/profile.html",{"emp":emp})

#Employee Save

def employeesave(request,id):
    if request.method=="POST":
        password=request.POST.get("password")
        emp=Employee.objects.get(emp_id=id)
        if len(request.FILES)>0:
            cimage=request.FILES['image']
            fss=FileSystemStorage()
            sfile=fss.save(cimage.name,cimage)
            surl=fss.url(sfile)
            emp.profile_pic=surl
        emp.password=password
        emp.save()
        return redirect("/emp/")


#ServiceCategory

def sercat(request):
    if request.session.has_key('eid')==False:
        return redirect("/elogin/")
    ser=ServiceCategory.objects.all()
    return render(request,"employee/sercat.html",{"ser":ser})

#Service

def ser(request,id):
    if request.session.has_key('eid')==False:
        return redirect("/elogin/")
    sercat=ServiceCategory.objects.get(ser_cat_id=id)
    ser=Service.objects.filter(ser_cat=sercat)
    return render(request,"employee/ser.html",{"ser":ser,"sercat":sercat})

#Package

def pac(request):
    if request.session.has_key('eid')==False:
        return redirect("/elogin/")
    pac=Package.objects.all()
    return render(request,"employee/pac.html",{"pac":pac})

#PackageDetail

def pacd(request,id):
    if request.session.has_key('eid')==False:
        return redirect("/elogin/")
    pac=Package.objects.get(pac_id=id)
    pacd=PackageDetail.objects.filter(pac=pac)
    ser=Service.objects.all()
    return render(request,"employee/pacd.html",{"pacd":pacd,"ser":ser,"pac":pac})

#Appointment

def app(request):
    if request.session.has_key('eid')==False:
        return redirect("/elogin/")
    app=Appointment.objects.all()
    ser=AppointmentServiceDetail.objects.all()
    pac=AppointmentPackageDetail.objects.all()
    return render(request,"employee/app.html",{"app":app,"ser":ser,"pac":pac})

#Invoice

def inv(request):
    if request.session.has_key('eid')==False:
        return redirect("/elogin/")
    invo=Invoice.objects.all()
    app=Appointment.objects.all()
    offer=Offer.objects.all()
    return render(request,"employee/invoice.html",{"invo":invo,"app":app,"offer":offer})
def addinv(request):
    if request.method=="POST":
        cust=request.POST.get("cname")
        date=request.POST.get("date")
        cobj=Appointment.objects.get(app_id=cust)
        invo=Invoice(app=cobj,date=date,net_price=00,amount=00)
        invo.save()
        return redirect("/inv/")
def editinv(request,id):
    if request.method=="POST":
        cust=request.POST.get('cname')
        date=request.POST.get('date')
        cobj=Customer.objects.get(cust_id=cust)
        invo=Invoice.objects.get(inv_id=id)
        invo.cust=cobj
        invo.date=date
        invo.save()
        return redirect("/inv/")
    invo=Invoice.objects.get(inv_id=id)
    offer=Offer.objects.all()
    cust=Customer.objects.all()
    return render(request,"employee/editinvoice.html",{"invo":invo,"cust":cust,"offer":offer})


#Invoice Detail

def invd(request,id):
    if request.session.has_key('eid')==False:
        return redirect("/elogin/")
    invo=Invoice.objects.get(inv_id=id)
    invod=InvoiceDetail.objects.filter(inv_id=invo)
    appser=AppointmentServiceDetail.objects.all()
    apppac=AppointmentPackageDetail.objects.all()
    return render(request,"employee/invoicedetail.html",{"invo":invo,"invod":invod,"appser":appser,"apppac":apppac}) 
def addinvd(request,id):
    if request.method=="POST":
        choice=request.POST.get("choice")
        #price=request.POST.get("price")
        if (choice=='serappointment'):
            if (choice=='serappointment'):
                serapp=request.POST.get("appser")
                invo=Invoice.objects.get(inv_id=id)
                sobj=AppointmentServiceDetail.objects.get(a_s_id=serapp)
                fobj=Appointment.objects.get(app_id=sobj.app.app_id)
                print(fobj)
                #offer=sobj.app.offer
                offer=fobj.offer
                print(offer)
                if offer == None:
                    invo.net_price=invo.net_price+(sobj.ser.price*sobj.quantity)
                    invo.save()
                    invd=InvoiceDetail(inv_id=invo,app_ser=sobj,price=sobj.ser.price,quantity=sobj.quantity)
                    invd.save()
                    return redirect("/invd/"+str(id)+"/")
                else:
                #print(offer)
                    invo.net_price=invo.net_price+(sobj.ser.price*sobj.quantity)
                    disper=offer.discount_per
                    if int(offer.min_amount)>invo.net_price:
                        dis=0
                    else:
                        dis=int(invo.net_price)*int(disper)/100
                    if dis>int(offer.max_discount):
                        dis=offer.max_discount
                        
                    invo.offer_field=offer
                    invo.discount=dis
                    invo.amount=int(invo.net_price)-dis
                    invo.save()
                    invd=InvoiceDetail(inv_id=invo,app_ser=sobj,price=sobj.ser.price,quantity=sobj.quantity)
                    invd.save()
                    return redirect("/invd/"+str(id)+"/")
        else:
            pacapp=request.POST.get("apppac")
            invo=Invoice.objects.get(inv_id=id)
            pobj=AppointmentPackageDetail.objects.get(a_p_id=pacapp)
            fobj=Appointment.objects.get(app_id=pobj.app.app_id)
            offer=fobj.offer
            if offer == None:
                invo.net_price=invo.net_price+(pobj.pac.price*pobj.quantity)
                invo.save()
                invd=InvoiceDetail(inv_id=invo,app_pac_field=pobj,price=pobj.pac.price,quantity=pobj.quantity)
                invd.save()
                return redirect("/invd/"+str(id)+"/")
            else:
                invo.net_price=invo.net_price+(pobj.pac.price*pobj.quantity)
                disper=offer.discount_per
                if int(offer.min_amount)>invo.net_price:
                    dis=0
                else:
                    dis=int(invo.net_price)*int(disper)/100
                if dis>int(offer.max_discount):
                    dis=offer.max_discount
                    
                invo.offer_field=offer
                invo.discount=dis
                invo.amount=int(invo.net_price)-dis
                invo.save()
                invd=InvoiceDetail(inv_id=invo,app_pac_field=pobj,price=pobj.pac.price,quantity=pobj.quantity)
                invd.save()
                return redirect("/invd/"+str(id)+"/")

        # else:
        #     serapp=request.POST.get("appser")
        #     pacapp=request.POST.get("apppac")
        #     invo=Invoice.objects.get(inv_id=id)
        #     sobj=AppointmentServiceDetail.objects.get(a_s_id=serapp)
        #     pobj=AppointmentPackageDetail.objects.get(a_p_id=pacapp)
        #     invod=InvoiceDetail(inv_id=invo,app_ser=sobj,app_pac_field=pobj,price=price)
        #     invod.save()
        #     return redirect("/invd/"+str(id)+"/")
def editinvd(request,id):
    if request.method=="POST":
        choice=request.POST.get("choice")
        #price=request.POST.get("price")
        if (choice=='serappointment'):
            appser=request.POST.get("appser")
            sobj=AppointmentServiceDetail.objects.get(a_s_id=appser)
            invod=InvoiceDetail.objects.get(inv_d_id=id)
            invod.app_ser=sobj
            invod.quantity=sobj.quantity
            invod.price=sobj.ser.price
            invod.save()
            return redirect("/invd/"+str(invod.inv_id.inv_id)+"/")
        else:
            pacapp=request.POST.get("apppac")
            pobj=AppointmentPackageDetail.objects.get(a_p_id=apppac)
            invod=InvoiceDetail.objects.get(inv_d_id=id)
            invod.app_pac_field=pobj
            invod.price=pobj.pac.price
            invod.quantity=pobj.quantity
            invod.save()
            return redirect("/invd/"+str(invod.inv_id.inv_id)+"/")

    invod=InvoiceDetail.objects.get(inv_d_id=id)
    appser=AppointmentServiceDetail.objects.all()
    apppac=AppointmentPackageDetail.objects.all()
    return render(request,"employee/editinvoicedetail.html",{"invod":invod,"appser":appser,"apppac":apppac})

#Payment

def pay(request):
    if request.session.has_key('eid')==False:
        return redirect("/elogin/")
    pay=Payment.objects.all()
    sell=SellOrder.objects.all()
    app=Appointment.objects.all()
    return render(request,"employee/customerpayment.html",{"pay":pay,"sell":sell,"app":app})
def addpay(request):
    if request.session.has_key('eid')==False:
        return redirect("/elogin/")
    if request.method=="POST":
        date=request.POST.get("date")
        description=request.POST.get("description")
        choice=request.POST.get("choice")
        amount=request.POST.get("amount")
        status=request.POST.get("status")
        if (choice=='sellorder'):
            sname=request.POST.get("sname")
            sobj=SellOrder.objects.get(sell_id=sname)
            pay=Payment(date=date,sell_id=sobj,status=status,description=description)
            pay.save()
            return redirect("/pay/")
        elif (choice=='sappointment'):
            aname=request.POST.get("aname")
            aobj=Appointment.objects.get(app_id=aname)
            pay=Payment(date=date,app=aobj,status=status,description=description)
            pay.save()
            return redirect("/pay/")
        else:
            aname=request.POST.get("aname")
            aobj=Appointment.objects.get(app_id=aname)
            pay=Payment(date=date,app=aobj,status=status,description=description,amount=amount)
            pay.save()
            return redirect("/pay/")
def editpay(request,id):
    if request.session.has_key('eid')==False:
        return redirect("/elogin/")
    if request.method=="POST":
        status=request.POST.get("status")
        description=request.POST.get("description")
        amount=request.POST.get("amount")
        pay=Payment.objects.get(p_id=id)
        pay.status=status
        pay.amount=amount
        pay.description=description
        pay.save()
        return redirect("/pay/")
    pay=Payment.objects.get(p_id=id)
    sell=SellOrder.objects.all()
    app=Appointment.objects.all()
    return render(request,"employee/editcustomerpayment.html",{"pay":pay,"sell":sell,"app":app})

#EmployeeSchedule

def employeeschedule1(request):
    if request.session.has_key('eid')==False:
        return redirect("/elogin/")
    id=request.session.get('eid')
    emp=Employee.objects.get(emp_id=id)
    emps=EmployeeSchedule.objects.filter(emp=emp)
    return render(request,"employee/employeeschedule.html",{"emps":emps})


 
#---------------------------------Customer----------------------------------------

def customerbase(request):
    return render(request,"customer/customerbase.html")

def clogin(request):
    if request.session.has_key('cid')==False:
        status="0"
    else:
        status="1"
    if request.method=="POST":
        email=request.POST.get("email")
        pwd=request.POST.get("password")
        cust=Customer.objects.filter(email_id=email,password=pwd)
        for cust in cust:
            request.session['cid']=cust.cust_id
            cust.status="Active"
            cust.save()
            return redirect("/home/")
        msg="Your Password is Wrong"
        return render(request,"customer/login.html",{"msg":msg,"status":status})
    msg=""
    return render(request,"customer/login.html",{"msg":msg,"status":status})

#logout

def custlogout(request):
    if request.session.has_key('cid')==False:
        status="0"
    else:
        status="1"
    custobj=request.session['cid']
    custidobj=Customer.objects.get(cust_id=custobj)
    custidobj.status="Inactive"
    custidobj.save()
    msg1="You are successfully logout"
    logouts(request)
    return render(request,"customer/login.html",{"msg1":msg1,"status":status})

#Registration

def registration(request):
    if request.session.has_key('cid')==False:
        status="0"
    else:
        status="1"
    if request.method=="POST":
        name=request.POST.get("name")
        dob=request.POST.get("dob")
        gender=request.POST.get("gender")
        contactno=request.POST.get("contactno")
        email=request.POST.get("email")
        password=request.POST.get("password")
        area=request.POST.get("area")
        aobj=Area.objects.get(pincode=area)
        cust=Customer(name=name,dob=dob,gender=gender,contact_no=contactno,email_id=email,area=aobj,password=password,status='Active')
        cust.save()
        return redirect("/clogin/")
    area=Area.objects.all()
    return render(request,"customer/registration.html",{"area":area,"status":status})

#Search Product Category

def searchcat(request,id):
    if request.session.has_key('cid')==False:
        status="0"
    else:
        status="1"
    procat1=ProductCategory.objects.get(pro_cat_id=id)
    pro=Product.objects.filter(pro_cat=procat1)
    prod=ProductDetail.objects.all()
    procat=ProductCategory.objects.all()
    ser=ServiceCategory.objects.all()
    return render(request,"customer/searchproduct.html",{"prod":prod,"pro":pro,"procat":procat,"ser":ser,"status":status})

#Search Service Category

def searchservice(request,id):
    if request.session.has_key('cid')==False:
        status="0"
    else:
        status="1"
    sercat1=ServiceCategory.objects.get(ser_cat_id=id)
    ser1=Service.objects.filter(ser_cat=sercat1)
    procat=ProductCategory.objects.all()
    ser=ServiceCategory.objects.all()
    return render(request,"customer/searchservice.html",{"procat":procat,"ser":ser,"ser1":ser1,"status":status})

#MyProfile

def myprofile(request):
    if request.session.has_key('cid')==False:
        status="0"
    else:
        status="1"
    if request.session.has_key('cid')==False:
        return redirect("/clogin/")
    id=request.session.get('cid')
    cust=Customer.objects.get(cust_id=id)
    area=Area.objects.all()
    procat=ProductCategory.objects.all()
    ser=ServiceCategory.objects.all()
    return render(request,"customer/myprofile.html",{"cust":cust,"area":area,"procat":procat,"ser":ser,"status":status})

#Edit Customer Detail

def custsave(request,id):
    if request.method=="POST":
        name=request.POST.get("name")
        dob=request.POST.get("dob")
        contactno=request.POST.get("contactno")
        email=request.POST.get("email")
        password=request.POST.get("password")
        address=request.POST.get("address")
        area=request.POST.get("area")
        aobj=Area.objects.get(pincode=area)
        cust=Customer.objects.get(cust_id=id)
        cust.name=name
        cust.dob=dob
        cust.address=address
        cust.contact_no=contactno
        cust.email_id=email
        cust.password=password
        cust.area=aobj

        if len(request.FILES)>0:
            cimage=request.FILES['image']
            fss=FileSystemStorage()
            sfile=fss.save(cimage.name,cimage)
            surl=fss.url(sfile)
            cust.profile_pic=surl
        cust.save()
        return redirect("/myprofile/")


#About us

def aboutus(request):
    if request.session.has_key('cid')==False:
        status="0"
    else:
        status="1"
    procat=ProductCategory.objects.all()
    ser=ServiceCategory.objects.all()
    return render(request,"customer/aboutus.html",{"procat":procat,"ser":ser,"status":status})

#HomePage

def home(request):
    if request.session.has_key('cid')==False:
        status="0"
    else:
        status="1"
    procat=ProductCategory.objects.all()
    ser=ServiceCategory.objects.all()
    return render(request,"customer/home.html",{"procat":procat,"ser":ser,"status":status})


#MyAppointment

def myappointment(request):
    if request.session.has_key('cid')==False:
        status="0"
    else:
        status="1"
    if request.session.has_key('cid')==False:
        return redirect("/clogin/")
    id=request.session.get('cid')
    cust=Customer.objects.get(cust_id=id)
    app=Appointment.objects.filter(cust=cust)
    sapp=AppointmentServiceDetail.objects.all()
    papp=AppointmentPackageDetail.objects.all()
    procat=ProductCategory.objects.all()
    ser=ServiceCategory.objects.all()
    return render(request,"customer/myappointment.html",{"app":app,"sapp":sapp,"papp":papp,"procat":procat,"ser":ser,"status":status})

#MyOrder

def myorder(request):
    if request.session.has_key('cid')==False:
        status="0"
    else:
        status="1"
    if request.session.has_key('cid')==False:
        return redirect("/clogin/")
    id=request.session.get('cid')
    cust=Customer.objects.get(cust_id=id)
    sell=SellOrder.objects.filter(cust=cust)
    selld=SellOrderDetail.objects.all()
    procat=ProductCategory.objects.all()
    ser=ServiceCategory.objects.all()
    return render(request,"customer/myorder.html",{"selld":selld,"sell":sell,"procat":procat,"ser":ser,"status":status})

#Offer

def offer1(request):
    if request.session.has_key('cid')==False:
        status="0"
    else:
        status="1"
    offer=Offer.objects.all()
    procat=ProductCategory.objects.all()
    ser=ServiceCategory.objects.all()
    return render(request,"customer/offer.html",{"offer":offer,"procat":procat,"ser":ser,"status":status})

#Service 

def service1(request):
    if request.session.has_key('cid')==False:
        status="0"
    else:
        status="1"
    ser1=Service.objects.all()
    procat=ProductCategory.objects.all()
    ser=ServiceCategory.objects.all()
    return render(request,"customer/service.html",{"ser":ser,"procat":procat,"ser1":ser1,"status":status})

#ServiceDetail

def servicedetail1(request,id):
    if request.session.has_key('cid')==False:
        status="0"
    else:
        status="1"
    ser1=Service.objects.get(ser_id=id)
    sercart=Servicecart.objects.filter(service=ser1)
    procat=ProductCategory.objects.all()
    ser=ServiceCategory.objects.all()
    oldqty=0
    for i in sercart:
        oldqty=oldqty+int(i.quantity)
    if oldqty==0:
        oldqty=1
    return render(request,"customer/servicedetail.html",{"ser1":ser1,"oldqty":oldqty,"procat":procat,"ser":ser,"status":status})

#Save ServiceCart

def saveservicecart(request,id):
    if request.session.has_key('cid')==False:
        status="0"
    else:
        status="1"
    if request.session.has_key('cid')==False:
        return redirect("/clogin/")
    if request.method=='POST':
        sid=Service.objects.get(ser_id=id)
        cuid=request.session.get('cid')
        cid=Customer.objects.get(cust_id=cuid)
        quantity=request.POST.get("quantity")
        price=request.POST.get("price")
        oldqty=0
        if quantity == '0':
            msg="Please select quantity of Service"
            if oldqty==0:
                oldqty=0
            return render(request,"customer/servicedetail.html",{"ser1":sid,"msg":msg,"oldqty":oldqty})
            #return redirect("/servicedetail1/"+str(id)+"/")
        amount=int(quantity)*int(price)
        sercart=Servicecart(cust=cid,price=price,total_amount=amount,service=sid,quantity=quantity)
        sercart.save()
        return redirect("/service1/")


#ServiceCart

def servicecart(request):
    if request.session.has_key('cid')==False:
        status="0"
    else:
        status="1"
    if request.session.has_key('cid')==False:
        return redirect("/clogin/")
    id=request.session.get('cid')
    cid=Customer.objects.get(cust_id=id)
    sercart=Servicecart.objects.filter(cust=cid)
    sum=0
    for c in sercart:
        sum=sum+int(c.total_amount)
    if request.method=='POST':
        sercartobj=Servicecart.objects.filter(cust=cid)
        dt=request.POST.get("datetime")
        print(dt[:10])
        dt2=datetime.datetime.strptime(dt[:10], "%Y-%m-%d")
        print(type(dt2))
        cd=datetime.datetime.today()
        print(cd)
        if dt2>datetime.datetime.today():
            app=Appointment(cust=cid,datetime=dt)
            app.save()
            for i in sercartobj:
                ser=i.service
                pac=i.package
                qty=i.quantity
                if i.service:
                    serapp=AppointmentServiceDetail(app=app,quantity=qty,ser=ser,status="Pending")
                    serapp.save()
                if i.package:
                    pacapp=AppointmentPackageDetail(app=app,quantity=qty,pac=pac,status="Pending")
                    pacapp.save()
                if i.service and i.package:
                    serapp=AppointmentServiceDetail(app=app,quantity=qty,ser=ser,status="Pending")
                    serapp.save()
                    pacapp=AppointmentPackageDetail(app=app,quantity=qty,pac=pac,status="Pending")
                    pacapp.save()
                
            for i in sercartobj:
                i.delete()
            return redirect("/service1/")
        msg="Please select valid date"
        return render(request,"customer/servicecart.html",{"msg3":msg,"sercart":sercart,"total":sum,"status":status})
        
    procat=ProductCategory.objects.all()
    ser=ServiceCategory.objects.all()
    return render(request,"customer/servicecart.html",{"sercart":sercart,"total":sum,"procat":procat,"ser":ser,"status":status})

def servicecart1(request,id):
    if request.session.has_key('cid')==False:
        status="0"
    else:
        status="1"
    if request.session.has_key('cid')==False:
        return redirect("/clogin/")
    cuid=request.session.get('cid')
    cid=Customer.objects.get(cust_id=cuid)
    offer=Offer.objects.get(offer_id=id)
    sercart=Servicecart.objects.filter(cust=cid)
    sum=0
    for c in sercart:
        sum=sum+int(c.total_amount)
    discount=0
    offer=Offer.objects.get(offer_id=id)
    if int(sum)<int(offer.min_amount):
        msg2="Minimum amount should be 400"
        return render(request,"customer/servicecart1.html",{"msg2":msg2,"sercart":sercart,"total":sum,"offer":discount,"offer1":offer,"status":status})

    if int(sum)>int(offer.min_amount):
        discount=sum*int(offer.discount_per)/100
        if discount>offer.max_discount:
            discount=offer.max_discount
    print(discount)
    totalamount=sum-discount
    if request.method=='POST':
        sercartobj=Servicecart.objects.filter(cust=cid)
        offer1=Offer.objects.get(offer_id=id)
        dt=request.POST.get("datetime")
        print(dt[:10])
        dt2=datetime.datetime.strptime(dt[:10], "%Y-%m-%d")
        print(type(dt2))
        cd=datetime.datetime.today()
        print(cd)
        # if dt2<datetime.datetime.today():
            

        if dt2>datetime.datetime.today():
        
            app=Appointment(cust=cid,datetime=dt,offer=offer1)
            app.save()
            for i in sercartobj:
                ser=i.service
                pac=i.package
                qty=i.quantity
                if i.service:
                    serapp=AppointmentServiceDetail(app=app,quantity=qty,ser=ser,status="Pending")
                    serapp.save()
                if i.package:
                    pacapp=AppointmentPackageDetail(app=app,quantity=qty,pac=pac,status="Pending")
                    pacapp.save()
                if i.service and i.package:
                    serapp=AppointmentServiceDetail(app=app,quantity=qty,ser=ser,status="Pending")
                    serapp.save()
                    pacapp=AppointmentPackageDetail(app=app,quantity=qty,pac=pac,status="Pending")
                    pacapp.save()
                
            for i in sercartobj:
                i.delete()
            return redirect("/service1/")
        msg3="Please select valid date"
        return render(request,"customer/servicecart1.html",{"msg3":msg3,"sercart":sercart,"total":sum,"offer":discount,"offer1":offer,"totalamount":totalamount,"status":status})
    
    procat=ProductCategory.objects.all()
    ser=ServiceCategory.objects.all()
    return render(request,"customer/servicecart1.html",{"sercart":sercart,"total":sum,"offer":discount,"offer1":offer,"totalamount":totalamount,"procat":procat,"ser":ser,"status":status})

#service offer

def saveoffer1(request):
    if request.session.has_key('cid')==False:
        status="0"
    else:
        status="1"
    if request.session.has_key('cid')==False:
        return redirect("/clogin/")
    id=request.session.get('cid')
    cid=Customer.objects.get(cust_id=id)
    sercart=Servicecart.objects.filter(cust=cid)
    procat=ProductCategory.objects.all()
    ser=ServiceCategory.objects.all()
    sum=0
    for c in sercart:
        sum=sum+int(c.total_amount)
    if request.method=='POST':
        code=request.POST.get("code")
        offer=Offer.objects.filter(offer_code=code)
        for i in offer:
            if i.status == 'Active':
                return redirect("/servicecart1/"+str(i.offer_id)+"/")
            msg="Offer is Inactive"
            return render(request,"customer/servicecart.html",{"msg":msg,"sercart":sercart,"total":sum,"procat":procat,"ser":ser,"status":status})
        msg1="Enter Valid Offer code"
        return render(request,"customer/servicecart.html",{"msg":msg1,"sercart":sercart,"total":sum,"procat":procat,"ser":ser,"status":status})



#Package

def pac1(request):
    if request.session.has_key('cid')==False:
        status="0"
    else:
        status="1"
    pac=Package.objects.all()
    procat=ProductCategory.objects.all()
    ser=ServiceCategory.objects.all()
    return render(request,"customer/package.html",{"pac":pac,"procat":procat,"ser":ser,"status":status})

#PackageDetail

def pacd1(request,id):
    if request.session.has_key('cid')==False:
        status="0"
    else:
        status="1"
    pac=Package.objects.get(pac_id=id)
    pacd=PackageDetail.objects.filter(pac=pac)
    sercart=Servicecart.objects.filter(package=pac)
    procat=ProductCategory.objects.all()
    ser=ServiceCategory.objects.all()
    oldqty=0
    for i in sercart:
        oldqty=oldqty+int(i.quantity)
    if oldqty==0:
        oldqty=1
    return render(request,"customer/packagedetail.html",{"pacd":pacd,"pac":pac,"oldqty":oldqty,"procat":procat,"ser":ser,"status":status})

#Save PackageCart

def savepackagecart(request,id):
    if request.session.has_key('cid')==False:
        return redirect("/clogin/")
    if request.method=='POST':
        pid=Package.objects.get(pac_id=id)
        cuid=request.session.get('cid')
        cid=Customer.objects.get(cust_id=cuid)
        quantity=request.POST.get("quantity")
        if quantity == '0':
            #return redirect("/pacd1/"+str(id)+"/")
            msg="Please select quantity of Package"
            pacd=PackageDetail.objects.filter(pac=pid)
            oldqty=0
            if oldqty==0:
                oldqty=0
            return render(request,"customer/packagedetail.html",{"pac":pid,"msg":msg,"pacd":pacd,"oldqty":oldqty})
        price=request.POST.get("price")
        amount=int(quantity)*int(price)
        sercart=Servicecart(cust=cid,price=price,total_amount=amount,package=pid,quantity=quantity)
        sercart.save()
        return redirect("/pac1/")

#Products

def product1(request):
    if request.session.has_key('cid')==False:
        status="0"
    else:
        status="1"
    pro=ProductDetail.objects.all()
    procat=ProductCategory.objects.all()
    ser=ServiceCategory.objects.all()
    return render(request,"customer/product.html",{"pro":pro,"procat":procat,"ser":ser,"status":status})

#ProductDetail

def productdetail1(request,id):
    if request.session.has_key('cid')==False:
        status="0"
    else:
        status="1"
    prod=ProductDetail.objects.get(pro_d_id=id)
    procart=Productcart.objects.filter(pro_d=prod)
    procat=ProductCategory.objects.all()
    ser=ServiceCategory.objects.all()
    oldqty=0
    for p in procart:
        oldqty=oldqty+int(p.quantity)
    if oldqty==0:
        oldqty=1
    
    return render(request,"customer/productdetail.html",{"prod":prod,"oldqty":oldqty,"procat":procat,"ser":ser,"status":status})

#ProductCart

def productcart(request):
    if request.session.has_key('cid')==False:
        status="0"
    else:
        status="1"
    if request.session.has_key('cid')==False:
        return redirect("/clogin/")
    id=request.session.get('cid')
    cid=Customer.objects.get(cust_id=id)
    
    charge=int(cid.area.delivery_charge)
    procart=Productcart.objects.filter(cust=cid)
    
    sum=0
    for c in procart:
        sum=sum+int(c.total_amount)
    totalamount=sum+charge
    if request.method=='POST':
        sellod=Productcart.objects.filter(cust=cid)
        netprice=request.POST.get("netprice")
        sello=SellOrder(cust=cid,date=date.today(),status="Pending",net_price=netprice,amount=totalamount,deliver_charge=charge)
        sello.save()
        for i in sellod:
            prod=i.pro_d
            qty=i.quantity
            price=i.price
            sellodobj=SellOrderDetail(sell=sello,pro_d=prod,quantity=qty,price=price)
            sellodobj.save()
            prodstocks=ProductStock.objects.filter(pro_d=prod,quantity__gt=0)
            ps=prodstocks[0]
            print(prodstocks)
            print(prodstocks[0].quantity)

            ps.quantity=int(ps.quantity)-int(qty)
            print(prodstocks[0].quantity,int(qty))
            ps.save()

        for i in sellod:
            i.delete()
        return redirect("/product1/")
    
    procat=ProductCategory.objects.all()
    ser=ServiceCategory.objects.all()

    return render(request,"customer/productcart.html",{"procart":procart,"total":sum,"charge":charge,"totalamount":totalamount,"procat":procat,"ser":ser,"status":status})

#saveproductcart

def saveproductcart(request,id):
    if request.session.has_key('cid')==False:
        return redirect("/clogin/")
    if request.method=='POST':
        pid=ProductDetail.objects.get(pro_d_id=id)
        cid=request.session.get('cid')
        cid=Customer.objects.get(cust_id=cid)
        quantity=request.POST.get("quantity")
        price=request.POST.get("price")
        if quantity == '0':
            #return redirect("/productdetail1/"+str(id)+"/")
            msg="Please Select Quantity of Product"
            return render(request,"customer/productdetail.html",{"msg":msg,"prod":pid})
        amount=int(quantity)*int(price)
        procart=Productcart(pro_d=pid,cust=cid,price=price,quantity=quantity,total_amount=amount)
        procart.save()
        return redirect("/product1/")

#saveoffer

def saveoffer(request):
    if request.session.has_key('cid')==False:
        status="0"
    else:
        status="1"
    if request.session.has_key('cid')==False:
        return redirect("/clogin/")
    id=request.session.get('cid')
    cid=Customer.objects.get(cust_id=id)
    procart=Productcart.objects.filter(cust=cid)
    procat=ProductCategory.objects.all()
    ser=ServiceCategory.objects.all()
    sum=0
    for c in procart:
        sum=sum+int(c.total_amount)
    charge=int(cid.area.delivery_charge)
    totalamount=sum+charge
    if request.method=='POST':
        code=request.POST.get("code")
        offer=Offer.objects.filter(offer_code=code)
        for i in offer:
            if i.status == 'Active':
                return redirect("/productcart1/"+str(i.offer_id)+"/")
            msg="Offer is Inactive"
            return render(request,"customer/productcart.html",{"msg":msg,"procart":procart,"charge":charge,"totalamount":totalamount,"total":sum,"procat":procat,"ser":ser,"status":status})
        msg1="Enter Valid Offer code"
        return render(request,"customer/productcart.html",{"msg":msg1,"procart":procart,"charge":charge,"totalamount":totalamount,"total":sum,"procat":procat,"ser":ser,"status":status})






def productcart1(request,id):
    if request.session.has_key('cid')==False:
        status="0"
    else:
        status="1"
    if request.session.has_key('cid')==False:
        return redirect("/clogin/")    
    cid=request.session.get('cid')
    cuid=Customer.objects.get(cust_id=cid)
    procart=Productcart.objects.filter(cust=cuid)
    charge=int(cuid.area.delivery_charge)
    sum=0
    discount=0
    for c in procart:
        sum=sum+int(c.total_amount)
    print (sum)
    offer=Offer.objects.get(offer_id=id)
    if int(sum)>int(offer.min_amount):
        discount=sum*int(offer.discount_per)/100
        if discount>offer.max_discount:
            discount=offer.max_discount
    print(discount)
    totalamount=sum-discount+charge
    if request.method=='POST':
        procart=Productcart.objects.filter(cust=cuid)
        # netprice=request.POST.get("netprice")
        # offer=Offer.objects.get(offer_id=id)
        # discount=request.POST.get("offer")
        # charge=request.POST.get("charge")
        # totalamount=request.POST.get("totalamount")
        sello=SellOrder(cust=cuid,date=date.today(),status="Pending",amount=totalamount,net_price=sum,offer_field=offer,deliver_charge=charge,discount=discount)
        sello.save()
        for i in procart:
            prod=i.pro_d
            qty=i.quantity
            price=i.price
            sellodobj=SellOrderDetail(sell=sello,pro_d=prod,quantity=qty,price=price)
            sellodobj.save()
            prodstocks=ProductStock.objects.filter(pro_d=prod,quantity__gt=0)
            ps=prodstocks[0]
            print(prodstocks)
            print(prodstocks[0].quantity)

            ps.quantity=int(ps.quantity)-int(qty)
            print(prodstocks[0].quantity,int(qty))
            ps.save()

        for i in procart:
            i.delete()
        return redirect("/product1/")
    procat=ProductCategory.objects.all()
    ser=ServiceCategory.objects.all()
    
    return render(request,"customer/productcart1.html",{"procart":procart,"total":sum,"offer":discount,"offer1":offer,"charge":charge,"totalamount":totalamount,"procat":procat,"ser":ser,"status":status})

def remove(request,id):
    procart=Productcart.objects.get(procart_id=id)
    procart.delete()
    return redirect("/productcart/")

def remove1(request,id):
    sercart=Servicecart.objects.get(sercart_id=id)
    sercart.delete()
    return redirect("/servicecart/")
            


#Checkout

def checkout(request):
    return render(request,"customer/checkout.html") 

#My Invoices
def myinvoices(request):
    if request.session.has_key('cid')==False:
        status="0"
    else:
        status="1"
    if request.session.has_key('cid')==False:
        return redirect("/clogin/")    
    cid=request.session.get('cid')
    cuid=Customer.objects.get(cust_id=cid)
    appobj=Appointment.objects.filter(cust=cuid)
    #print(app)
    invo=Invoice.objects.filter(app__in=appobj)
    invod=InvoiceDetail.objects.all()
    procat=ProductCategory.objects.all()
    ser=ServiceCategory.objects.all()
    # pay=Payment.objects.filter(inv__in=invo)
    # print(pay)
    return render(request,"customer/myinvoices.html",{"invo":invo,"invod":invod,"procat":procat,"ser":ser,"status":status})

#my invoice

def myinvoice(request,id):
    if request.session.has_key('cid')==False:
        status="0"
    else:
        status="1"
    if request.session.has_key('cid')==False:
        return redirect("/clogin/")    
    cid=request.session.get('cid')
    cuid=Customer.objects.get(cust_id=cid)
    invo=Invoice.objects.get(inv_id=id)
    invod=InvoiceDetail.objects.filter(inv_id=invo)
    return render(request,"customer/myinvoice.html",{"invo":invo,"invod":invod,"status":status})

#Order Invoices
def orderinvoices(request):
    if request.session.has_key('cid')==False:
        status="0"
    else:
        status="1"
    if request.session.has_key('cid')==False:
        return redirect("/clogin/")    
    cid=request.session.get('cid')
    cuid=Customer.objects.get(cust_id=cid)
    sell=SellOrder.objects.filter(cust=cuid)
    selld=SellOrderDetail.objects.all()
    charge=int(cuid.area.delivery_charge)
    procat=ProductCategory.objects.all()
    ser=ServiceCategory.objects.all()
    return render(request,"customer/orderinvoices.html",{"sell":sell,"selld":selld,"procat":procat,"ser":ser,"charge":charge,"status":status})

#Order Invoice

def orderinvoice(request,id):
    if request.session.has_key('cid')==False:
        status="0"
    else:
        status="1"
    if request.session.has_key('cid')==False:
        return redirect("/clogin/")    
    cid=request.session.get('cid')
    cuid=Customer.objects.get(cust_id=cid)
    sell=SellOrder.objects.get(sell_id=id)
    selld=SellOrderDetail.objects.filter(sell=sell)
    return render(request,"customer/orderinvoice.html",{"sell":sell,"selld":selld,"status":status})


#=======================================Reports============================================

#Product

def productdetailrpt1(request):
    if request.session.has_key('aid')==False:
        return redirect("/login/")
    brand=Brand.objects.all()
    product=Product.objects.all()
    procat=ProductCategory.objects.all()
    return render(request,"admin/report/productdetailrpt1.html",{"brand":brand,"product":product,"procat":procat})

def productdetailrpt(request):
    if request.method=='POST':
        choice=request.POST.get("choice")
        if (choice == 'brand'):
            brand=request.POST.get("brand")
            bid=Brand.objects.get(brand_id=brand)
            pro=Product.objects.filter(brand=bid)
            prod=ProductDetail.objects.filter(pro__in=pro)
            return render(request,"admin/report/productdetailrpt.html",{"prod":prod})
        if (choice == 'productcategory'):
            procat1=request.POST.get('procat')
            procatid=ProductCategory.objects.get(pro_cat_id=procat1)
            pid=Product.objects.filter(pro_cat=procatid)
            prod=ProductDetail.objects.filter(pro__in=pid)
            return render(request,"admin/report/productdetailrpt.html",{"prod":prod})
        if (choice == 'product'):
            product=request.POST.get('product')
            pid=Product.objects.get(pro_id=product)
            prod=ProductDetail.objects.filter(pro=pid)
            return render(request,"admin/report/productdetailrpt.html",{"prod":prod})
    prod=ProductDetail.objects.all()
    return render(request,"admin/report/productdetailrpt.html",{"prod":prod})

#SellOrder

def sellorderrpt1(request):
    if request.session.has_key('aid')==False:
        return redirect("/login/")
    sello=SellOrder.objects.all()
    cust=Customer.objects.all()
    return render(request,"admin/report/sellorder1.html",{"sello":sello,"cust":cust})

def sellorderrpt(request):
    if request.method=='POST':
        choice=request.POST.get("choice")
        if (choice == 'status'):
            status=request.POST.get("status")
            sell=SellOrder.objects.filter(status=status)
            selld=SellOrderDetail.objects.filter(sell__in=sell)
            return render(request,"admin/report/sellorder.html",{"selld":selld})
        if (choice == 'date'):
            sdate=request.POST.get("sdate")
            edate=request.POST.get("edate")
            result=SellOrder.objects.filter(date__gte=sdate, date__lte=edate)
            # result=SellOrder.objects.raw('select * from SellOrder where date between "'+sdate+'" and "'+edate+'"')
            print(result)
            #sell=SellOrder.objects.filter(date=result)
            #selld=SellOrderDetail.objects.filter(sell__in=sell)
            return render(request,"admin/report/sellorderdate.html",{"selld":result})
        if (choice == 'cust'):
            cust=request.POST.get("cust")
            sell=SellOrder.objects.filter(cust=cust)
            selld=SellOrderDetail.objects.filter(sell__in=sell)
            total=0
            for i in sell:
                if i.amount == None:
                    total=int(total)+int(i.net_price)
                else:
                    total=int(total)+int(i.amount)
            return render(request,"admin/report/customersellorder.html",{"selld":selld,"total":total})
    selld=SellOrderDetail.objects.all()
    return render(request,"admin/report/sellorder.html",{"selld":selld})

#Appointment

def appointmentrpt1(request):
    if request.session.has_key('aid')==False:
        return redirect("/login/")
    cust=Customer.objects.all()
    return render(request,"admin/report/appointment1.html",{"cust":cust})

def appointmentdetailrpt(request):
    if request.method=='POST':
        choice=request.POST.get("choice")
        ch=request.POST.get("ch")
        if (ch == 'service'):
            status1="0"
            if (choice == 'status'):
                status=request.POST.get("status")
                appser=AppointmentServiceDetail.objects.filter(status=status)
                return render(request,"admin/report/appointmentdetail.html",{"appser":appser,"status":status1})
        else:
            status1="1"
            if (choice == 'status'):
                status=request.POST.get("status")
                apppac=AppointmentPackageDetail.objects.filter(status=status)
                return render(request,"admin/report/appointmentdetail.html",{"apppac":apppac,"status":status1})
        if(choice == 'cust'):
            cust=request.POST.get("cust")
            app=Appointment.objects.filter(cust=cust)
            appser=AppointmentServiceDetail.objects.filter(app__in=app)
            apppac=AppointmentPackageDetail.objects.filter(app__in=app)
            inv=Invoice.objects.filter(app__in=app)
            total=0
            for i in inv:
                if i.amount == None:
                    total=int(total)+int(i.net_price)
                else:
                    total=int(total)+int(i.amount)
            return render(request,"admin/report/custappointment.html",{"appser":appser,"apppac":apppac,"total":total})
        if(choice == 'date'):
            sdate=request.POST.get("sdate")
            edate=request.POST.get("edate")
            result=Appointment.objects.filter(datetime__gte=sdate, datetime__lte=edate)
            print(result)
            return render(request,"admin/report/appointmentdate.html",{"app":result})
    appser=AppointmentServiceDetail.objects.all()
    return render(request,"admin/report/appointmentdetail.html",{"appser":appser})

#Services

def servicerpt1(request):
    if request.session.has_key('aid')==False:
        return redirect("/login/")
    ser=ServiceCategory.objects.all()
    return render(request,"admin/report/servicerpt1.html",{"ser":ser})
def servicerpt(request):
    if request.method=='POST':
        service=request.POST.get("service")
        ser=Service.objects.filter(ser_cat=service)
        return render(request,"admin/report/servicerpt.html",{"ser":ser})
    ser=Service.objects.all()
    return render(request,"admin/report/servicerpt.html",{"ser":ser})
    
