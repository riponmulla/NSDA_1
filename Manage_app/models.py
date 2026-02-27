from django.db import models 
from django.contrib.auth.models import AbstractUser 

# Create your models here.
class  Customusermodel(AbstractUser):
    def __str__(self):
        return self.username  
    
    
class Add_cashmodel(models.Model):
    user = models.ForeignKey(Customusermodel, on_delete=models.CASCADE, related_name="profile_info", null=True)
    income_source = models.CharField(max_length=100,  null=True)
    datetime = models.DateTimeField(null=True) 
    amount = models.DecimalField(max_digits=10, decimal_places=2, null=True) 
    description = models.CharField(max_length=100, null=True) 
    def __str__(self):
        return self.user 

class Add_expenseModel(models.Model):
    user = models.ForeignKey(Customusermodel, on_delete=models.CASCADE, related_name="user_info", null=True)
    datetime = models.DateTimeField(null=True) 
    amount = models.DecimalField(max_digits=10, decimal_places=2, null=True) 
    description = models.CharField(max_length=100, null=True)
    def __str__(self):
        return self.amount
     