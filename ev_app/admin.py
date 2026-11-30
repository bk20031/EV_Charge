from django.contrib import admin
from .models import Contact,User,vendor,Feedback,ChargingStation

#Register your models here.




admin.site.site_header="EV Charge Connect Admin"
admin.site.site_title="EV Charge Connect Admin Portal"
admin.site.index_title="Welcome to EV Charge Connect Admin Portal"

class chargingstation_Admin(admin.ModelAdmin):


    list_display=["vendor_email","station_name","station_address","station_city","services","location_lat","location_long","station_pic","station_ph1","station_ph2","station_id","station_certificate"]
admin.site.register(ChargingStation,chargingstation_Admin)

class Feedback_Admin(admin.ModelAdmin):
    
    list_display=["name","email","rating","date"]

admin.site.register(Feedback,Feedback_Admin)

class Contact_Admin(admin.ModelAdmin):

    list_display=["name","email","question","date"]

admin.site.register(Contact,Contact_Admin)

class User_Admin(admin.ModelAdmin):

    list_display=["name","phone_no","gender","city","address"]

admin.site.register(User,User_Admin)

class vendor_Admin(admin.ModelAdmin):

    list_display=["name","phone_no","city","address"]

admin.site.register(vendor,vendor_Admin)