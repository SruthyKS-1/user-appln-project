from django.contrib import messages, auth
from django.shortcuts import render, redirect
from .models import UserProfile, LoginTable


# Create your views here.


def userregistration(request):
    user_profile = UserProfile()
    login_table = LoginTable()

    if request.method == 'POST':
        user_profile.username = request.POST['username']
        user_profile.password = request.POST['password']
        user_profile.password1 = request.POST['password1']

        login_table.username = request.POST['username']
        login_table.password = request.POST['password']
        login_table.password1 = request.POST['password1']
        login_table.user_type = 'user'
        if request.POST['password'] == request.POST['password1']:
            user_profile.save()
            login_table.save()
            messages.info(request, 'Registration successful')
            return redirect('login')
        else:
            messages.info(request, 'Password mismatch')
            return redirect('role_register')
    return render(request, 'accnt-login/role_register.html')


def loginpage(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        user = LoginTable.objects.filter(username=username, password=password, user_type='user').exists()
        try:
            if user is not None:
                user_details = LoginTable.objects.get(username=username, password=password)
                user_name = user_details.username
                usertype = user_details.user_type
                if usertype == 'user':
                    request.session['username'] = user_name
                    request.session['user_type'] = usertype
                    return redirect('user-list')
                elif usertype == 'admin':
                    request.session['username'] = user_name
                    request.session['user_type'] = usertype
                    return redirect('list')
            else:
                messages.error(request, 'Invalid username or password')
        except Exception as e:
            print(e)
            messages.error(request, 'Invalid role')
    return render(request, 'accnt-login/login.html')


def logout(request):
    auth.logout(request)
    return redirect('login')






