from django.shortcuts import render,redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
import csv
from .models import Category, Product, Sales_Record
from django.core.exceptions import ValidationError
from django.contrib.auth.models import User
from django.shortcuts import get_object_or_404

@login_required(login_url = 'login')
def home(request): # Giriş yapan kullanıcıya göre ilgili sayfa yönlendirmesi yapan fonksiyon
    user = request.user

    if user.groups.filter(name = 'Sale').exists():
        return redirect('sale_dashboard')
    elif user.groups.filter(name = 'Stock').exists():
        return redirect('stock_dashboard')
    elif user.groups.filter(name = 'Manager').exists():
        return redirect('manager_dashboard')

@login_required
def sale_dashboard(request): 
    user = request.user
    if not user.groups.filter(name = 'Sale').exists():
        return redirect('login')
      
    csv_file_path = 'inventory/products.csv'
    with open(csv_file_path, newline = '', encoding = 'utf-8') as csvfile:
        reader = csv.DictReader(csvfile)

        for row in reader:
            clean_row = {k.strip(): (v.strip() if v else '') for k, v in row.items()} # İlgili parametrenin değeri varsa başındaki ve sonundaki boşlukları temizler yoksa veya none ise boş string girer.
            category, _ = Category.objects.get_or_create(name = clean_row['category'])

            Product.objects.get_or_create(
                product = category,
                name = clean_row['name'],
                brand = clean_row['brand'],
                flavour = clean_row['flavour'],
                defaults = {
                    'price' : clean_row['price'],
                    'stock': clean_row['stock']
                }
            )
    sales = Sales_Record.objects.filter(seller = user).order_by('-date') # Giriş yapan kullanıcıya ait satış kayıtlarını filtrele
    return render(request, 'inventory/sale_dashboard.html', {'sales' : sales})

@login_required
def drinks(request):
    sale_dashboard(request)
    drinks = Product.objects.filter(product__name = 'İçecekler') # Product tablosunun kendi 'name' alanına göre filtreledik. 
    return render(request, 'inventory/drinks.html', {'products': drinks})

@login_required
def foods(request):
    sale_dashboard(request)
    foods = Product.objects.filter(product__name = 'Kasa Önü Ürünler')
    return render(request, 'inventory/foods.html', {'products' : foods})

@login_required
def sales_record(request, product_id):
    user = request.user
    product = Product.objects.get(id = product_id)
    
    if request.method == 'POST':
        try:
            quantity = int(request.POST.get('quantity', 1)) # Formdan veri gelirse quantity olarak al eğer gelmezse default olarak 1 al.
            Sales_Record.objects.create(
                seller = user,
                product = product,
                quantity = quantity,
                total_price = product.price
            ) 
            messages.success(request, f" {product.brand} {product.name} {product.flavour} Başarıyla Satıldı.")

        except ValidationError as e:
            messages.error(request, e.message) # Stok yetersizse kullanıcıya mesaj göster(Modeldeki tanımladığımız yetersiz stok mesajı)
        
        next_url = request.POST.get('next', 'sale_dashboard') # Hangi sayfadan gelmişse oraya geri yönlendir ve template kısmında next parametresine hangi fonksiyonu yazarsak oraya yönlenir.
        return redirect(next_url)
    
    return redirect('sale_dashboard')

@login_required
def stock_dashboard(request):
    
    user = request.user 
    if not user.groups.filter(name = 'Stock').exists():
        return redirect('login')
    
    all_products = Product.objects.all()
    critical_products = Product.objects.filter(stock__lt = 50) # Stok sayısı 50'den az olan ürünleri filtreleme işlemi (lt --> less than)
    
    return render(request, 'inventory/stock_dashboard.html', {
                    'products': all_products, 
                    'critical_products': critical_products
    })

@login_required 
def notify_to_manager(request, product_id):
    
    if not request.user.groups.filter(name = 'Stock').exists():
        return redirect('login')
    
    product = get_object_or_404(Product, id = product_id) # Ürün id'sine göre ürünleri veri tabanından çeker eğer ilgili ürün yoksa 404 bulunamadı hatası verir.
    
    if product.status == 'Bildirilmedi':
        product.status = 'Bildirildi'
        product.save()
        messages.success(request, f"{product.brand} {product.name} {product.flavour} Ürünü Müdüre Bildirildi")
    
    return redirect('stock_dashboard')

@login_required
def manager_dashboard(request):
    
    user = request.user
    if not user.groups.filter(name = 'Manager').exists():
        return redirect('login')
    
    notifications = Product.objects.filter(status = 'Bildirildi') # Sadece bildirilenleri getirme işlemi
    all_sales_records = Sales_Record.objects.all().order_by('-date') # Tüm satış kayıtları

    return render(request, 'inventory/manager_dashboard.html', {
        'notifications': notifications,
        'all_sales_records': all_sales_records
    })

@login_required
def approve_notification(request, product_id):
      
    if not request.user.groups.filter(name = 'Manager').exists():
        return redirect('login')
   
    product = get_object_or_404(Product, id = product_id)
    
    if product.status == 'Bildirildi':
        product.status = 'Onaylandı'
        product.save()
        messages.success(request, f"{product.brand} {product.name} {product.flavour} Bildirimi Onaylandı")
    
    return redirect('manager_dashboard')

# 'name' doğrudan modelin kendi sütunundaki name değerine erişir. 'product__name' ise ilişkili(ForeingKey) alanına erişmek için kullanılır.