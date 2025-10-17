from django.db import models

# Create your models here.
class Author(models.Model):
    name=models.CharField(max_length=200)
    birth_date=models.DateField(null=True,blank=True)

    def __str__(self):
        return self.name

class Publisher(models.Model):
    name=models.CharField(max_length=200)
    website=models.URLField(blank=True,null=True)

    def __str__(self):
        return self.name

class Tag(models.Model):
    name = models.CharField(max_length=50, unique=True)

    def __str__(self):
        return self.name

class Book(models.Model):
    title=models.CharField(max_length=250)
    author=models.ForeignKey(Author,related_name='books',on_delete=models.CASCADE)
    publisher=models.ForeignKey(Publisher,related_name='books',null=True,blank=True,on_delete=models.SET_NULL)
    published_date=models.DateField(null=True,blank=True)
    price=models.DecimalField(max_digits=8,decimal_places=2)
    stock=models.PositiveIntegerField(default=0)
    tags=models.ManyToManyField(Tag,related_name='books',blank=True)
    is_featured=models.BooleanField(default=False)
    slug=models.SlugField(max_length=250,unique=True,null=True)
    class Meta:
        ordering=['title']

    def __str__(self):
        return f"{self.title} by {self.author.name}"

class Customer(models.Model):
    name=models.CharField(max_length=200)
    email=models.EmailField(unique=True)

    def __str__(self):
        return self.name


class Order(models.Model):
    customer=models.ForeignKey(Customer,related_name='orders',on_delete=models.CASCADE)
    books=models.ManyToManyField(Book,through='OrderItem')
    created_at=models.DateTimeField(auto_now_add=True)

class OrderItem(models.Model):
    order=models.ForeignKey(Order,on_delete=models.CASCADE)
    book=models.ForeignKey(Book,on_delete=models.CASCADE)
    quantity=models.PositiveIntegerField(default=1)





