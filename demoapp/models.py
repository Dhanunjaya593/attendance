
from django.db import models 
from datetime import datetime

class Employee(models.Model):
    employeeId = models.IntegerField()
    name = models.CharField(max_length=100) 
    department = models.CharField(max_length=100)
    site_location = models.CharField(max_length=100)
    
    

    def __str__(self):
        return f"{self.employeeId}-{self.name}-{self.site_location}"
    
class Attendence(models.Model):
    employee = models.ForeignKey(Employee,on_delete=models.CASCADE) 
    date  = models.DateField() 

    attendence_value = models.DecimalField(max_digits=3,decimal_places=1,default=0) 
    shift_choice =[
        ('Day',"Day Shift"),
        ("Night",'Night Shift'),
    ]  

    sities =[('True',"True"),("Brigade","Brigade"),("Yuva","Yuva"),("RGHCL","RGHCL"),("Thanmatra","Thanmantra"),("Lumina","Lumina"),("Karnival","Karnival"),("SAPPHIRE","SAPPHIRE"),("Office","Office")]
    sites = models.CharField(max_length=100,choices=sities,default="True")
    shift = models.CharField(max_length=10,choices= shift_choice, default='Day') 
    


    def __str__(self):
        return self.employee.name
