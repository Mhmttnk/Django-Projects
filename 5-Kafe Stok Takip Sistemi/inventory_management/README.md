# ☕ Kafe Stok Takip Sistemi

Bu proje; bir kafenin ürün stoklarını, satış kayıtlarını ve personel yönetimini kolayca takip edebilmesi için geliştirilmiş kurum içi odaklı Django tabanlı bir stok yönetim sistemidir.

---

## Projenini Özellikleri

👥 Kullanıcı Rolleri:
  
  - **Sale (Satış Personeli)**: Ürün satışlarını kaydedebilir. 2 adet Satış Sersoneli vardır.
  - **Stock (Depo Personeli)**: Stok seviyelerini görebilir ve kritik stok seviyesindeki ürünleri yöneticilere bildirebilir. 1 adet Depo Görevlisi vardır.
  - **Manager (Müdür)**: Depo Görevlisi tarafından kritik stok seviyesindeki bildirilen ürünleri onaylayabilir, tüm satış kayıtlarını görüntüleyebilir. 1 adet Müdür vardır.

🏷️ **Ürün Kategorileri ve Detayları**:
  
  - Kategoriler --> İçecekler, Kasa Önü Ürünler
  - Ürünler --> Su, Soda, Soğuk Çay, Gazlı İçecek, Enerji İçeceği, Gazlı İçecek, Meyve Suyu // Protein Bar, Çikolata, Sakız 
  - Ürün Detayları --> Marka, İsim, Aroma, Fiyat, Stok Durumu

🛠️ **Modeller**

 - Category -- > Ürünlerin ait olduğu kategoriler (İçecekler, Kasa Önü Ürünler)
 - Product	--> Ürün detayları (Marka, İsim, Aroma, Fiyat, Stok Durumu). 
 - Sales_Record --> Yapılan her bir satışın kaydı (Ürün, Satıcı, Miktar, Toplam Fiyat, Tarih). 

📄 **Ürünlerin Bulunduğu .csv Uzantılı Dosya**: 
 - `products.csv` dosyası ile ürünleri hızlıca ekleyebilirsiniz.

🔔 **Bildirim Sistemi**

 - Satış Personeli, satış yapınca sattığı ürüne dair mesajı görebilir
 - Depo Görevlisi, kritik stok seviyelerine gelmiş ürünleri  görebilir
 - Müdür, gelen bildirimi onaylayınca onay mesajı görebilir

## 🛠️ Kurulum

1. Repo klonlayın:
git clone https://github.com/kullanici/kafe-stok-takip.git
cd kafe-stok-takip

2. Sanal ortam oluşturun ve aktifleştirin:
python -m venv menv
source venv/bin/activate   # Windows: menv\Scripts\activate

3. Gerekli paketleri yükleyin:
pip install -r requirements.txt

4. Veritabanı migrasyonlarını uygulayın:
python manage.py makemigrations
python manage.py migrate

5. Süper kullanıcı oluşturun (admin paneli için):
python manage.py createsuperuser
Sunucuyu çalıştırın:

6. Kullanıcı Gruplarını ve Gerekli Veriyi Oluşturun
Projeyi başlattıktan sonra, Django admin panelinden (/admin) giriş yaparak 'Sale', 'Stock' ve 'Manager' gruplarını oluşturmalı ve ilgili kullanıcıları bu gruplara atamalısınız.

Ayrıca, inventory/products.csv dosyasının projenin çalıştırıldığı dizinde mevcut olduğundan emin olun. sale_dashboard fonksiyonu bu dosyayı okuyarak ürünleri veritabanına ekler.

7. Sunucuyu çalıştırın
python manage.py runserver

İletişim
Proje Sahibi: [Mehmet Tanık]
GitHub: [https://github.com/Mhmttnk]
Linkedln: [https://www.linkedin.com/in/mehmet-tan%C4%B1k/]

