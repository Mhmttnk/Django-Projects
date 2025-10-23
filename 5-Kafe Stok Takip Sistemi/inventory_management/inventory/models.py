from django.db import models
from django.contrib.auth.models import User
from django.core.exceptions import ValidationError 

STATUS_CHOICES = [
        ('Bildirilmedi', 'Bildirilmedi'),
        ('Bildirildi', 'Bildirildi'),
        ('Onaylandı', 'Onaylandı'),
    ]

class Category(models.Model):
    name = models.CharField(max_length = 20)
    slug = models.SlugField(unique = True, null = True, blank = True) 

    def __str__(self): # Bu fonksiyon aracılığıyla anlamlı fiedları return ediyoruz. Burada return ettiğimiz field ilk bakışta anlayabileceğimiz ve ayırt edici bir değer olmalıdır.
        return self.name

class Product(models.Model):
    product = models.ForeignKey(Category, on_delete = models.CASCADE)
    name = models.CharField(max_length = 20)
    brand = models.CharField(max_length = 20)
    flavour = models.CharField(max_length = 20)
    price = models.DecimalField(max_digits = 6, decimal_places = 2) # Toplam basamak sayısı // Virgülden sonraki basamak sayısı
    stock = models.PositiveIntegerField()
    status = models.CharField(max_length = 20, choices = STATUS_CHOICES, default = 'Bildirilmedi')
    
    def save(self, *args, **kwargs):
        if self.stock >= 50:
            self.notified = False
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.name} - {self.brand} - {self.flavour}"    

class Sales_Record(models.Model):
    product = models.ForeignKey(Product, on_delete = models.CASCADE)
    seller = models.ForeignKey(User, on_delete = models.CASCADE)
    quantity = models.PositiveIntegerField()
    total_price = models.DecimalField(max_digits = 6, decimal_places = 2, editable = False) # Admin veya kullanıcı tarafından düzenlenemez.
    date = models.DateTimeField(auto_now_add = True)

    def save(self, *args, **kwargs):
        if self.product.stock < self.quantity: # Stok Kontrolü
            raise ValidationError(f"Yetersiz Stok! {self.product.name} İçin Sadece {self.product.stock} Adet Mevcut")
        
        self.total_price = self.quantity * self.product.price # Toplam Satış 

        self.product.stock -= self.quantity # Yapılan Satış Kadar Stoktan Düşme
        self.product.save()

        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.seller.username} - {self.product.name} -{self.product.flavour} - {self.quantity} Adet"

# unique = True --> Bu alanın veri tabanında benzersiz olmasını sağlar. Yani bu alan isminde başka alan ismi oluşturulamaz.
# null = True --> Veri tabanında bu alanın boş bırakılmasına izin verir.
# blank = True --> Form tarafında bu alanın boş bırakılmasına izin verir.        


    