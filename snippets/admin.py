from django.contrib import admin

# Register your models here.
from .models import *

admin.site.register(Snippet)
admin.site.register(Order)
admin.site.register(Student)
admin.site.register(Profile)
admin.site.register(Course)
admin.site.register(OrderItem)
admin.site.register(Product)

