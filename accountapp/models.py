from django.db import models

# Create your models here.


class UserProfile(models.Model):
    username = models.CharField(max_length=200)
    password = models.CharField(max_length=200)
    password1 = models.CharField(max_length=200)

    def __str__(self):
        return self.username


class LoginTable(models.Model):
    username = models.CharField(max_length=200)
    password = models.CharField(max_length=200)
    password1 = models.CharField(max_length=200)
    user_type = models.CharField(max_length=200)

    def __str__(self):
        return self.username