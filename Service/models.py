from django.db import  models


class service(models.Model):
    service_icon=models.CharField(max_length=50)
    service_title=models.CharField(max_length=50)
    service_des=models.TextField(max_length=200)


# Create your models here.
