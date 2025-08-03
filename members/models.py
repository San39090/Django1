from django.db import models

# Create your models here.
class Member(models.Model):
    firstname = models.CharField(max_length=30) # This field will store the first name of the member with maximum length of 30 characters.
    lastname = models.CharField(max_length=30) # same as above but for last name.
    phone = models.IntegerField(null=True) # This field will store the phone number of the member as an integer.
    joined_date = models.DateField(null=True) # This field will store the date when the member joined the club.
    
    def __str__(self):
        return f"{self.firstname} {self.lastname}" # This method helps to display the member's full name in the admin interface and other places where the model is used.
    
