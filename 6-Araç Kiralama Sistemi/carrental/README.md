# 🚗 RentACar — Full-Stack Araç Kiralama Sistemi

**Django REST Framework** ve **Vue.js 3** kullanılarak geliştirilmiş modern, rol tabanlı yetkilendirmeye (JWT) sahip tam kapsamlı bir araç kiralama platformudur. Kullanıcılar şehir ve şube bazlı araç müsaitliğini inceleyip rezervasyon oluşturabilirken; yöneticiler kiralama taleplerini panel üzerinden yönetebilir.

---

## ✨ Öne Çıkan Özellikler

* **Araç Filosu & Segment Yönetimi:** Ekonomik (B/C/D), SUV (C-SUV/E-SUV) ve Hafif Ticari segmentlerdeki araçların yakıt, vites ve günlük fiyat bilgileriyle listelenmesi.
* **Şehir & Şube Ağı:** Ankara, Bursa, İstanbul ve İzmir illerindeki merkezi şubeler ve havalimanı teslimat noktalarının şehir bazlı filtrelenmesi.
* **Online Rezervasyon Sistemi:** Şehir, şube, teslim alma ve iade tarih/saat seçimiyle kiralama talebi oluşturma ve kullanıcıya özel *"Kiralamalarım"* ekranı.
* **Yönetim Paneli (Admin):** Personel/yönetici yetkisine sahip kullanıcılar için tüm kiralama taleplerini görüntüleme ve yönetme arayüzü.
* **JWT Kimlik Doğrulama:** Güvenli kullanıcı kayıt, giriş ve rol tabanlı erişim kontrolü.
* **Modern Arayüz (Glassmorphism UI):** Plus Jakarta Sans tipografisi ve duyarlı (responsive) kart mimarisiyle tasarlanmış kullanıcı deneyimi.

---

## 🛠️ Kullanılan Teknolojiler

| Katman | Teknolojiler |
| :--- | :--- |
| **Backend** | Python, Django, Django REST Framework (DRF), SimpleJWT, SQLite |
| **Frontend** | Vue.js 3 (Composition API), Vue Router, Axios, Vite |
| **Stil & Tasarım** | Modern CSS3 (Glassmorphism), Plus Jakarta Sans |

---

## 📁 Proje Klasör Yapısı

```text
carrental/
├── 📂 carrental/       # Django ana proje ayarları ve URL yapılandırması
├── 📂 rental/          # Araç, şehir, şube ve kiralama modelleri, API view ve serializer'ları
├── 📂 frontend/        # Vue.js 3 istemci uygulaması
│   ├── 📂 public/      # Statik görseller ve arka plan dosyaları
│   └── 📂 src/
│       ├── components/ # Navbar vb. ortak bileşenler
│       ├── router/     # Sayfa yönlendirme ayarları (index.js)
│       └── views/      # Home, Offices, About, Login, Register, Rentals, Admin sayfaları
├── 📂 media/           # Yüklenen araç görselleri
├── 📄 cars.csv         # Örnek araç veri seti
├── 📄 manage.py
└── 📄 requirements.txt
🚀 Kurulum ve Çalıştırma
Projeyi yerel ortamınızda çalıştırmak için aşağıdaki adımları sırasıyla izleyin:

1️⃣ Repoyu Klonlayın
Bash
git clone https://github.com/Mhmttnk/Django-Projects.git
cd "Django-Projects/6-Araç Kiralama Sistemi/carrental"

2️⃣ Backend Kurulumu (Django)
Bash
# Sanal ortam oluşturun ve aktif edin
python -m venv mvenv

# Windows:
mvenv\Scripts\activate
# macOS / Linux:
# source mvenv/bin/activate

# Gerekli Python paketlerini yükleyin
pip install -r requirements.txt

# Veritabanı tablolarını oluşturun ve sunucuyu başlatın
python manage.py migrate
python manage.py runserver
Backend API varsayılan olarak [http://127.0.0.1:8000](http://127.0.0.1:8000) adresinde çalışacaktır.

3️⃣ Frontend Kurulumu (Vue.js)
Yeni bir terminal sekmesi açarak frontend klasörüne geçin:

Bash
cd frontend
npm install
npm run dev
Frontend arayüzü varsayılan olarak http://localhost:5173 adresinde açılacaktır.

📄 Lisans
Bu proje eğitim ve portföy geliştirme amacıyla oluşturulmuştur.

📱 İletişim
Herhangi bir soru veya işbirliği için bana GitHub üzerinden ulaşabilirsiniz: 
Mehmet Tanık --> https://github.com/Mhmttnk 