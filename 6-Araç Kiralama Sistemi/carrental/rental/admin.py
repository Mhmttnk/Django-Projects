from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User, Car, City, Branch, Rental

# Özel User modelini Django'nun gelişmiş kullanıcı arayüzüyle kaydet
class CustomUserAdmin(UserAdmin):
    model = User
    list_display = ['email', 'first_name', 'last_name', 'is_staff', 'is_active']
    ordering = ['email']
    
    # Kullanıcı düzenleme ekranındaki alanları göster
    fieldsets = (
        (None, {'fields': ('email', 'password')}),
        ('Kişisel Bilgiler', {'fields': ('first_name', 'last_name', 'phone_number')}),
        ('Yetkiler', {'fields': ('is_active', 'is_staff', 'is_superuser', 'groups', 'user_permissions')}),
        ('Önemli Tarihler', {'fields': ('last_login', 'date_joined')}),
    )

admin.site.register(User, CustomUserAdmin)
admin.site.register(Car)
admin.site.register(City)
admin.site.register(Branch)
admin.site.register(Rental)

# Register your models here.
