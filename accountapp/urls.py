
from django.urls import path

from . import views
app_name = 'accountapp'

urlpatterns = [
    path('', views.userRegistration, name='register'),
    path('login1/', views.loginpage, name='login1'),
    path('book/', views.admin_view,name='admin_view'),
    path('user/', views.user_view,name='user_view'),
]
