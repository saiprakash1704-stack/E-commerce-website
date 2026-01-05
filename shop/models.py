from django.db import models
from django.contrib.auth.models import User
import datetime
import os
from django.utils.text import slugify

def getFileName(request,filename):
    now_time = datetime.datetime.now().strftime('%Y%m%d%H%M%S')
    new_filename = "%s%s"%(now_time,filename)
    return os.path.join('uploads/', new_filename)  

class Category(models.Model):
    name = models.CharField(max_length=150, null=False, 
    blank=False)
    image = models.ImageField(upload_to=getFileName, null=True, blank=True)
    description = models.TextField(max_length=500, null=False, blank=False)
    status = models.BooleanField(default=False, help_text='0-show, 1-hidden')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name
    

CLASS_CHOICES = [
    ('5', 'Class 5'),
    ('6', 'Class 6'),
    ('7', 'Class 7'),
    ('8', 'Class 8'),
    ('9', 'Class 9'),
    ('10', 'Class 10'),
    ('11', 'Class 11'),
    ('12', 'Class 12'),
    # ('12', 'Class 12+'),
]

LANG_CHOICES = [
    ('en', 'English'),
    ('tam', 'Tamil'),
    ('tel', 'Telugu'),
    ('ka', 'Kannada'),
    ('mal', 'Malayalam'),
    ('ben', 'Bengali'),
    ('hi', 'Hindi'),
]
class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    mobile = models.CharField(max_length=15)
    school_class = models.CharField(max_length=3, choices=CLASS_CHOICES)
    preferred_language = models.CharField(max_length=5, choices=LANG_CHOICES)

    def __str__(self):
        return self.user.username
    
class Product(models.Model):
    category=models.ForeignKey(Category,on_delete=models.CASCADE)
    name=models.CharField(max_length=150,null=False,blank=False)
    product_image=models.ImageField(upload_to=getFileName,null=False,blank=True)
    description=models.TextField(max_length=500,null=False,blank=False)
    selling_price=models.FloatField(null=False,blank=False)
    status=models.BooleanField(default=False,help_text='0-show, 1-hide')
    trending=models.BooleanField(default=False,help_text="o-defaut,1-trending")
    created_at=models.DateTimeField(auto_now_add=True) 

    def __str__(self):
        return self.name
