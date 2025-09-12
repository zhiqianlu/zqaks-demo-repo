from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('book-query/', views.book_query, name='book_query'),
    path('send-captcha/', views.send_captcha, name='send_captcha'),
    path('login/', views.user_login, name='login'),
    path('logout/', views.user_logout, name='logout'),
]
