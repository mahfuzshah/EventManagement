from django.contrib import admin
from django.urls import path
from booking.views import *

urlpatterns = [
    # Authenticate urls
    path('', homePage, name='home'),
    path('register', registerPage, name='register'),
    path('login', loginPage, name='login'),
    path('dashboard', dashboardPage, name='dashboard'),
    path('logout', logoutPage, name='logout'),
    
    # Event Manager CRUD urls
    path('addmanager', addEventManager, name='addeventmanager'),
    path('managerlist', managerlistPage, name='managerlist'),
    path('editmanager/<int:id>/', editManagerPage, name='editmanager'),
    path('deletemanager/<int:id>/', managerDeletePage, name='deletemanager'),
    
    # Event CRUD urls
    path('addevent', addEventPage, name='addevent'),
    path('eventlist', eventListPage, name='eventlist'),
    path('editevent/<int:id>/', eventEditPage, name='editevent'),
    path('deleteeventlist/<int:id>/', eventListDeletePage, name='deleteeventlist'),
]
