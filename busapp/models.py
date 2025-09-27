from django.db import models

# Create your models here.
class LoginTable(models.Model):
    username=models.CharField(max_length=100,null=True,blank=True)
    password=models.CharField(max_length=100,null=True,blank=True)
    Type=models.CharField(max_length=100,null=True,blank=True)

class DriverTable(models.Model):
    busname=models.CharField(max_length=100,null=True,blank=True)
    driversname=models.CharField(max_length=100,null=True,blank=True)
    password=models.CharField(max_length=100,null=True,blank=True)
    licencenumber=models.IntegerField(null=True,blank=True)

class OwnerTable(models.Model):
    name=models.CharField(max_length=100,null=True,blank=True)
    age=models.IntegerField(null=True,blank=True)
    gender=models.CharField(max_length=100,null=True,blank=True)
    phonenumber=models.IntegerField(null=True,blank=True)
    licencenumber=models.IntegerField(null=True,blank=True)
    password=models.CharField(max_length=100,null=True,blank=True)

class BusTable(models.Model):
    busname=models.CharField(max_length=100,null=True,blank=True)
    busnumber=models.IntegerField(null=True,blank=True)
    rcnumber=models.IntegerField(null=True,blank=True)

class BusstopTable(models.Model):
    busname=models.CharField(max_length=100,null=True,blank=True)
    busstop=models.CharField(max_length=100,null=True,blank=True)

class BusrouteTable(models.Model):
    busname=models.CharField(max_length=100,null=True,blank=True)
    busnumber=models.IntegerField(null=True,blank=True)
    rcnumber=models.IntegerField(null=True,blank=True)
    busroute=models.CharField(max_length=100,null=True,blank=True)

class FeedbackTable(models.Model):
    busname=models.CharField(max_length=100,null=True,blank=True)
    feedback=models.CharField(max_length=100,null=True,blank=True)

class ComplaintTable(models.Model):
    busname=models.CharField(max_length=100,null=True,blank=True)
    busnumber=models.IntegerField(null=True,blank=True)
    complaint=models.CharField(max_length=100,null=True,blank=True)