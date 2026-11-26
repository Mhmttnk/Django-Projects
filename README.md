# Django Projects

Bu depo, Python ve Django framework kullanarak geliştirdiğim projeleri içerir. Her proje kendi klasöründe yer almakta ve bağımsız olarak çalışmaktadır.

Depodaki ilk 5 proje klasik Django MVT (Model-View-Template) mimarisiyle **API kullanılmadan** geliştirilmiş olup, 6. proje **Django REST Framework (API) ve Vue.js** kullanılarak tam kapsamlı (Full-Stack) mimariyle oluşturulmuştur.

---

## Projeler

1. **Kitaplık Yönetim Sistemi (`1-Kitaplık Yönetim Sistemi`):** Kullanıcı kayıt ve giriş işlemleri, kitap ekleme, silme ve listeleme özellikleri. *(Django MVT - API'siz)*
2. **Film İnceleme Sistemi (`2-Film İnceleme Sistemi`):** Filmleri görüntüleme, değerlendirme puanı verme ve yorum oluşturma sistemi. *(Django MVT - API'siz)*
3. **Randevu Takip Sistemi (`3-Randevu Takip Sistemi`):** Kullanıcıların randevu talebi oluşturması ve mevcut randevularını takip etmesi. *(Django MVT - API'siz)*
4. **Teknik Servis Takip Sistemi (`4-Teknik Servis Takip Sistemi`):** Kullanıcı girişi, arızalı cihaz kaydı oluşturma ve servis durumunu güncelleme takibi. *(Django MVT - API'siz)*
5. **Kafe Stok Takip Sistemi (`5-Kafe Stok Takip Sistemi`):** Ürün stok yönetimi, satış takibi ve yönetici kontrol panelleri. *(Django MVT - API'siz)*
6. **Araç Kiralama Sistemi (`6-Araç Kiralama Sistemi`):** Şehir ve şube bazlı araç filtreleme, online rezervasyon oluşturma, kullanıcı kiralama geçmişi ve yönetici onay paneli. *(Django REST Framework + Vue.js 3 & JWT Auth)*

---

## Kurulum

Herhangi bir projeyi yerel ortamınızda çalıştırmak için:

1. **İlgili proje klasörüne girin:**
   ```bash
   cd "Proje-Klasor-Adi"
Sanal ortam oluşturun ve aktif edin:
python -m venv venv
# Windows:
venv\Scripts\activate
# macOS / Linux:
source venv/bin/activate

2-Gerekli paketleri yükleyin:
pip install -r requirements.txt

3- Veritabanı migrasyonlarını uygulayın ve sunucuyu başlatın:
python manage.py migrate
python manage.py runserver

(Not: 6. proje olan Araç Kiralama Sistemi için ek olarak frontend klasörüne girip npm install ve npm run dev komutlarıyla arayüz sunucusunu başlatmanız gerekmektedir. Detaylı kurulum adımları her projenin kendi klasöründeki README.md dosyasında yer almaktadır.)

## Kullanım
Sunucuyu başlattıktan sonra tarayıcınızdan http://127.0.0.1:8000/ adresine giderek uygulamaları test edebilirsiniz.

## Katkıda Bulunma
Projeler kişisel gelişim ve portföy amacıyla hazırlanmıştır. Fork ve Pull Request (PR) katkıları kabul edilir; ancak mevcut klasör yapısının korunmasına özen gösterilmelidir.

Herhangi bir soru veya işbirliği için bana GitHub üzerinden ulaşabilirsiniz:
Mehmet Tanık --> [@mhmttnk](https://github.com/Mhmttnk)