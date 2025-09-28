from django.db import models

class Country(models.Model):
    name = models.CharField(max_length=100, unique=True)
    
    def __str__(self):
        return self.name

class State(models.Model):
    country = models.ForeignKey(Country, on_delete=models.CASCADE, related_name="states")
    name = models.CharField(max_length=100)
    
    class Meta:
        unique_together = ("country", "name")

    def __str__(self):
        return f"{self.name}"

class District(models.Model):
    state = models.ForeignKey(State, on_delete=models.CASCADE, related_name="districts")
    name = models.CharField(max_length=100)
    
    class Meta: 
        unique_together = ("state", "name")

    def __str__(self):
        return f"{self.name}"

class Taluk(models.Model):
    district = models.ForeignKey(District, on_delete=models.CASCADE, related_name="taluks")
    name = models.CharField(max_length=100)

    class Meta:
        unique_together = ("district", "name")

    def __str__(self):
        return f"{self.name}, {self.district.name}"

class PanchayatOrMunicipalityOrCorporation(models.Model):
    taluk = models.ForeignKey(Taluk, on_delete=models.CASCADE, related_name="panchayats")
    name = models.CharField(max_length=100)

    class Meta:
        unique_together = ("taluk", "name")   

    def __str__(self):
        return f"{self.name}, {self.taluk.name}"
