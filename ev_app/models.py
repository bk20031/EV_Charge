from django.db import models
from django.utils import timezone

# Create your models here.

class Contact(models.Model):
      name=models.CharField(max_length=45,null=False)
      email=models.EmailField(max_length=66,null=False)
      question=models.TextField(null=False)
      date=models.DateField(default=timezone.now)

class Feedback(models.Model):
      name=models.CharField(max_length=45,null=False)
      email=models.EmailField(max_length=66,null=False,primary_key=True)
      rating = models.IntegerField(
        choices=[(1, '1 Star'), (2, '2 Stars'), (3, '3 Stars'), (4, '4 Stars'), (5, '5 Stars')],
        null=False)
      
      
      date=models.DateField(default=timezone.now)

class User(models.Model):
      name=models.CharField(max_length=60)
      email=models.EmailField(max_length=60,primary_key=True)
      password=models.CharField(max_length=20)
      phone_no=models.CharField(max_length=13)
      gender=models.CharField(max_length=6)
      city=models.CharField(max_length=100)
      address = models.TextField(default="")
      profilepic=models.FileField(upload_to="user_pic/")

class vendor(models.Model):
      name=models.CharField(max_length=60)
      email=models.EmailField(max_length=60,primary_key=True)
      password=models.CharField(max_length=20)
      phone_no=models.CharField(max_length=13)
      city=models.CharField(max_length=100)
      address = models.TextField(default="")
      profilepic=models.FileField(upload_to="vendor_pic/")
      def __str__(self):
            return self.name#use to represent object inform of of string __ function are known as magic functionor dunder function
      #method overriding
         


class ChargingStation(models.Model):
      vendor_email=models.CharField(max_length=30,primary_key=True)
      station_name=models.CharField(max_length=150,null=False)
      station_address=models.TextField(max_length=150,null=False)
      station_city=models.CharField(max_length=50,null=False)
      services=models.TextField(max_length=500,null=False)
      location_lat=models.CharField(max_length=20,null=True)
      location_long=models.CharField(max_length=20,null=True)
      station_pic=models.FileField(upload_to="station_pic/",null=True)
      station_ph1=models.CharField(max_length=13,null=False)
      station_ph2=models.CharField(max_length=13,null=True)
      station_id=models.CharField(max_length=20,null=False)
      station_certificate=models.FileField(upload_to="certificate_pic/",null=False)



      
    

   
    
    
    