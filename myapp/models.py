from django.db import models

# Create your models here.
class Sheila(models.Model):
    name = models.CharField(max_length=100)
    photo = models.ImageField(upload_to='Sheila_pics',default='Sheila_pics/default.png')
    date_of_birth = models.DateField(null=True)
    phone = models.IntegerField()
    Email = models.EmailField()
    password = models.CharField(max_length=30,null=True)

    def __str__(self):
        return self.name