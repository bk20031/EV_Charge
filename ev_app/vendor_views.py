from django.shortcuts import render, redirect
from .models import vendor, ChargingStation
from django.contrib import messages


def vendor_logout(request):
    request.session.flush()
    return redirect('vendor_login')

def vendor_login(request):
    if request.method == 'GET':
        return render(request, 'ev_app/vendor/vendor_login.html')

    if request.method == 'POST':
        uide = request.POST['email']
        upassword = request.POST['password']
        print("Vendor email:", uide)
        print("Vendor password:", upassword)

        Vendor_list = vendor.objects.filter(email=uide, password=upassword)
        print("Vendor List:", Vendor_list)

        if len(Vendor_list) > 0:
            request.session['sessionemail'] = uide
            request.session["role"] = "vendor"
            context = {
                'Vendor_key': Vendor_list[0]
            }
            return render(request, 'ev_app/vendor/vendor_home.html', context)
        else:
            messages.error(request, 'Invalid email or password')
            return redirect('/vendor_login')
            

def vendor_regis(request):
     if request.method == 'GET':
        
        return render(request, 'ev_app/vendor/vendor_regis.html')
    
     if request.method == 'POST':
        # Get form data
        name = request.POST["name"]
        email = request.POST["email"]
        password = request.POST["password"]
        phone_no = request.POST["phone"]
      #   gender = request.POST["gender"]
        city = request.POST["city"]
        address = request.POST["address"]
        profilepic = request.FILES["profilepic"]
       
       
        User_obj=vendor(name=name,email=email,password=password,phone_no=phone_no,city=city,address=address,profilepic=profilepic)
        User_obj.save()
        return redirect('/vendor_login')
def vendor_home(request):
    if request.method == 'GET':
        if 'sessionemail' not in request.session:
            return redirect('vendor_login')  # or your login route
            
        vendor_email = request.session['sessionemail']
        Vendor = vendor.objects.get(email=vendor_email)
        
        context = {
            'Vendor_key': Vendor # Make sure this matches your template variable
        }
        return render(request, 'ev_app/vendor/vendor_home.html', context)
    

def vendor_editprofile(request):
    vendor_email=request.session.get('sessionemail')#logged in user email
    vendor_role=request.session.get('role')#logged in user role
    if not vendor_email or vendor_role!="vendor":
        messages.error(request,'unauthorized access')
        
        return redirect('vendor_login')
     
    if request.method == 'GET':
        vendor_email = request.session['sessionemail']
        vendor.objects.get(email=vendor_email)
        vendor_object = vendor.objects.get(email=vendor_email)
        context = {
            'vendor_key': vendor_object
        }
        return render(request, 'ev_app/vendor/vendor_editprofile.html', context)
     
    if request.method == 'POST':
        vname = request.POST["name"]
        vphone_no = request.POST["phone_no"]
        vaddress = request.POST["address"]
        vendor_email = request.session['sessionemail']
        vendor_object = vendor.objects.get(email=vendor_email)
        vendor_object.name = vname
        vendor_object.phone_no = vphone_no
        vendor_object.address = vaddress
        vendor_object.save()
        return redirect('/vendor_home')
    
def vendor_ChargingStation(request):
    vendor_email=request.session.get('sessionemail')#logged in user email
    vendor_role=request.session.get('role')#logged in user role
    if not vendor_email or vendor_role!="vendor":
        messages.error(request,'unauthorized access')
        
        return redirect('vendor_login')
    if request.method == 'GET':
        return render (request,'ev_app/vendor/vendor_ChargingStation.html')
    if request.method == 'POST':
        vendor_email=request.session['sessionemail']
        station_name=request.POST['station_name']
        #station_email=request.POST['station_email']
        station_address=request.POST['address']
        station_ph1=request.POST['station_ph1']
        station_ph2=request.POST['station_ph2']
        station_city=request.POST['station_city']
        station_id=request.POST['station_id']
        station_certificate=request.FILES['certificatepic']
        station_pic=request.FILES['stationpic']
        station_services=request.POST['station_services']

        ven_obj=ChargingStation(vendor_email=vendor_email,station_name=station_name,station_address=station_address,services=station_services,station_city=station_city,station_id=station_id,station_certificate=station_certificate,station_pic=station_pic,station_ph1=station_ph1,station_ph2=station_ph2)
        ven_obj.save()
        return render("vendor_addlocation")
    
def vendor_chargingstationtemp(request):
    vendor_email=request.session.get('sessionemail')#logged in user email
    vendor_role=request.session.get('role')#logged in user role
    if not vendor_email or vendor_role!="vendor":
        messages.error(request,'unauthorized access')
        
        return redirect('vendor_login')
    if request.method == 'GET':
          vendor_email= request.session['sessionemail']
          vendor_object=vendor.objects.get(email=vendor_email)
          chobj_object=ChargingStation.objects.get(vendor_email=vendor_email)

        # stationemail=request.session['sessionemail']
        # ChargingStation_obj=ChargingStation.objects.get(vendor_email=stationemail)
        
    context={

             'Vendor_key': vendor_object,
                'ChargingStation_key':chobj_object
            # 'chargingstation_key':ChargingStation_obj
          }
    

        
      
    return render(request,'ev_app/vendor/vendor_chargingstationtemp.html', context)
def vendor_addlocation(request):
    if request.method =='GET':
        return render(request,'ev_app/vendor/vendor_addlocation.html')
    if request.method =='POST':
        lattitude=request.POST["lat"]
        longitude=request.POST["long"]
        vendor_email= request.session['sessionemail']
        vendor_object=ChargingStation.objects.get(vendor_email=vendor_email)
        vendor_object.location_lat=lattitude
        vendor_object.location_long=longitude
        vendor_object.save()
        return redirect("vendor_home")

