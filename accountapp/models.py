
from django.db import models

# Create your models here.



class Userprofile(models.Model):

    username=models.CharField(max_length=200,null=True)
    password = models.CharField(max_length=200, null=True)
    email=models.EmailField(null=True)
    cpassword = models.CharField(max_length=200, null=True)

    def __str__(self):
        return '{}'.format(self.username)


class loginTable(models.Model):
    username = models.CharField(max_length=200, null=True)
    password = models.CharField(max_length=200, null=True)
    email = models.EmailField(null=True)
    cpassword = models.CharField(max_length=200, null=True)
    type = models.CharField(max_length=200)

    def __str__(self):
        return '{}'.format(self.username)
