from django.conf import settings
from django.db import models
from django.contrib.auth.models import AbstractUser

class EventUserModel(AbstractUser):
    full_name=models.CharField(max_length=100, null=True)
    phone_number=models.CharField(max_length=20, null=True)

    def __str__(self):
        return f"{self.username}"
    
class EventManagerModel(models.Model):
    manager_name=models.CharField(max_length=100, null=True)
    phone=models.CharField(max_length=20, null=True)
    email=models.EmailField(unique=True, null=True)
    profile_image=models.ImageField(upload_to='media/profileImage', max_length=100, null=True)
    
    def __str__(self):
        return f"{self.manager_name}"
    
class EventModel(models.Model):
    CHOICE_TYPE=[
        ('Conference', 'Conference'),
        ('Concert', 'Concert'),
        ('Wedding', 'Wedding'),
    ]
    CHOICE_STATUS=[
        ('NotStarted', 'NotStarted'),
        ('Inprogress', 'Inprogress'),
        ('Completed', 'Completed'),
    ]
    event_title=models.CharField(max_length=200, null=True)
    event_type=models.CharField(choices=CHOICE_TYPE, max_length=50, null=True)
    event_description=models.TextField(null=True)
    event_date=models.DateField(null=True)
    status=models.CharField(choices=CHOICE_STATUS, max_length=50, null=True)
    location=models.CharField(max_length=50, null=True)
    event_manager=models.ForeignKey(EventManagerModel, on_delete=models.SET_NULL, null=True, related_name='managerName')
    created_by=models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, null=True, related_name='event_User')
    created_at=models.DateField(auto_now_add=True, null=True)
    updated_at=models.DateField(auto_now=True, null=True)
    
    def __str__(self):
        return self.event_title