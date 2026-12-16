from django.shortcuts import render,redirect
from django.http import HttpResponse
from django.contrib.auth.models import User
from django.contrib.auth import authenticate,login,logout
from django.contrib.auth.decorators import login_required
from django.views.decorators.cache import never_cache
from django.core.paginator import Paginator
import re
from django.contrib import messages
from django.db.models import Q
# Create your views here.



#login
@never_cache
def loginn(request):
    if request.user.is_authenticated:
         return redirect('dash')
    
    
    if request.method=='POST':
        username=request.POST.get('username')
        password=request.POST.get('password')
        user=authenticate(username=username,password=password)
     

        if user is not None:
            login(request,user)
            return redirect('dash')
    


        else:
               return render(request, "login.html",
                              {"error": "Invalid username or password"})

    return render(request,'login.html')




#signup
@never_cache
def signup(request):

    if request.user.is_authenticated:
         return redirect('dash')
    
    
    if request.method=='POST': 
        username=request.POST.get('username')
        email=request.POST.get('email')
        password=request.POST.get('password')

        if User.objects.filter(email=email).exists():
                return render(request, "signup.html", {"error": "Email already exists"})
        if User.objects.filter(username=username).exists():
              return render(request,'signup.html',{'error':'user name already exists'})
        
        
        if len(password)<6:
             return render(request,'signup.html',
                           {'error': 'Password must contain at least 6 characters'})
        if not re.search(r'[@#$%!-]',password):
              return render(request,'signup.html',
                            {'error':'passwrod must contain Atleast one symbol'})

        if not re.fullmatch(r'[A-Za-z0-9_]*[A-Za-z0-9][A-Za-z0-9_]*', username):
               return render(request, 'signup.html',
                  {'error': 'This Username is not valid'})

        myuser=User.objects.create_user(username,email,password)
        myuser.save()
        
        return redirect('login')
    return render(request,'signup.html')



#Dash
@login_required(login_url='login')
@never_cache
def dash(request):

    return render(request,'dash.html')


#logout
def log_out(request):
          
     logout(request)
     return redirect("login")




#admin_login
@never_cache
def admin_login(request):
     if request.user.is_authenticated:
           if request.user.is_superuser:
                 return redirect('adminpanel')
           else:
                  return redirect('dash')
          
     if request.method =='POST':
          username=request.POST.get('username')
          password = request.POST.get('password')
          user =authenticate(username=username,password=password)

          if user is not None and user.is_superuser:
               login(request,user)
               return redirect('adminpanel')
          else:
               return render(request,'admin_login.html',{'error':'invalid superuser'})

     else:
          return render(request,'admin_login.html')
    
          


#admin_panel
@login_required(login_url='adminlogin')
@never_cache
def admin_panel(request):
     if not request.user.is_superuser:
          return redirect('adminlogin')
     
     users=User.objects.all()

     search =request.GET.get('search')
     if search:
               users =users.filter(Q(username__icontains=search))
               



     paginator =Paginator(users,5)
     page_number = request.GET.get('page')
     page_obj = paginator.get_page(page_number)

     return render(request,'admin_panel.html',{'page_obj':page_obj,'search':search})



#admin-delete user
@login_required(login_url='adminlogin')
def delete_user(request,id):
     if not request.user.is_superuser:
          return redirect('adminlogin')
     if request.method == 'POST':
          user=User.objects.get(id=id)

          if user.is_superuser:
                messages.success(request,' admin user cannot delete')
          else:
                user.delete()
                messages.success(request,f'{user} deleted succefully')
          

          
     return redirect('adminpanel')

#edit-user
@never_cache
@login_required(login_url='adminlogin')
def edit_user(request,id):
     if not request.user.is_superuser:
          return redirect('adminlogin')

     user=User.objects.get(id=id)
  

     if request.method =='POST':
          username = request.POST.get('username')
          email =request.POST.get('email')
          if User.objects.filter(email=email).exclude(id=user.id).exists():
                         return render(request, "edit_user.html", 
                                       {"error": "Email already exists",'user':user})
          if User.objects.filter(username=username).exclude(id=user.id).exists():
                         return render(request,'edit_user.html',
                                       {'error':'user name already exists','user':user})
         

        
          if not re.fullmatch(r'[A-Za-z0-9_]*[A-Za-z0-9][A-Za-z0-9_]*', username):
                         return render(request, 'edit_user.html',
                            {'error': 'This Username is not valid','user':user})

          if not username or not email:
                return render(request,'edit_user.html',
                              {'error':'fill all column','user':user})


          user.username =username
          user.email = email
          user.save()
          return redirect('adminpanel')
     
     return render(request,'edit_user.html',{'user':user})


#admin-logout
def admin_logout(request):
     logout(request)
     return redirect("adminlogin")

#adduser-admin
@never_cache
@login_required(login_url='adminlogin')
def add_user(request):
     if not request.user.is_superuser:
        return redirect('adminlogin')
     if request.method =='POST':
          username=request.POST.get('username')
          email =request.POST.get('email')
          password =request.POST.get('password')
          if User.objects.filter(email=email).exists():
               return render(request, "add_user.html", 
                             {"error": "Email already exists"})
          if User.objects.filter(username=username).exists():
                        return render(request,'add_user.html',{'error':'user name already exists'})

          if len(password)<6:
                       return render(request,'add_user.html',
                                     {'error': 'Password must contain at least 6 characters'})

          if not re.search(r'[@#$%!-]',password):
                        return render(request,'add_user.html',
                                      {'error':'password must contain Atleast one symbol'})

        
          if not re.fullmatch(r'[A-Za-z0-9_]*[A-Za-z0-9][A-Za-z0-9_]*', username):
                         return render(request, 'add_user.html',
                            {'error': 'This Username is not valid'})

          

          myuser =User.objects.create_user(username,email,password)
          myuser.save()

          return redirect('adminpanel')
           
     
     return render(request,'add_user.html',)





#blockuser
@login_required(login_url='adminlogin')
def block_user(request,id):
      if not request.user.is_superuser:
            return redirect('adminlogin')

      if request.method  =='POST':
            user=User.objects.get(id=id)
            if user.is_superuser:
                  messages.success(request,'Admin user cannot block')
            elif user.is_active:
                  user.is_active =False
                  user.save()
                  messages.success(request,f'{user} succefully blocked')
            else:
                  user.is_active =True
                  user.save()

                  messages.success(request,f'{user} succefully activated')

            
            return redirect('adminpanel')

      

