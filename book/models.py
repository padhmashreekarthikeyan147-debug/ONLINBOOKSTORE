from django.db import models

# Create your models here.
class Category(models.Model):
    name=models.CharField(max_length=100)

    def _str_(self):
        return self.name

class Books(models.Model):
    title=models.CharField(max_length=200)
    author=models.CharField(max_length=100)
    Category=models.ForeignKey(Category, on_delete=models.CASCADE)
    price=models.DecimalField(max_digits=8, decimal_places=2)
    description=models.TextField()
    image=models.ImageField(upload_to='books/')
    stock=models.PositiveIntegerField(default=0)
    created_at=models.DateTimeField(auto_now_add=True)

    def _str_(self):
        return self.title

    