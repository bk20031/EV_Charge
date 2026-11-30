from django.shortcuts import render, HttpResponse,redirect
from .models import Contact,Feedback,User,vendor,ChargingStation
from django.contrib import messages




def home(request):
    #return HttpResponse('<h1>this is home</h1>')
    #how to send data from view to template
    data=[]
    data2=[]

    feedback_list=Feedback.objects.order_by('-date')
    for f in feedback_list:
        data.append({
            "name": f.name,
            "email": f.email,
            "rating":f.rating,
            "pic":User.objects.get(email=f.email).profilepic.url
        })

        station_list=ChargingStation.objects.order_by('-station_name')
        for s in station_list:
            data2.append({
                "station_name": s.station_name,
                 "vendor_name": vendor.objects.get(email=s.vendor_email).name,
                "station_add": s.station_address,
                "location": s.station_city,
                "pic":vendor.objects.get(email=s.vendor_email).profilepic.url,
                "station_pic": s.station_pic.url
            })

    context={
        "title": 'Ev_Charge_Connect',
        "feedback_key": data,
        "station_key": data2

        }




    return render(request,'ev_app/html/home.html',context)
def about_us(request):
    return HttpResponse('<h1>this is about us</h1>')
def contact_us(request):
    if request.method=="GET":
        return render(request,'ev_app/html/contact_us.html')
    if request.method=='POST':
        uname=request.POST["user_name"]
        uemail=request.POST["user_email"]
        uquery=request.POST["user_query"]
        #print("userName is "+uname)
        #print("userquery is "+uemail)
        #print("usermessage is "+uquery)
        #creating object of Conmtact Model
        contact_obj=Contact(name=uname,email=uemail,question=uquery)
        contact_obj.save()
        messages.success(request,"thanks for comign here man")  
        return redirect('contact_us')   #logical end point   
        #return render(request,'ev_app/html/contact_us.html')