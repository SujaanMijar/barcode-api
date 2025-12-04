from django.shortcuts import render
import uuid
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import Product
from .serializers import ProductSerializer
from .google_sheet import add_product_to_sheet
from .google_sheet import update_stock_in_sheet

@api_view(["POST"])
def add_product(request):
    data = request.data

    # auto-generate barcode if not provided
    if "barcode" not in data or data["barcode"] == "":
        data["barcode"] = str(uuid.uuid4())[:8]

    serializer = ProductSerializer(data=data)

    if serializer.is_valid():
        product = serializer.save()

        # sync to google sheet
        add_product_to_sheet(product)

        return Response({
            "message": "Product added successfully",
            "product": serializer.data
        })

    return Response(serializer.errors, status=400)



@api_view(["POST"])
def scan_barcode_update_stock(request):
    barcode = request.data.get("barcode")
    action = request.data.get("action")  # increase or decrease

    try:
        product = Product.objects.get(barcode=barcode)
    except Product.DoesNotExist:
        return Response({"error": "Product not found"}, status=404)

    if action == "increase":
        product.stock += 1

    elif action == "decrease":
        if product.stock > 0:
            product.stock -= 1

    product.save()

    update_stock_in_sheet(barcode, product.stock)

    return Response({
        "message": "Stock updated",
        "product": ProductSerializer(product).data
    })
