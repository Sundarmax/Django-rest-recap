from django.shortcuts import render

# Create your views here.
from rest_framework import generics
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework.request import Request
from .models import Order
from django.contrib.auth.models import User
from django.db.models import Count
from .models import *
from .serializers import *
from django.db.models import Q
from django.db.models import Sum
from django.http import JsonResponse
from rest_framework.generics import ListAPIView

class SnippetList(generics.ListAPIView):
    queryset = Snippet.objects.all()
    serializer_class = SnippetSerializer

class SnippetDetail(generics.RetrieveUpdateDestroyAPIView):
    queryset = Snippet.objects.all()
    serializer_class = SnippetSerializer

# # Aggregate sum

# total_amount = Order.objects.aggregate(total=Sum('amount'))
# print(total_amount['total'])

# # Filter
# orders = Order.objects.filter(amount=100)
# for user in orders.values():
#     print(user)

# # annotate
# users = User.objects.annotate(total_amount=Sum('orders__amount')).filter(total_amount__gt=200).order_by('-total_amount').distinct()
# for user in users.values():
#     print(user)

# annotate with count
users = User.objects.annotate(count_user=Count('orders__id')).filter(count_user__gt=1)
for user in users.values():
    print("ORDEREED MORE THAN ONCE",user)

# # Get
# user = User.objects.get(username='sundar')
# print(user)

# student_not_max = User.objects.filter(~Q(username='max') & ~Q(username='sundar'))
# print(student_not_max)

# # select_related()
# students = Student.objects.select_related('profile').all()

# for stu in students:
#     print(stu.name,stu.profile.bio)

def top_selling_product(request):
    top_products = (
        Product.objects.annotate(total_sold=Sum('order_items__quantity'))
        .filter(total_sold__gt=0)
        .order_by('-total_sold')
    )
    data = [
        {
            "id": product.id,
            "name": product.name,
            "total_sold": product.total_sold or 0
        }
        for product in top_products
    ]
    return JsonResponse(data, safe=False)

class ProductListView(ListAPIView):
    serializer_class = ProductSerializer

    def get_queryset(self):
        
        query_set = Product.objects.all()

        name = self.request.query_params.get('name')
        
        if name is not None:
            query_set = query_set.filter(name=name)
        
        return query_set

class OrderListView(ListAPIView):
    serializer_class = OrderSerializer

    def get_queryset(self):
        user_id = self.kwargs.get('user_id')
        return Order.objects.filter(user_id=user_id)
