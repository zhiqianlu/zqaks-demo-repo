from multiprocessing import connection
import random
import string
from django.http import JsonResponse
from django.shortcuts import render, redirect
from django.core.mail import send_mail
from django.conf import settings
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required

def send_captcha(request):
    email = request.GET.get('email')
    if not email:
        return JsonResponse({'status': '404', 'message': 'Email is required.'})

    # 生成随机4位数字
    captcha = ''.join(random.choices(string.digits, k=4))
    
    # 发送邮件
   
    subject = 'Your Captcha Code'
    message = f'Your captcha code is: {captcha}'
    send_mail(subject, message, settings.DEFAULT_FROM_EMAIL, [email])
    return JsonResponse({'status': '200', 'message': 'Captcha sent successfully.'})

def user_login(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
                return JsonResponse({'status': '200', 'message': 'Login successful'})
            return redirect('book_query')
        elif request.headers.get('X-Requested-With') == 'XMLHttpRequest':
            return JsonResponse({'status': '401', 'message': 'Invalid credentials'})
    return render(request, 'login.html')

def user_logout(request):
    logout(request)
    return redirect('login')

@login_required
def book_query(request):
    return render(request, template_name='book_query.html')


@login_required
def index(request):
    cursor = connection.cursor()
    cursor.execute("SELECT * FROM city")  # 替换为你的表名
    rows = cursor.fetchall()
    return JsonResponse({'data': rows})
    return HTTPResponse("success")


