import uuid
from django.db import models
import datetime

class Visitor(models.Model):
    """
    Model representing a user in the voting system.
    """
    id = models.CharField(max_length=50, primary_key=True, default=uuid.uuid4, editable=False)
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    mobile = models.CharField(max_length=100)
    aadhar = models.CharField(max_length=100)
    gender = models.CharField(max_length=10)
    organization = models.CharField(max_length=100)
    deptt = models.CharField(max_length=100)
    section = models.CharField(max_length=100)
    scale = models.CharField(max_length=100)
    designation = models.CharField(max_length=100)
    age = models.IntegerField()
    password = models.CharField(max_length=128)
    confirmpassword = models.CharField(max_length=128)
    emg_contact_name = models.CharField(max_length=100)
    emg_contact_number = models.CharField(max_length=10)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    mobile_verified = models.BooleanField(default=False)
    email_verified = models.BooleanField(default=False)
    def __str__(self):
        return self.username 
