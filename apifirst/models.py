from django.db import models

class Emp(models.Model):
    emp_name=models.CharField(max_length=20)
    emp_email=models.EmailField(max_length=23)
    emp_age=models.IntegerField(max_length=34)
    salary=models.IntegerField(max_length=32)

    def __str__(self):
        return self.emp_name