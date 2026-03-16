from django.contrib import admin

# Register your models here.
from .models import Snippet,Order

admin.site.register(Snippet)
admin.site.register(Order)