
from django.contrib import auth
from django.shortcuts import render, redirect
from django.contrib import messages
from .models import loginTable, Userprofile

def userRegistration(request):
    login_table = loginTable()
    userprofile = Userprofile()

    if request.method == 'POST':
        userprofile.username = request.POST.get('username')
        userprofile.password = request.POST.get('password')
        userprofile.email = request.POST.get('email')
        userprofile.cpassword = request.POST.get('cpassword')

        login_table.username = request.POST.get('username')
        login_table.password = request.POST.get('password')
        login_table.email = request.POST.get('email')
        login_table.cpassword = request.POST.get('cpassword')
        login_table.type = 'user'

        if request.POST.get('password') == request.POST.get('cpassword'):
            userprofile.save()
            login_table.save()
            messages.success(request, 'Registration successful')
            return redirect('accountapp:login1')
        else:
            messages.error(request, 'Passwords do not match')
            return redirect('accountapp:register')

    return render(request, 'login/register.html')

def loginpage(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user= loginTable.objects.filter(username=username, password=password,type='user').exists()
        try:

            if user is not None:
                user_details = loginTable.objects.get(username=username, password=password)
                user_name=user_details.username
                type=user_details.type

                if type == 'user':
                    request.session['username']=user_name
                    return redirect('accountapp:user_view')
                elif type == 'admin':
                    request.session['username'] = user_name
                    return redirect('accountapp:admin_view')

            else:
                messages.error(request, 'Invalid username or password')
        except:
            messages.error(request, 'Login error')

    return render(request, 'login/register.html')


def admin_view(request):
    user_name = request.session.get('username')
    return render(request, 'admin/listbook.html', {'user_name': user_name})


def user_view(request):
    user_name = request.session.get('username')
    return render(request, 'user/userlistview.html', {'user_name': user_name})

def logout(request):
    auth.logout(request)
    return redirect('accountapp:login1')