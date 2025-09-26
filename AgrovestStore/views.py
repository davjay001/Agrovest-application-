from django.shortcuts import render
from django.core.exceptions import ObjectDoesNotExist

# Create your views here.
from rest_framework.views import APIView
from rest_framework.response import Response
from .models import FarmerProfile,CustomerProfile,Products,CartItem
from .serializers import FarmerSerializer,CustomerSerializer,ProductSerializer,CartItemSerializer
from rest_framework.permissions import IsAuthenticated

class ProductListCreateView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self,request):
        auth_user = request.user
        try:
            farmer_profile = FarmerProfile.objects.get(user=auth_user)
        except FarmerProfile.DoesNotExist:
            return Response({"error": "FarmerProfile does not exist for this user."}, status=404)
        products= Products.objects.filter(farmer=farmer_profile)
        serializer = ProductSerializer(products,many=True)
        return Response(serializer.data)
    
    def post(self,request):
        auth_user = request.user
        farmer_profile = FarmerProfile.objects.get(user=auth_user)
        serializer = ProductSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save(farmer=farmer_profile)
            return Response({"message":"Product Added sucessfully"})
        return Response(serializer.errors, status=400)
    
class CartListCreateView(APIView):
    permission_classes= [IsAuthenticated]

    def get(self, request):
        auth_user = request.user
        try:
            customer_profile = CustomerProfile.objects.get(user=auth_user)
        except CustomerProfile.DoesNotExist:
            return Response({"error": "CustomerProfile does not exist for this user."}, status=404)
        carts = CartItem.objects.filter(customer=customer_profile)
        serializer = CartItemSerializer(carts, many=True)
        return Response(serializer.data)
    
    # def get(self,request):
    #     auth_user = request.user
    #     try:
    #         farmer_profile = FarmerProfile.objects.get(user=auth_user)
    #     except FarmerProfile.DoesNotExist:
    #         return Response({"error": "FarmerProfile does not exist for this user."}, status=404)
    #     products= Products.objects.filter(farmer=farmer_profile)
    #     serializer = ProductSerializer(products,many=True)
    #     return Response(serializer.data)
    
    
    def post(self, request):
        auth_user = request.user
        try:
            customer_profile = CustomerProfile.objects.get(user=auth_user)
        except CustomerProfile.DoesNotExist:
            return Response({"error": "CustomerProfile does not exist for this user."}, status=404)
        product_id = request.data.get('product_id')
        quantity = int(request.data.get('quantity', 1))
        if not product_id:
            return Response({"error": "Product ID is required."}, status=400)
        products = Products.objects.filter(id=product_id)
        if not products.exists():
            return Response({"error": "Product does not exist."}, status=404)
        product = products.first()
        try:
            cart_item = CartItem.objects.get(customer=customer_profile, product=product)
            cart_item.quantity += quantity
            cart_item.save()
        except CartItem.DoesNotExist:
            cart_item = CartItem.objects.create(customer=customer_profile, product=product, quantity=quantity)
        serializer = CartItemSerializer(cart_item)
        return Response(serializer.data)
    
class FarmerProfileView(APIView):
    permission_classes=[IsAuthenticated]

    def get(self, request):
        auth_user = request.user
        try:
            farmer_profile = FarmerProfile.objects.get(user=auth_user)
        except FarmerProfile.DoesNotExist:
            return Response({"error": "FarmerProfile does not exist for this user."}, status=404)
        serializer = FarmerSerializer(farmer_profile)
        return Response(serializer.data)
    
    def post(self, request):
        serializer= FarmerSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response({"message":"Added Successfully"}, status=201)
        return Response({"errors":serializer.errors})
    
class CustomerProfileView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        auth_user = request.user
        try:
            customer_profile = CustomerProfile.objects.get(user=auth_user)
        except CustomerProfile.DoesNotExist:
            return Response({"error": "CustomerProfile does not exist for this user."}, status=404)
        serializer = CustomerSerializer(customer_profile)
        return Response(serializer.data)
    
    def post(self, request):
        serializer= CustomerSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response({"message":"Added Successfully"}, status=201)
        return Response({"errors":serializer.errors})