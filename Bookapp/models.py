
from django.db import models

from accountapp.models import Userprofile


# Create your models here.
class Author(models.Model):

    name=models.CharField(max_length=200,null=True)

    def __str__(self):
        return '{}'.format(self.name)


class Book(models.Model):

    title=models.CharField(max_length=200,null=True)
    price=models.IntegerField(null=True)
    image=models.ImageField(upload_to='book_media')
    author=models.ForeignKey(Author,on_delete=models.CASCADE,null=True,blank=True)
    quantity=models.IntegerField()
    def __str__(self):
        return '{}'.format(self.title)


class Cart(models.Model):

    user=models.OneToOneField(Userprofile,on_delete=models.CASCADE)
    items=models.ManyToManyField(Book)


class CartItem(models.Model):
    cart=models.ForeignKey(Cart,on_delete=models.CASCADE)
    book=models.ForeignKey(Book,on_delete=models.CASCADE)
    quantity=models.PositiveIntegerField(default=1)
    price = models.IntegerField(default=0)

    def save(self, *args, **kwargs):
        self.price = self.quantity * self.book.price  # auto-update on save
        super().save(*args, **kwargs)
