from django.db import models

class persondetails(models.Model):
    name = models.CharField(max_length=100)
    age = models.IntegerField()

    def __str__(self):
        return self.name
    

class marks(models.Model):
    english = models.IntegerField()
    maths = models.IntegerField()
    total = models.IntegerField()
    persondetailsid = models.ForeignKey(persondetails,on_delete=models.CASCADE)

    def __str__(self):
        return self.total
