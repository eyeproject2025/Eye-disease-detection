from django.db import models

# Create your models here.
class Loginmodel(models.Model):
    username=models.CharField(max_length=100, null=True, blank=True)
    password=models.CharField(max_length=100, null=True, blank=True)
    usertype=models.CharField(max_length=100, null=True, blank=True)

class Usertable(models.Model):
    name=models.CharField(max_length=100, null=True, blank=True)
    age=models.IntegerField( null=True, blank=True)
    userid=models.ForeignKey(Loginmodel,on_delete=models.CASCADE,null=True,blank=True)
    mobile=models.BigIntegerField( null=True, blank=True)
    gender=models.CharField(max_length=100, null=True, blank=True)
    email=models.CharField(max_length=100, null=True, blank=True)

class Complainttable(models.Model):
    userid=models.ForeignKey(Usertable,on_delete=models.CASCADE,null=True,blank=True)
    complaint_text=models.CharField(max_length=500, null=True, blank=True)
    complaint_date=models.DateField( null=True, blank=True)
    reply=models.CharField(max_length=500, null=True, blank=True)

class Feedbacktable(models.Model):
    userid=models.ForeignKey(Usertable,on_delete=models.CASCADE,null=True,blank=True)
    feedback_text=models.CharField(max_length=500, null=True, blank=True)
    feedback_date=models.DateField( null=True, blank=True)
