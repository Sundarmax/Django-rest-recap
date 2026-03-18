
from django.contrib import admin
from django.urls import include,path
from rest_framework.urlpatterns import format_suffix_patterns
from snippets import views

urlpatterns = [
    path("snippets/",views.SnippetList.as_view()),
    path("snippets/<int:pk>",views.SnippetDetail.as_view()),
    path("top-products/",views.top_selling_product,name="top_products"),
    path("products/",views.ProductListView.as_view(),name="product-list"), 
    path("orders/<int:user_id>/",views.OrderListView.as_view(),name="order-list"),
]

urlpatterns = format_suffix_patterns(urlpatterns)

