from django.shortcuts import render,redirect
from django.contrib.auth import get_user_model,authenticate,login,logout
from django.contrib.auth.decorators import login_required
USER = get_user_model()



def register(req):

    if req.method == 'POST':
        username = req.POST.get('username')
        password1 = req.POST.get('password1')
        password2 = req.POST.get('password2')

        if password1 != password2:
            return render(req,'account/register.html',{'error':'Passwords are not same'})
        
        if USER.objects.filter(username=username).exists():
            return render(req,'account/register.html',{'error':'This user already exists'})
        
        return redirect('login')
    return render(req,'account/register.html')



def login_view(req):

    if req.method == 'POST':
        username = req.POST.get('username')
        password = req.POST.get('password')

        user = authenticate(req,username=username,password=password)

        if not user:
            return render(req,'account/login.html',{'error':'Wrong password or username'})
        
        if user:
            login(req,user)
            return redirect('contacts')
        
    return render(req,'account/login.html')



def logout_v(req):
    logout(req)
    return redirect('login')