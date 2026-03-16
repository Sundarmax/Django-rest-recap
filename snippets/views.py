from django.shortcuts import render

# Create your views here.
from rest_framework import generics
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework.request import Request
from .models import Order

from .models import Snippet
from .serializers import SnippetSerializer

class SnippetList(generics.ListAPIView):
    queryset = Snippet.objects.all()
    serializer_class = SnippetSerializer

class SnippetDetail(generics.RetrieveUpdateDestroyAPIView):
    queryset = Snippet.objects.all()
    serializer_class = SnippetSerializer

from django.db.models import Sum
total_amount = Order.objects.aggregate(total=Sum('amount'))
print(total_amount['total'])

# for i in order:
#     print(i.amount)