from django.urls import path

from . import views


app_name = 'books'  

urlpatterns = [
    path('', views.home, name='home'),
    path('book/<int:pk>/', views.book_detail, name='book_detail'),
    path('admin/list/', views.admin_book_list, name='admin_book_list'),
]