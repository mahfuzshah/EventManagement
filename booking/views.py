from django.shortcuts import render, redirect
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.decorators import login_required
from booking.models import *

def homePage(request):
    
    return render(request, 'home.html')


def registerPage(request):
    if request.method == 'POST':
        username=request.POST.get('username')
        email=request.POST.get('email')
        password=request.POST.get('password')
        confirm_password=request.POST.get('confirm_password')
        full_name=request.POST.get('full_name')
        phone_number=request.POST.get('phone_number')
        
        user_exists=EventUserModel.objects.filter(username=username).exists()
        
        if user_exists:
            print('This User already Exists Please try another')
            return redirect('register')
        else:
            if password==confirm_password:
                EventUserModel.objects.create_user(
                    username=username,
                    email=email,
                    password=confirm_password,
                    full_name=full_name,
                    phone_number=phone_number,
                )
                return redirect('login')
            else:
                print('Password Do not Match!')
                return redirect('register')
        
    return render(request, 'authenticate/register.html')


def loginPage(request):
    if request.method == 'POST':
        username=request.POST.get('username')
        password=request.POST.get('password')
        
        username_exists=authenticate(request, username=username, password=password)
        
        if username_exists:
            login(request, username_exists)
            return redirect('dashboard')
    
    return render(request, 'authenticate/login.html')

def logoutPage(request):
    logout(request)
    return redirect('login')

@login_required
def dashboardPage(request):
    event_list=EventModel.objects.all()
    
    
    context={
        'eventlists': event_list,
    }
    return render(request, 'dashboard.html', context)


@login_required
def addEventManager(request):
    if not request.user.is_staff:   # or use userRole == 'Admin'
        print("You are not authorized to access this page.")
        return redirect('managerlist')
    
    if request.method == 'POST':
        EventManagerModel.objects.create(
            manager_name=request.POST.get('manager_name'),
            phone=request.POST.get('phone'),
            email=request.POST.get('email'),
            profile_image=request.FILES.get('image'),
        )
        return redirect('managerlist')
    
    
    return render(request, 'addmanager.html')


@login_required
def managerlistPage(request):
    manager=EventManagerModel.objects.all()
    
    context={
        'managers':manager,
    }
    return render(request, 'managerlist.html', context)


@login_required
def editManagerPage(request, id):
    if not request.user.is_staff:   # or use userRole == 'Admin'
        print("You are not authorized to access this page.")
        return redirect('managerlist')
    manager=EventManagerModel.objects.get(id=id)
    if request.method == 'POST':
        manager_name=request.POST.get('manager_name')
        phone=request.POST.get('phone')
        email=request.POST.get('email')
        profile_new_image=request.FILES.get('image')
        profile_old_image=request.POST.get('old_image')
        
        data=EventManagerModel(
            id=id,
            manager_name=manager_name,
            phone=phone,
            email=email
        )
        if profile_new_image:
            data.profile_image=profile_new_image
        elif profile_old_image:
            data.profile_image=profile_old_image
        data.save()
        return redirect('managerlist')
    
    context={
        'managers':manager,
    }
    return render(request, 'editmanager.html', context)


@login_required
def managerDeletePage(request, id):
    if not request.user.is_staff:   # or use userRole == 'Admin'
        print("You are not authorized to access this page.")
        return redirect('managerlist')
    EventManagerModel.objects.get(id=id).delete()
    return redirect('managerlist')


@login_required
def addEventPage(request):
    # if not request.user.is_staff:   # or use userRole == 'Admin'
    #     print("You are not authorized to access this page.")
    #     return redirect('eventlist')
        
    event_manager=EventManagerModel.objects.all()
    event_user=EventUserModel.objects.all()
    
    if request.method == 'POST':
        EventModel.objects.create(
            event_title=request.POST.get('eventtitle'),
            event_type=request.POST.get('eventtype'),
            event_description=request.POST.get('description'),
            event_date=request.POST.get('event_date'),
            status=request.POST.get('eventstatus'),
            location=request.POST.get('location'),
            event_manager=EventManagerModel.objects.get(id=request.POST.get('manager')),
            created_by=request.user,
        )
        return redirect('eventlist')
    
    context={
        'managers':event_manager,
        'users':event_user,
    }
    return render(request, 'addevent.html', context)

@login_required
def eventListPage(request):
    event_list=EventModel.objects.all()
    
    
    context={
        'eventlists': event_list,
    }
    return render(request, 'eventlist.html', context)


@login_required
def eventEditPage(request, id):
    if not request.user.is_staff:
        print("You are not authorized to access this page.")
        return redirect('eventlist')
    
    event = EventModel.objects.get(id=id)
    event_manager = EventManagerModel.objects.all()
    
    if request.method == 'POST':
        event.event_title = request.POST.get('eventtitle')
        event.event_type = request.POST.get('eventtype')
        event.event_description = request.POST.get('description')
        event.event_date = request.POST.get('event_date')
        event.status = request.POST.get('eventstatus')
        event.location = request.POST.get('location')
        event.event_manager = EventManagerModel.objects.get(id=request.POST.get('manager'))
        event.created_by = request.user  # (optional, usually you don’t change this)
        
        event.save()  # ✅ This triggers `auto_now=True` and updates updated_at automatically
        return redirect('eventlist')
    
    context = {
        'managers': event_manager,
        'events': event,
    }
    return render(request, 'editevent.html', context)


@login_required
def eventListDeletePage(request, id):
    if not request.user.is_staff:   # or use userRole == 'Admin'
        print("You are not authorized to access this page.")
        return redirect('eventlist')
    EventModel.objects.get(id=id).delete()
    return redirect('eventlist')