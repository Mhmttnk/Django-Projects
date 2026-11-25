from django.db import models 
from django.core.validators import RegexValidator
from django.contrib.auth.models import AbstractUser, BaseUserManager
import math

phone_validator = RegexValidator(r'^\+?[0-9]{10,15}$') # Telefon numarası doğrulayıcısı: + ile başlayabilir, 10-15 haneli rakam

class UserManager(BaseUserManager):
    def create_user(self, email, password=None, **extra_fields):
        email = self.normalize_email(email)
        user = self.model(email=email, **extra_fields) # extra_fields fazladan yollanan alanları yakalar.
        user.set_password(password)
        user.save()
        return user

    def create_superuser(self, email, password=None, **extra_fields):
        extra_fields.setdefault('is_staff', True)
        extra_fields.setdefault('is_superuser', True)
        return self.create_user(email, password, **extra_fields)

class User(AbstractUser): 
    username = None
    email = models.EmailField(unique = True) 
    phone_number = models.CharField(max_length = 15, validators = [phone_validator]) # validators parametresi liste aldığı için [] içerisinde yazdık
    USERNAME_FIELD = 'email' # Giriş için email kullanılır
    REQUIRED_FIELDS = [] # Başka zorunlu alan yok

    objects = UserManager() # Özel Manager'i bağla
    
class City(models.Model):
    city_name = models.CharField(max_length = 11)

class Branch(models.Model):
    city = models.ForeignKey(City, on_delete = models.CASCADE)
    branch_name = models.CharField(max_length = 15)

class Car(models.Model):
    CAR_STATUS_CHOICES = [
        ('available', 'Müsait'), # Veri tabanında tutulan değer, Kullanıcıya gösterilen değer
        ('rented', 'Kirada'),
        ('maintenance', 'Bakımda'),
    ]
    
    brand = models.CharField(max_length = 10)
    model = models.CharField(max_length = 15)
    segment = models.CharField(max_length = 12)
    fuel = models.CharField(max_length = 12)
    gear = models.CharField(max_length = 10)
    daily_price = models.DecimalField(max_digits = 6, decimal_places = 2)
    status = models.CharField(max_length = 12, choices = CAR_STATUS_CHOICES, default = 'available')
    branch = models.ForeignKey(Branch, on_delete = models.CASCADE)
    image = models.ImageField(upload_to='cars/', null=True, blank=True)

class Rental(models.Model):
    RENTAL_STATUS_CHOICES = [
        ('pending', 'Beklemede'),
        ('approved', 'Onaylandı'),
        ('rejected', 'Reddedildi'),
    ]
    
    user = models.ForeignKey(User, on_delete = models.CASCADE, related_name = 'rental_user') # İlgili alanın yönetiminde karışıklık olmasın diye belirttik
    car = models.ForeignKey(Car, on_delete = models.CASCADE)
    staff = models.ForeignKey(User, on_delete = models.SET_NULL, null = True, blank = True, related_name = 'rental_staff') # Personel silinirse rezervasyon silinmemesi için
    branch = models.ForeignKey(Branch, on_delete = models.CASCADE)
    start_datetime = models.DateTimeField()
    end_datetime = models.DateTimeField()
    total_price = models.DecimalField(max_digits = 10, decimal_places = 2)
    status = models.CharField(max_length = 15, choices = RENTAL_STATUS_CHOICES, default = 'pending')
    rejection_reason = models.TextField(max_length = 150, null = True, blank = True)

    def save(self, *args, **kwargs):
        if self.start_datetime and self.end_datetime and self.car:
            # İki tarih arasındaki toplam saniye farkını al
            total_seconds = (self.end_datetime - self.start_datetime).total_seconds()
            
            # 1 gün = 86400 saniye (24 * 60 * 60). Yukarı yuvarla (math.ceil)
            days = math.ceil(total_seconds / 86400)
            
            # Eğer aynı dakika seçildiyse en az 1 gün say
            if days < 1:
                days = 1
                
            self.total_price = days * self.car.daily_price
            
        super().save(*args, **kwargs)

# Kullanıcıya sunulan seçenekler veritabanından gelir.
# Sistem tarafından yönetilen durum alanları choices ile kontrol edilir.

# Django'da varsayılan User modeli değiştirelemez. Ama AbstractUser sınıfından miras alarak Django'nun
# varsayılan User modeli üzerine kendi istediğimiz alanları ekleyip genişletebilir veya daraltabiliriz.

# models.Model sınıfından kalıtım almanın amacı ilgili sınıfın bir veri tabanı modeli olduğunu Django'ya belirtmektir.
# Django ORM; tablo oluşturma, güncelleme, silme, sorgulama gibi işlemleri yapabilmemiz için altyapıyı otomatik sağlar.
# Kısaca " models.Model mirasını alan bu sınıf, Django ORM'nin bütün özelliklerini kullansın."  

# İki model arasında bire-çok ilişki varsa çok olan taraf ForeignKey verir.