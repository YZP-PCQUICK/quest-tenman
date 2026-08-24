from django.db import models
from datetime import datetime

# Create your models here.
class Users(models.Model):
    id = models.AutoField(primary_key=True) 
    phone = models.CharField(max_length=16)
    points = models.IntegerField(default=20)

#class Meta:
#    db_table = "myapp_users"  # 指定表名