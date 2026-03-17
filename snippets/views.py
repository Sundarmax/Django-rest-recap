from django.shortcuts import render

# Create your views here.
from rest_framework import generics
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework.request import Request
from .models import Order
from django.contrib.auth.models import User
from django.db.models import Count
from .models import Snippet
from .serializers import SnippetSerializer
from django.db.models import Q

class SnippetList(generics.ListAPIView):
    queryset = Snippet.objects.all()
    serializer_class = SnippetSerializer

class SnippetDetail(generics.RetrieveUpdateDestroyAPIView):
    queryset = Snippet.objects.all()
    serializer_class = SnippetSerializer

# Aggregate sum
from django.db.models import Sum
total_amount = Order.objects.aggregate(total=Sum('amount'))
print(total_amount['total'])

# Filter
orders = Order.objects.filter(amount=100)
for user in orders.values():
    print(user)

# annotate
users = User.objects.annotate(total_amount=Sum('orders__amount')).filter(total_amount__gt=200).order_by('-total_amount').distinct()
for user in users.values():
    print(user)

# annotate with count
users = User.objects.annotate(count_user=Count('orders__id')).filter(count_user__gt=1)
for user in users.values():
    print("ORDEREED MORE THAN ONCE",user)

# Get
user = User.objects.get(username='sundar')
print(user)

student_not_max = User.objects.filter(~Q(username='max') & ~Q(username='sundar'))
print(student_not_max)

# select_related()
users = Order.objects.select_related('user').all()

for user in users.values():
    print("select_related", user)