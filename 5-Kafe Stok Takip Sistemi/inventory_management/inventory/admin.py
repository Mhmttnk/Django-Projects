from django.contrib import admin
from .models import Category, Product, Sales_Record

admin.site.register(Category)
admin.site.register(Product)
admin.site.register(Sales_Record)

# Yukarıdaki satırlar saeyesinde modeller, admin panelinde görüntülenebilir ve yönetilebilir.