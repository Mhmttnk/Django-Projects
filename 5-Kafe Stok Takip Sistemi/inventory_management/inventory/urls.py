from django.urls import path
from .import views
from django.contrib.auth import views as auth_views # aut_views bizim verdiğimiz takma addır(alias). Ve bu isimle djangonun yerleşik view sınıflarını projeye dahil etmemize yarar.
from .forms import PersonelLoginForm

urlpatterns=[
    path('', auth_views.LoginView.as_view(template_name = 'inventory/login.html', authentication_form = PersonelLoginForm), name = 'login'), # Django'nun login sistemi varsayılan olarak registration.html dosyasını arar. Ama biz kendi template yapısını oluşturduğumuz için template_name parametresiyle belirttik. 
    path('logout/', auth_views.LogoutView.as_view(next_page = ('login')), name = 'logout'), # Çıkış yapınca Django logout sisteminde varsayılan logged_out.html templateyi arar. Next page ile bu sorunu ortadan kaldırmış oluruz.
    path('home/', views.home, name='home'),
    path('sale_dashboard/', views.sale_dashboard, name = 'sale_dashboard'),
    path('stock_dashboard/', views.stock_dashboard, name = 'stock_dashboard'),
    path('manager_dashboard/', views.manager_dashboard, name = 'manager_dashboard'),
    path('drinks/', views.drinks, name = 'drinks'),
    path('foods/', views.foods, name = 'foods'),
    path('sales_record/<int:product_id>/', views.sales_record, name='sales_record'),  # Belirli ürüne ait satış kaydını oluşturur.
    path('notify_to_manager/<int:product_id>/', views.notify_to_manager, name = 'notify_to_manager'),
    path('approve_notification/<int:product_id>/', views.approve_notification, name = 'approve_notification'),
]