from django.db import models

class WithIn2KMRadius(models.Model):
    """Model representing amenities within 2KM radius of a property"""
    name = models.CharField(max_length=255, help_text="Name of the amenity") 
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True) 
    class Meta:
        verbose_name = "2KM Radius Amenity"
        verbose_name_plural = "2KM Radius Amenities"
        ordering = ['name']

    def __str__(self):
        return f" {self.name} "

class WithIn5KMRadius(models.Model):
    """Model representing amenities within 5KM radius of a property"""
    name = models.CharField(max_length=255, help_text="Name of the amenity") 
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "5KM Radius Amenity"
        verbose_name_plural = "5KM Radius Amenities"
        ordering = ['name']

    def __str__(self):
        return f" {self.name} "

class WithIn10KMRadius(models.Model):
    """Model representing amenities within 10KM radius of a property"""
    name = models.CharField(max_length=255, help_text="Name of the amenity") 
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "10KM Radius Amenity"
        verbose_name_plural = "10KM Radius Amenities"
        ordering = ['name']

    def __str__(self):
        return f"1 {self.name} "
    
class WaterSource(models.Model):
    """Model representing water source of a property"""
    name = models.CharField(max_length=255, help_text="Name of the water source")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Water Source"
        verbose_name_plural = "Water Sources"
        ordering = ['name']

    def __str__(self):
        return f" {self.name} "
    
class ElectricitySource(models.Model):
    """Model representing electricity source of a property"""
    name = models.CharField(max_length=255, help_text="Name of the electricity source")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Electricity Source"
        verbose_name_plural = "Electricity Sources"
        ordering = ['name']

    def __str__(self):
        return f" {self.name} "
    
class ViewPoint(models.Model):
    """Model representing view point of a property"""
    name = models.CharField(max_length=255, help_text="Name of the view point")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "View Point"
        verbose_name_plural = "View Points"
        ordering = ['name']

    def __str__(self):
        return f" {self.name} "
    

class TypesOfSoil(models.Model):
    """Model representing types of soil of a property"""
    name = models.CharField(max_length=255, help_text="Name of the type of soil")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Type of Soil"
        verbose_name_plural = "Types of Soil"
        ordering = ['name']

    def __str__(self):
        return f" {self.name} "
    
class PropertyIndication(models.Model):
    """Model representing indication of a property"""
    name = models.CharField(max_length=255, help_text="Name of the indication")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Indication"
        verbose_name_plural = "Indications"
        ordering = ['name']

    def __str__(self):
        return f"{self.name} "   