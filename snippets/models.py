from django.db import models

# Create your models here.

from django.contrib.auth.models import User

from pygments.lexers import get_all_lexers
from pygments.styles import get_all_styles

LEXERS = [item for item in get_all_lexers() if item[1]][:10]
LANGUAGE_CHOICES = sorted([(item[1][0], item[0]) for item in LEXERS])
STYLE_CHOICES = sorted([(item, item) for item in get_all_styles()])

class Snippet(models.Model):
    created_at = models.DateTimeField(auto_now_add=True)
    title   = models.CharField(max_length=100, blank=True, default="")
    code    = models.TextField()
    line_no = models.BooleanField(default=False)
    language = models.CharField(
        choices=LANGUAGE_CHOICES, default="python", max_length=100
    )
    style = models.CharField(
        choices=STYLE_CHOICES, default="friendly", max_length=100
    )

    class Meta:
        ordering = ["created_at"]
    
    def __str__(self):
        return self.title

class Product(models.Model):
    name = models.CharField(max_length=255)

    def __str__(self):
        return self.name
    
class Order(models.Model):
    user = models.ForeignKey(User,on_delete=models.CASCADE,related_name='orders')
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    created_at = models.DateTimeField(auto_now_add=True)
    def __str__(self):
        return f"Order {self.id} by {self.user.username}"

class OrderItem(models.Model):
    order = models.ForeignKey(Order, on_delete=models.CASCADE)
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='order_items')
    quantity = models.PositiveIntegerField()

# Profile model (one-to-one with Student)
class Profile(models.Model):
    bio = models.TextField(blank=True)
    location = models.CharField(max_length=100, blank=True)
    birth_date = models.DateField(null=True, blank=True)

    def __str__(self):
        return f"Profile of {self.id}"


# Course model (many-to-many with Student)
class Course(models.Model):
    name = models.CharField(max_length=100)
    code = models.CharField(max_length=10)

    def __str__(self):
        return self.name


# Student model
class Student(models.Model):
    name = models.CharField(max_length=100)
    age = models.PositiveIntegerField()
    grade = models.PositiveIntegerField()

    # One-to-one relationship with Profile
    profile = models.OneToOneField(Profile, on_delete=models.CASCADE, related_name='student')

    # Many-to-many relationship with Course
    courses = models.ManyToManyField(Course, blank=True, related_name='students')

    def __str__(self):
        return self.name