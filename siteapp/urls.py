from django.http import HttpResponse
from django.urls import path
from . import views


urlpatterns = [
    path('home/', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('', views.login, name='login'),
    path('addCart/', views.AddCart, name='addCart'),
    path('help/', views.Help, name='help'),
    path('Women_Cloths/', views.WomenCloths, name='Women Clothes'),
    path('Men_Cloths/', views.MenCloths, name='Men Clothes'),
    path('notification/', views.notification, name='notification'),
    path('profile/', views.profile, name='profile'),
    path('voucher/', views.voucher, name='voucher'),
    path('purchased/', views.purchased, name='purchased'),
]
