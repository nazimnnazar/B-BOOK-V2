from django.db import models

class TypesOfLand(models.Model):
    name = models.CharField(max_length=255, help_text="Name of the type of land")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = "Type of Land"
        verbose_name_plural = "Types of Lands"
    def __str__(self):
        return f"{self.name}"

class ScopeOfLand(models.Model):
    """Model representing scope of land"""
    name = models.CharField(max_length=255, help_text="Name of the scope of land")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = "Scope of Land"
        verbose_name_plural = "Scope of Lands"
        ordering = ['name']

    def __str__(self):
        return f" {self.name} "