from django.urls import path
from .views import add_product, scan_barcode_update_stock

urlpatterns = [
    path("add-product/", add_product),
    path("scan-barcode/", scan_barcode_update_stock),
]
