from django.db import models

# Create your models here.
class Author(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    
    def __str__ (self):
        return self.name
    

class Book(models.Model):
    author = models.ForeignKey(
        Author, 
        on_delete=models.CASCADE, 
        related_name='books'
        )
    title = models.CharField(max_length=100)
    price = models.DecimalField(max_digits=8, decimal_places=2)

    def __str__(self):
        return self.title