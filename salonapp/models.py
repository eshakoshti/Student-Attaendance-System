from django.db import models


class Admin(models.Model):
    admin_id = models.AutoField(db_column='Admin_id', primary_key=True)  # Field name made lowercase.
    email_id = models.CharField(db_column='Email_id', max_length=25)  # Field name made lowercase.
    password = models.CharField(max_length=15)
    profile_pic = models.CharField(max_length=80, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'admin'


class Appointment(models.Model):
    app_id = models.AutoField(db_column='App_id', primary_key=True)  # Field name made lowercase.
    cust = models.ForeignKey('Customer', models.DO_NOTHING, db_column='Cust_id')  # Field name made lowercase.
    datetime = models.DateTimeField(db_column='Datetime')  # Field name made lowercase.
    offer = models.ForeignKey('Offer', models.DO_NOTHING, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'appointment'


class AppointmentPackageDetail(models.Model):
    a_p_id = models.AutoField(db_column='A_P_id', primary_key=True)  # Field name made lowercase.
    app = models.ForeignKey(Appointment, models.DO_NOTHING, db_column='App_id')  # Field name made lowercase.
    pac = models.ForeignKey('Package', models.DO_NOTHING, db_column='Pac_id')  # Field name made lowercase.
    status = models.CharField(db_column='Status', max_length=11)  # Field name made lowercase.
    quantity = models.IntegerField()

    class Meta:
        managed = False
        db_table = 'appointment package detail'


class AppointmentServiceDetail(models.Model):
    a_s_id = models.AutoField(db_column='A_S_id', primary_key=True)  # Field name made lowercase.
    app = models.ForeignKey(Appointment, models.DO_NOTHING, db_column='App_id')  # Field name made lowercase.
    ser = models.ForeignKey('Service', models.DO_NOTHING, db_column='Ser_id')  # Field name made lowercase.
    status = models.CharField(db_column='Status', max_length=11)  # Field name made lowercase.
    quantity = models.IntegerField()

    class Meta:
        managed = False
        db_table = 'appointment service detail'


class Area(models.Model):
    pincode = models.AutoField(primary_key=True)
    name = models.CharField(db_column='Name', max_length=25)  # Field name made lowercase.
    city = models.ForeignKey('City', models.DO_NOTHING, db_column='City_id')  # Field name made lowercase.
    delivery_charge = models.IntegerField(db_column='delivery charge')  # Field renamed to remove unsuitable characters.
    servicable = models.IntegerField()

    class Meta:
        managed = False
        db_table = 'area'


class AuthGroup(models.Model):
    name = models.CharField(unique=True, max_length=150)

    class Meta:
        managed = False
        db_table = 'auth_group'


class AuthGroupPermissions(models.Model):
    id = models.BigAutoField(primary_key=True)
    group_id = models.IntegerField()
    permission_id = models.IntegerField()

    class Meta:
        managed = False
        db_table = 'auth_group_permissions'
        unique_together = (('group_id', 'permission_id'),)


class AuthPermission(models.Model):
    name = models.CharField(max_length=255)
    content_type_id = models.IntegerField()
    codename = models.CharField(max_length=100)

    class Meta:
        managed = False
        db_table = 'auth_permission'
        unique_together = (('content_type_id', 'codename'),)


class AuthUser(models.Model):
    password = models.CharField(max_length=128)
    last_login = models.DateTimeField(blank=True, null=True)
    is_superuser = models.IntegerField()
    username = models.CharField(unique=True, max_length=150)
    first_name = models.CharField(max_length=150)
    last_name = models.CharField(max_length=150)
    email = models.CharField(max_length=254)
    is_staff = models.IntegerField()
    is_active = models.IntegerField()
    date_joined = models.DateTimeField()

    class Meta:
        managed = False
        db_table = 'auth_user'


class AuthUserGroups(models.Model):
    id = models.BigAutoField(primary_key=True)
    user_id = models.IntegerField()
    group_id = models.IntegerField()

    class Meta:
        managed = False
        db_table = 'auth_user_groups'
        unique_together = (('user_id', 'group_id'),)


class AuthUserUserPermissions(models.Model):
    id = models.BigAutoField(primary_key=True)
    user_id = models.IntegerField()
    permission_id = models.IntegerField()

    class Meta:
        managed = False
        db_table = 'auth_user_user_permissions'
        unique_together = (('user_id', 'permission_id'),)


class Brand(models.Model):
    brand_id = models.AutoField(db_column='Brand_id', primary_key=True)  # Field name made lowercase.
    name = models.CharField(db_column='Name', max_length=25)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'brand'


class City(models.Model):
    city_id = models.AutoField(db_column='City_id', primary_key=True)  # Field name made lowercase.
    name = models.CharField(db_column='Name', max_length=25)  # Field name made lowercase.
    state = models.ForeignKey('State', models.DO_NOTHING, db_column='State_id')  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'city'


class Customer(models.Model):
    cust_id = models.AutoField(db_column='Cust_id', primary_key=True)  # Field name made lowercase.
    name = models.CharField(db_column='Name', max_length=25)  # Field name made lowercase.
    dob = models.DateField(db_column='DOB')  # Field name made lowercase.
    gender = models.CharField(db_column='Gender', max_length=6)  # Field name made lowercase.
    contact_no = models.CharField(db_column='Contact_no', max_length=10)  # Field name made lowercase.
    address = models.CharField(db_column='Address', max_length=80)  # Field name made lowercase.
    area = models.ForeignKey(Area, models.DO_NOTHING, db_column='Area_id')  # Field name made lowercase.
    email_id = models.CharField(db_column='Email_id', max_length=25)  # Field name made lowercase.
    profile_pic = models.CharField(db_column='Profile_pic', max_length=80, blank=True, null=True)  # Field name made lowercase.     
    password = models.CharField(db_column='Password', max_length=15)  # Field name made lowercase.
    status = models.CharField(db_column='Status', max_length=8)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'customer'


class DeliveryCharge(models.Model):
    d_ch_id = models.AutoField(db_column='D_Ch_id', primary_key=True)  # Field name made lowercase.
    bill_amount = models.IntegerField(db_column='Bill_Amount')  # Field name made lowercase.
    charge = models.IntegerField(db_column='Charge')  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'delivery charge'


class DjangoAdminLog(models.Model):
    action_time = models.DateTimeField()
    object_id = models.TextField(blank=True, null=True)
    object_repr = models.CharField(max_length=200)
    action_flag = models.PositiveSmallIntegerField()
    change_message = models.TextField()
    content_type_id = models.IntegerField(blank=True, null=True)
    user_id = models.IntegerField()

    class Meta:
        managed = False
        db_table = 'django_admin_log'


class DjangoContentType(models.Model):
    app_label = models.CharField(max_length=100)
    model = models.CharField(max_length=100)

    class Meta:
        managed = False
        db_table = 'django_content_type'
        unique_together = (('app_label', 'model'),)


class DjangoMigrations(models.Model):
    id = models.BigAutoField(primary_key=True)
    app = models.CharField(max_length=255)
    name = models.CharField(max_length=255)
    applied = models.DateTimeField()

    class Meta:
        managed = False
        db_table = 'django_migrations'


class DjangoSession(models.Model):
    session_key = models.CharField(primary_key=True, max_length=40)
    session_data = models.TextField()
    expire_date = models.DateTimeField()

    class Meta:
        managed = False
        db_table = 'django_session'


class Employee(models.Model):
    emp_id = models.AutoField(db_column='Emp_id', primary_key=True)  # Field name made lowercase.
    name = models.CharField(db_column='Name', max_length=25)  # Field name made lowercase.
    dob = models.DateField(db_column='DOB')  # Field name made lowercase.
    gender = models.CharField(db_column='Gender', max_length=6)  # Field name made lowercase.
    contact_no = models.CharField(db_column='Contact_no', max_length=10)  # Field name made lowercase.
    address = models.CharField(db_column='Address', max_length=80)  # Field name made lowercase.
    area = models.ForeignKey(Area, models.DO_NOTHING, db_column='Area_id')  # Field name made lowercase.
    email_id = models.CharField(db_column='Email_id', max_length=25)  # Field name made lowercase.
    joining_date = models.DateField(db_column='Joining_Date')  # Field name made lowercase.
    profile_pic = models.CharField(db_column='Profile_pic', max_length=80, blank=True, null=True)  # Field name made lowercase.     
    password = models.CharField(db_column='Password', max_length=15)  # Field name made lowercase.
    status = models.CharField(max_length=8)

    class Meta:
        managed = False
        db_table = 'employee'


class EmployeeSchedule(models.Model):
    emp_s_id = models.AutoField(db_column='Emp_S_id', primary_key=True)  # Field name made lowercase.
    emp = models.ForeignKey(Employee, models.DO_NOTHING, db_column='Emp_id')  # Field name made lowercase.
    ser = models.ForeignKey('Service', models.DO_NOTHING, db_column='Ser_id')  # Field name made lowercase.
    app = models.ForeignKey(Appointment, models.DO_NOTHING, db_column='App_id')  # Field name made lowercase.
    status = models.CharField(db_column='Status', max_length=11)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'employee schedule'


class Invoice(models.Model):
    inv_id = models.AutoField(db_column='Inv_id', primary_key=True)  # Field name made lowercase.
    app = models.ForeignKey(Appointment, models.DO_NOTHING, db_column='App_id')  # Field name made lowercase.
    date = models.DateField(db_column='Date')  # Field name made lowercase.
    net_price = models.IntegerField(db_column='Net_price', blank=True, null=True)  # Field name made lowercase.
    offer_field = models.ForeignKey('Offer', models.DO_NOTHING, db_column='Offer _id', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters. Field renamed because it ended with '_'.
    discount = models.IntegerField(db_column='Discount', blank=True, null=True)  # Field name made lowercase.
    amount = models.IntegerField(db_column='Amount', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'invoice'


class InvoiceDetail(models.Model):
    inv_d_id = models.AutoField(db_column='Inv_D_id', primary_key=True)  # Field name made lowercase.
    inv_id = models.ForeignKey(Invoice, models.DO_NOTHING, db_column='Inv-id')  # Field name made lowercase. Field renamed to remove unsuitable characters.
    app_ser = models.ForeignKey(AppointmentServiceDetail, models.DO_NOTHING, db_column='App_ser_id', blank=True, null=True)  # Field name made lowercase.
    app_pac_field = models.ForeignKey(AppointmentPackageDetail, models.DO_NOTHING, db_column='App_pac__id', blank=True, null=True)  # Field name made lowercase. Field renamed because it ended with '_'.
    quantity = models.IntegerField()
    price = models.IntegerField(db_column='Price')  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'invoice detail'


class Offer(models.Model):
    offer_id = models.AutoField(db_column='Offer_id', primary_key=True)  # Field name made lowercase.
    offer_code = models.CharField(db_column='Offer_Code', max_length=25)  # Field name made lowercase.
    discount_per = models.CharField(db_column='Discount_per', max_length=11)  # Field name made lowercase.
    min_amount = models.IntegerField(db_column='Min_Amount')  # Field name made lowercase.
    max_discount = models.IntegerField(db_column='Max_Discount')  # Field name made lowercase.
    status = models.CharField(db_column='Status', max_length=11)  # Field name made lowercase.
    image = models.CharField(max_length=80)

    class Meta:
        managed = False
        db_table = 'offer'


class Package(models.Model):
    pac_id = models.AutoField(db_column='Pac_id', primary_key=True)  # Field name made lowercase.
    name = models.CharField(db_column='Name', max_length=30)  # Field name made lowercase.
    session = models.IntegerField(db_column='Session')  # Field name made lowercase.
    price = models.IntegerField(db_column='Price')  # Field name made lowercase.
    image = models.CharField(max_length=80, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'package'


class PackageDetail(models.Model):
    pac_d_id = models.AutoField(db_column='Pac_D-id', primary_key=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    pac = models.ForeignKey(Package, models.DO_NOTHING, db_column='Pac_id')  # Field name made lowercase.
    ser = models.ForeignKey('Service', models.DO_NOTHING, db_column='Ser_id')  # Field name made lowercase.
    quantitty = models.CharField(db_column='Quantitty', max_length=11)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'package detail'


class Payment(models.Model):
    p_id = models.AutoField(db_column='P_id', primary_key=True)  # Field name made lowercase.
    date = models.DateField(db_column='Date')  # Field name made lowercase.
    status = models.CharField(db_column='Status', max_length=11)  # Field name made lowercase.
    sell_id = models.ForeignKey('SellOrder', models.DO_NOTHING, db_column='Sell-id', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    app = models.ForeignKey(Appointment, models.DO_NOTHING, blank=True, null=True)
    amount = models.IntegerField(blank=True, null=True)
    description = models.CharField(db_column='Description', max_length=50, blank=True, null=True)  # Field name made lowercase.     

    class Meta:
        managed = False
        db_table = 'payment'


class Product(models.Model):
    pro_id = models.AutoField(db_column='Pro_id', primary_key=True)  # Field name made lowercase.
    name = models.CharField(db_column='Name', max_length=25)  # Field name made lowercase.
    brand = models.ForeignKey(Brand, models.DO_NOTHING, db_column='Brand_id')  # Field name made lowercase.
    pro_cat = models.ForeignKey('ProductCategory', models.DO_NOTHING, db_column='Pro_Cat_id')  # Field name made lowercase.
    description = models.CharField(max_length=300, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'product'


class ProductDetail(models.Model):
    pro_d_id = models.AutoField(db_column='Pro_D_id', primary_key=True)  # Field name made lowercase.
    pro = models.ForeignKey(Product, models.DO_NOTHING, db_column='Pro_id')  # Field name made lowercase.
    quantity = models.CharField(db_column='Quantity', max_length=11)  # Field name made lowercase.
    price = models.IntegerField(db_column='Price')  # Field name made lowercase.
    image = models.CharField(db_column='Image', max_length=80)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'product  detail'


class ProductCategory(models.Model):
    pro_cat_id = models.AutoField(db_column='Pro_Cat_id', primary_key=True)  # Field name made lowercase.
    name = models.CharField(db_column='Name', max_length=25)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'product category'


class ProductStock(models.Model):
    stiock_id = models.AutoField(db_column='Stiock_id', primary_key=True)  # Field name made lowercase.
    pro_d = models.ForeignKey(ProductDetail, models.DO_NOTHING, db_column='Pro_D_id')  # Field name made lowercase.
    mfg_date = models.DateField(db_column='Mfg_Date')  # Field name made lowercase.
    exp_date = models.DateField(db_column='Exp_Date')  # Field name made lowercase.
    quantity = models.IntegerField(db_column='Quantity')  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'product stock'


class Productcart(models.Model):
    procart_id = models.AutoField(primary_key=True)
    pro_d = models.ForeignKey(ProductDetail, models.DO_NOTHING)
    cust = models.ForeignKey(Customer, models.DO_NOTHING)
    quantity = models.IntegerField()
    price = models.IntegerField()
    total_amount = models.IntegerField(db_column='total amount')  # Field renamed to remove unsuitable characters.
    image = models.CharField(max_length=80, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'productcart'


class PurchaseOrder(models.Model):
    pur_id = models.AutoField(db_column='Pur_id', primary_key=True)  # Field name made lowercase.
    date = models.DateField(db_column='Date')  # Field name made lowercase.
    sup = models.ForeignKey('Supplier', models.DO_NOTHING, db_column='Sup_id')  # Field name made lowercase.
    amount = models.IntegerField(db_column='Amount')  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'purchase order'


class PurchaseOrderDetail(models.Model):
    pur_d_id = models.AutoField(db_column='Pur_D_id', primary_key=True)  # Field name made lowercase.
    pur = models.ForeignKey(PurchaseOrder, models.DO_NOTHING, db_column='Pur_id')  # Field name made lowercase.
    pro_d = models.ForeignKey(ProductDetail, models.DO_NOTHING, db_column='Pro_D_id')  # Field name made lowercase.
    quantity = models.IntegerField(db_column='Quantity')  # Field name made lowercase.
    price = models.IntegerField(db_column='Price')  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'purchase order detail'


class SellOrder(models.Model):
    sell_id = models.AutoField(db_column='Sell-id', primary_key=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    cust = models.ForeignKey(Customer, models.DO_NOTHING, db_column='Cust_id')  # Field name made lowercase.
    date = models.DateField(db_column='Date')  # Field name made lowercase.
    offer_field = models.ForeignKey(Offer, models.DO_NOTHING, db_column='Offer _id', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters. Field renamed because it ended with '_'.
    discount = models.IntegerField(blank=True, null=True)
    track_url = models.CharField(db_column='Track_URL', max_length=80)  # Field name made lowercase.
    net_price = models.IntegerField(db_column='Net_price', blank=True, null=True)  # Field name made lowercase.
    amount = models.IntegerField(db_column='Amount', blank=True, null=True)  # Field name made lowercase.
    status = models.CharField(db_column='Status', max_length=11)  # Field name made lowercase.
    deliver_charge = models.IntegerField(db_column='deliver charge')  # Field renamed to remove unsuitable characters.

    class Meta:
        managed = False
        db_table = 'sell order'


class SellOrderDetail(models.Model):
    sell_d_id = models.AutoField(db_column='Sell_D_id', primary_key=True)  # Field name made lowercase.
    sell = models.ForeignKey(SellOrder, models.DO_NOTHING, db_column='Sell_id')  # Field name made lowercase.
    pro_d = models.ForeignKey(ProductDetail, models.DO_NOTHING, db_column='Pro_D_id')  # Field name made lowercase.
    quantity = models.IntegerField(db_column='Quantity')  # Field name made lowercase.
    price = models.IntegerField(db_column='Price')  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'sell order detail'


class Service(models.Model):
    ser_id = models.AutoField(db_column='Ser_id', primary_key=True)  # Field name made lowercase.
    name = models.CharField(db_column='Name', max_length=30)  # Field name made lowercase.
    ser_cat = models.ForeignKey('ServiceCategory', models.DO_NOTHING, db_column='Ser_Cat_id')  # Field name made lowercase.
    price = models.IntegerField(db_column='Price')  # Field name made lowercase.
    duration = models.CharField(db_column='Duration', max_length=11, blank=True, null=True)  # Field name made lowercase.
    image = models.CharField(db_column='Image', max_length=80)  # Field name made lowercase.
    description = models.CharField(db_column='Description', max_length=300, blank=True, null=True)  # Field name made lowercase.    

    class Meta:
        managed = False
        db_table = 'service'


class ServiceCategory(models.Model):
    ser_cat_id = models.AutoField(db_column='Ser_Cat_id', primary_key=True)  # Field name made lowercase.
    name = models.CharField(db_column='Name', max_length=25)  # Field name made lowercase.
    image = models.CharField(max_length=80, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'service category'


class Servicecart(models.Model):
    sercart_id = models.AutoField(primary_key=True)
    cust = models.ForeignKey(Customer, models.DO_NOTHING)
    price = models.IntegerField()
    total_amount = models.IntegerField(db_column='total amount')  # Field renamed to remove unsuitable characters.
    service = models.ForeignKey(Service, models.DO_NOTHING, blank=True, null=True)
    package = models.ForeignKey(Package, models.DO_NOTHING, blank=True, null=True)
    quantity = models.IntegerField()

    class Meta:
        managed = False
        db_table = 'servicecart'


class State(models.Model):
    state_id = models.AutoField(db_column='State_id', primary_key=True)  # Field name made lowercase.
    name = models.CharField(db_column='Name', max_length=25)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'state'


class Supplier(models.Model):
    sup_id = models.AutoField(db_column='Sup_id', primary_key=True)  # Field name made lowercase.
    contact_name = models.CharField(db_column='Contact_name', max_length=25)  # Field name made lowercase.
    contact_no = models.CharField(db_column='Contact_no', max_length=10)  # Field name made lowercase.
    gender = models.CharField(db_column='Gender', max_length=6)  # Field name made lowercase.
    email_id = models.CharField(db_column='Email _id', max_length=25)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    company_name = models.CharField(db_column='Company_name', max_length=15)  # Field name made lowercase.
    address = models.CharField(db_column='Address', max_length=80)  # Field name made lowercase.
    area = models.ForeignKey(Area, models.DO_NOTHING, db_column='Area_id')  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'supplier'