from django.db import models
# Create your models here.
class Profile(models.Model):
    name=models.CharField(max_length=70)
    email=models.EmailField(max_length=255)
    city=models.CharField(max_length=70)
    roll=models.IntegerField()
    semester=models.IntegerField()
    age=models.IntegerField(default=0)
    # def __str__(self):
    #     return str(self.roll)

class Product(models.Model):
    name = models.CharField(max_length=255)
    description = models.TextField()
    price = models.DecimalField(max_digits=10, decimal_places=2)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name
