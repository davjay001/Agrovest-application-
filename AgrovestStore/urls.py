from django.urls import path
from.views import *

urlpatterns = [
    path('products/',ProductListCreateView.as_view(),name='product_list_create'),
    path('cart/',CartListCreateView.as_view(), name="cart_list_create"),
    path('farmer-profile/', FarmerProfileView.as_view(), name='farmer_profile'),
    path('customer-profile/', CustomerProfileView.as_view(),name='customer_profile'),
]