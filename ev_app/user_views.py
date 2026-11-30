from django.shortcuts import render,HttpResponse,redirect
from .models import User ,Feedback,ChargingStation
from django.contrib import messages

def user_logout(request):
    request.session.flush()
    return redirect('login')



def user_editprofile(request):

    user_email=request.session.get('sessionemail')#logged in user email
    user_role=request.session.get('role')#logged in user role
    if not user_email or user_role!="user":
        messages.error(request,'unauthorized access')
        
        return redirect('login')
    if request.method == 'GET':
      
        user_email=request.session['sessionemail']#logged in user email
        User.objects.get(email=user_email) #select * from user where email=user_email
        user_object=User.objects.get(email=user_email)
        context={
            'user_key':user_object}
        return render(request, 'ev_app/user/user_editprofile.html',context)
        
    if request.method == 'POST':
            uname = request.POST["name"]
            
            
            uphone_no = request.POST["phone_no"]
            uaddress = request.POST["address"]
            user_email=request.session['sessionemail']#logged in user email
            user_object=User.objects.get(email=user_email)
            user_object.name=uname
            
            
            user_object.phone_no=uphone_no
            user_object.address=uaddress
            user_object.save()
            return redirect('user_home')

               
        
      
      
   
   
      




def user_home(request): #for dashboard access
    #fetching value from session
    user_email=request.session.get('sessionemail')#logged in user email
    user_role=request.session.get('role')#logged in user role
    if not user_email or user_role!="user":
        messages.error(request,'unauthorized access')
        
        return redirect('login')
    

    else:
        user_email=request.session['sessionemail']#logged in user email
        user_object=User.objects.get(email=user_email)
        context={
            'user_key':user_object}
        

        return render(request, 'ev_app/user/user_home.html',context)
        
            
    
def login(request):
      

      if request.method=='GET':

      
       return render(request,'ev_app/user/login.html')
      
      if request.method=='POST':
       uid=request.POST["email"]
       upass=request.POST["password"]
       print("usermail is" +uid)
       
       print("username is" +upass)
       user_list=User.objects.filter(email=uid,password=upass)
       if len(user_list)>0:
            request.session['sessionemail']=uid
            request.session["role"]="user"
            return redirect('user_home')
          
       
       else:
          messages.error(request,'Invalid email or password')
          return redirect('/login')
        #   return render(request,'ev_app/user/login.html')
          
                
         
            
    

    
   # return HttpResponse('<h1>this is home</h1>')
    
    
def feedback(request):
    user_email=request.session.get('sessionemail')#logged in user email
    user_role=request.session.get('role')#logged in user role
    if not user_email or user_role!="user":
        messages.error(request,'unauthorized access')
        
        return redirect('login')
    

    
        
            
    if request.method=='GET':
     user_object=User.objects.get(email=user_email)
     context={"user_key":user_object}
     
    
     return render(request,'ev_app/user/feedback.html',context)
    if request.method=='POST':
       fename=request.POST["fname"]
       feemail=request.POST["femail"]
       ferate=request.POST["frate"]
       

       print("fename is" +fename)
       
       print("usermail is" +feemail)
       
       print("rate is" +ferate)
       
       userf_object=Feedback(name=fename,email=feemail,rating=ferate)
       userf_object.save()
       return render(request,'ev_app/user/feedback.html')
    
def registration(request):
    if request.method == 'GET':
        
        return render(request, 'ev_app/user/u.registration.html')
    
    if request.method == 'POST':
        # Get form data
        name = request.POST["name"]
        email = request.POST["email"]
        password = request.POST["password"]
        phone_no = request.POST["phone"]
        gender = request.POST["gender"]
        city = request.POST["city"]
        address = request.POST["address"]
        profilepic = request.FILES["profilepic"]
       
       
        User_obj=User(name=name,email=email,password=password,phone_no=phone_no,gender=gender,city=city,address=address,profilepic=profilepic)
        User_obj.save()
        return redirect('/login')
    
def user_veiwlocation(request):
    if request.method =='GET':
        data=ChargingStation.objects.all()
        context={
            "users":data
        }
        print(data[0].location_lat)
        return render(request,'ev_app/user/user_veiwlocation.html',context)





