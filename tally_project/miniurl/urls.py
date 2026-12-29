from django.urls import path
from . import views


urlpatterns = [
    path('home/', views.home, name='home'),
    path('', views.login, name='login'),
    path('register/', views.register, name='register'),
    path('logout/', views.signout, name='logout'),
    path('add-url/',views.add_url, name = 'add-url'),
    path('delete-url/<int:id>', views.delete_url, name='delete-url'),
    path('<slug:key>/', views.routetoUrl),

]