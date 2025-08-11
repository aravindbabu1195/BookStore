
from django.urls import path

from . import views
app_name='Bookapp'
urlpatterns = [
    path('', views.listbook,name='list'),
    path('createbook/', views.createBook,name='views'),
    path('detailsview/<int:book_id>/', views.detailsview, name='details'),
    path('updateview/<int:book_id>/', views.updateBook, name='update'),
    path('deleteview/<int:book_id>/', views.deleteview, name='delete'),
    path('createAuthor/', views.CreateAuthor, name='author'),
    path('adminsearch/', views.search,name='search'),
    path('adminlogout/', views.logout,name='logout'),

]
