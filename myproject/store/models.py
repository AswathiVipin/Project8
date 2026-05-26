from django.db import models

# Create your models here.
class Author(models.Model):

   name = models.CharField(max_length=100)

   email = models.EmailField()

 

   def __str__(self):

       return self.name




class Book(models.Model):

   title = models.CharField(max_length=200)

   price = models.DecimalField(max_digits=8, decimal_places=2)

   author = models.ForeignKey(Author, on_delete=models.CASCADE)


   def __str__(self):

       return self.title




class AuthorProfile(models.Model):

   author = models.OneToOneField(Author, on_delete=models.CASCADE)

   bio = models.TextField()

   website = models.URLField()

 

   def __str__(self):

       return f"Profile of {self.author.name}"