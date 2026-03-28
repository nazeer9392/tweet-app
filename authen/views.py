from django.shortcuts import render,redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate,login,logout
from .models import CustomUser
# Create your views here.
# def register(request):
#     if request.method=='POST':
#         # Name=request.POST['Name']
        
#         Username=request.POST['Username']
#         Email=request.POST['Email']
#         password=request.POST['Password']

#         user=User.objects.create(Username=Username,Email=Email)  #User
#         user.set_password(password)
#         user.save()

#         return redirect('login')
#     return render(request,'register.html')

def register(request):
    if request.method=='POST':
        # Name=request.POST['Name']
        
        fullname=request.POST['fullname']
        email=request.POST['email']
        password=request.POST['password']

        user=CustomUser.objects.create( fullname=fullname,email=email)  #User
        user.set_password(password)
        user.save()

        return redirect('login')
    return render(request,'register.html')
def login_(request):
    if request.method=='POST':
        # Username=request.POST['Username']
        email=request.POST['email']         #cu change
        password=request.POST['password']

        # user=authenticate(request,username=Username,password=Password)
        user=authenticate(request,username=email,password=password)

        if user is not None:
            login(request,user)
            if user .is_superuser:
                return redirect('/admin/')
            else:
                return redirect('home')
        else:
            return render(request,'login.html',{'bool':True})
    return render(request,'login.html')

def logout_(request):
    logout(request)
    return render(request,'logout.html')
def profile(request):
    return render(request,'profile.html')

