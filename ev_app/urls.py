from django.urls import  path
from . import views,user_views,vendor_views

urlpatterns = [
    path('',views.home,name='home'),
    path('about_us/',views.about_us,name='about_us'),
    path('contact_us/',views.contact_us,name='contact_us'),
    path('feedback/',user_views.feedback,name='feedback'),
    path('login/',user_views.login,name='login'),
    path('u.registration/',user_views.registration,name='u.registration'),
    path('user_home/', user_views.user_home, name='user_home'),
    path('vendor_regis/',vendor_views.vendor_regis,name='vendor_regis'),
    path('vendor_login/',vendor_views.vendor_login,name='vendor_login'),
    path('vendor_home/',vendor_views.vendor_home,name='vendor_home'),
    path('user_editprofile/',user_views.user_editprofile, name='user_editprofile'),
    path('user_logout/', user_views.user_logout, name='user_logout'),
    path('vendor_logout/',vendor_views.vendor_logout,name='vendor_logout'),
    path('vendor_editprofile/',vendor_views.vendor_editprofile, name='vendor_editprofile'),
    path('vendor_ChargingStation/',vendor_views.vendor_ChargingStation,name='vendor_ChargingStation'),
    path('vendor_chargingstationtemp/',vendor_views.vendor_chargingstationtemp,name='vendor_chargingstationtemp'),
    path('vendor_addlocation/',vendor_views.vendor_addlocation,name='vendor_addlocation'),
    path('user_veiwlocation/', user_views.user_veiwlocation, name='user_veiwlocation')

    
    
]

    



