
from django.urls import path

from . import views
app_name = 'userapp'
urlpatterns = [
    path('', views.listbook,name='userlist'),
    path('userdetails/<int:book_id>/', views.detailsview, name='userdetail'),
    path('usersearch/',views.search,name='usersearch'),
    path('userlogout/',views.logout,name='logout'),

path('addtocart/<int:book_id>/',views.add_to_cart,name='addtocart'),
path('viewcart/',views.viewCart,name='viewcart'),
path('increase/<int:item_id>/',views.increase_quantity,name='increase'),
path('decrease/<int:item_id>/',views.decrease_quantity,name='decrease'),
path('remove/<int:item_id>/',views.remove_cart,name='removecart'),

path('createcheckout/', views.create_checkout_session, name='checkout'),
path('success/', views.success, name='payment_success'),
path('cancel/', views.cancel, name='payment_cancel'),

]
