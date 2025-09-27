from django.http import HttpResponse
from django.shortcuts import render
from django.views import View

from busapp.models import LoginTable

# Create your views here.
class LoginView(View):
    def get(self,request):
        return render(request,'Login.html')
    def post(self, request):
        username=request.POST.get('username')
        password = request.POST.get('password')
        try:
            obj= LoginTable.objects.get(username=username, password__iexact=password) 
            request.session['user_id'] = obj.id
            if obj.Type=='admin':
                 return HttpResponse('''<script>alert("Login successful");window.location='/AdminDash'</script>''')
            else:
                return HttpResponse('''<script>alert("Login unsuccessful");window. location='/'</script>''')
        except LoginTable.DoesNotExist: # type: ignore
                    return HttpResponse('''<script>alert("Invalid credentials");window.location='/`</script>''')

# class HomeView(View):
    
class DriverView(View):
    def get(self,request):
        return render(request,'Administration/addDriver.html')
    
class adminDashView(View):
    def get(self,request):
        return render(request,'Administration/adminDash.html')
    
class BusStopView(View):
    def get(self,request):
        return render(request,'Administration/BusStop.html')

    
class UpdateDriverView(View):
    def get(self,request):
        return render(request,'Administration/UpdateDriver.html')

    
class OwnerView(View):
    def get(self,request):
        return render(request,'Administration/VerifyOwner.html')

    
class BusView(View):
    def get(self,request):
        return render(request,'Administration/ViewBus.html')

class BusdriverView(View):
    def get(self,request):
        return render(request,'Administration/ViewBusdriver.html')
    
class BusroutesView(View):
    def get(self,request):
        return render(request,'Administration/ViewBusroutes.html')
       