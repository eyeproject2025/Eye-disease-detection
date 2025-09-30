from django.shortcuts import render
from django.views import View
from django.http import HttpResponse

from eyeapp.models import Loginmodel

# Create your views here.
class LoginView(View):
    def get(self,request):
        return render(request,'administration/login.html')
   
    def post(self,request):
        username = request.POST['username']
        password = request.POST['password']

        try:
            obj = Loginmodel.objects.get(username=username,password=password)
            request.session['user_id']=obj.id
                # Handle based on user type
            if obj.usertype=='admin':
                return HttpResponse('''<script>alert("welcome back");window.location='/home'</script>''')
            else:
                return HttpResponse('''<script>alert("user not found);window.location='/'</script>''')
        except Loginmodel.DoesNotExist:
                    #Handle case where login details do not exist
                    return HttpResponse('''<script>alert("Invalid username or password");window.location='/'</script>''')



class ComplaintView(View):
    def get(self,request):
        return render(request,'administration/complaint.html')

class FeedbackView(View):
    def get(self,request):
        return render(request,'administration/feedback.html')

class ApprovView(View):
    def get(self,request):
        return render(request,'administration/approv.html')     

class ReplyView(View):
    def get(self,request):
        return render(request,'administration/reply.html')  

class HomeView(View):
    def get(self,request):
        return render(request,'administration/home.html')  