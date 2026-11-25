<template>
  <div class="about-background">
    <Navbar />
    <div class="container">
      <!-- Üst Tanıtım Bölümü -->
      <div class="hero-card">
        <span class="eyebrow">KURUMSAL & HAKKIMIZDA</span>
        <h1 class="page-title">Yeni Nesil Araç Kiralama Deneyimi</h1>
        <p class="hero-desc">
          Modern filomuz, şeffaf fiyatlandırma politikamız ve dakikalar içinde tamamlanan online rezervasyon altyapımızla şehir içi ve şehirler arası yolculuklarınızı konforlu hale getiriyoruz.
        </p>
      </div>

      <!-- Öne Çıkan Rakamlar -->
      <div class="stats-grid">
        <div class="stat-card">
          <span class="stat-number">4 Büyükşehir</span>
          <span class="stat-label">Ankara, Bursa, İstanbul ve İzmir</span>
        </div>
        <div class="stat-card">
          <span class="stat-number">12+ Şube</span>
          <span class="stat-label">Merkezi Lokasyon ve Havalimanı Teslimat</span>
        </div>
        <div class="stat-card">
          <span class="stat-number">13 Farklı Model</span>
          <span class="stat-label">Ekonomik, SUV, Prestij ve Hafif Ticari</span>
        </div>
        <div class="stat-card">
          <span class="stat-number">7/24 Destek</span>
          <span class="stat-label">Kesintisiz Yol Yardım ve Müşteri Hizmetleri</span>
        </div>
      </div>

      <!-- Nasıl Çalışır? (İşleyiş Adımları) -->
      <div class="section-block">
        <h2 class="section-title">Kiralama İşleyişimiz Nasıl Çalışır?</h2>
        <div class="steps-grid">
          <div class="step-card">
            <div class="step-number">01</div>
            <h3>Aracınızı Seçin</h3>
            <p>
              B, C, D segment binek araçlardan C-SUV ve E-SUV modellere, ayrıca hafif ticari seçeneklere kadar ihtiyacınıza uygun aracı günlük şeffaf fiyatlarıyla inceleyin.
            </p>
          </div>

          <div class="step-card">
            <div class="step-number">02</div>
            <h3>Şehir, Şube ve Tarih Belirleyin</h3>
            <p>
              <strong>Ankara, Bursa, İstanbul</strong> veya <strong>İzmir</strong> illerindeki size en yakın şubemizi ve teslim alma – bırakma tarihlerinizi seçerek rezervasyon talebinizi oluşturun.
            </p>
          </div>

          <div class="step-card">
            <div class="step-number">03</div>
            <h3>Hızlı Onay ve Teslimat</h3>
            <p>
              Rezervasyonunuz ekibimiz tarafından onaylandıktan sonra seçtiğiniz şubeden bakımları tamamlanmış, temiz ve tam donanımlı aracınızı beklemeden teslim alın.
            </p>
          </div>
        </div>
      </div>

      <!-- Hizmet Bölgelerimiz ve Alt Aksiyon -->
      <div class="bottom-banner">
        <div class="banner-text">
          <h3>Hizmet Verdiğimiz Şehirler</h3>
          <p>
            <strong>Ankara</strong> (Kızılay, Çankaya), <strong>Bursa</strong> (Nilüfer, Osmangazi, Mudanya), 
            <strong>İstanbul</strong> (Beşiktaş, Kadıköy) ve <strong>İzmir</strong> (Alsancak, Bornova, Adnan Menderes Havalimanı) 
            başta olmak üzere geniş şube ağımızla yanınızdayız.
          </p>
        </div>
        <div class="banner-actions">
          <router-link to="/offices" class="btn-secondary">Ofisleri İncele</router-link>
          <router-link to="/" class="btn-primary">Araç Kirala →</router-link>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import Navbar from '../components/Navbar.vue';
</script>

<style scoped>
@import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700&display=swap');

/* Arka Plan: frontend/public/bg5.jpg - Dengeli Dumanlı Füme Perde */
.about-background {
  min-height: 100vh;
  font-family: 'Plus Jakarta Sans', -apple-system, BlinkMacSystemFont, sans-serif;
  background-image: linear-gradient(
    to bottom,
    rgba(24, 24, 27, 0.42) 0%,
    rgba(24, 24, 27, 0.58) 55%,
    rgba(24, 24, 27, 0.76) 100%
  ), url('/bg5.jpg');
  background-size: cover;
  background-position: center;
  background-repeat: no-repeat;
  background-attachment: fixed;
  padding-bottom: 4.5rem;
}

.container {
  max-width: 1200px;
  margin: 0 auto;
  padding: 2.25rem 1.25rem;
}

/* Üst Tanıtım Kartı - Dumanlı Antrasit Cam */
.hero-card {
  background: rgba(32, 34, 39, 0.76);
  backdrop-filter: blur(14px);
  -webkit-backdrop-filter: blur(14px);
  border: 1px solid rgba(255, 255, 255, 0.14);
  border-radius: 1rem;
  padding: 2rem 2.25rem;
  margin-bottom: 1.75rem;
  box-shadow: 0 12px 30px rgba(0, 0, 0, 0.35);
}

.eyebrow {
  display: inline-block;
  font-size: 0.72rem;
  font-weight: 700;
  letter-spacing: 1.4px;
  color: #6ee7b7;
  background: rgba(16, 185, 129, 0.16);
  border: 1px solid rgba(110, 231, 183, 0.3);
  padding: 0.26rem 0.7rem;
  border-radius: 0.4rem;
  margin-bottom: 0.75rem;
}

.page-title {
  color: #f4f4f5;
  font-size: 1.85rem;
  font-weight: 700;
  margin: 0 0 0.65rem 0;
  letter-spacing: -0.02em;
}

.hero-desc {
  color: #d4d4d8;
  font-size: 0.98rem;
  line-height: 1.65;
  margin: 0;
  max-width: 820px;
}

/* İstatistik Kartları */
.stats-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(230px, 1fr));
  gap: 1.25rem;
  margin-bottom: 2.25rem;
}

.stat-card {
  background: rgba(32, 34, 39, 0.74);
  backdrop-filter: blur(12px);
  -webkit-backdrop-filter: blur(12px);
  border: 1px solid rgba(255, 255, 255, 0.12);
  border-radius: 0.85rem;
  padding: 1.35rem 1.5rem;
  display: flex;
  flex-direction: column;
  gap: 0.35rem;
  box-shadow: 0 8px 22px rgba(0, 0, 0, 0.3);
}

.stat-number {
  color: #34d399;
  font-size: 1.35rem;
  font-weight: 700;
}

.stat-label {
  color: #d4d4d8;
  font-size: 0.86rem;
  font-weight: 500;
}

/* İşleyiş Bölümü */
.section-block {
  margin-bottom: 2.25rem;
}

.section-title {
  display: inline-block;
  background: rgba(32, 34, 39, 0.76);
  backdrop-filter: blur(10px);
  padding: 0.55rem 1.15rem;
  border-radius: 0.65rem;
  border: 1px solid rgba(255, 255, 255, 0.14);
  color: #f4f4f5;
  font-size: 1.3rem;
  font-weight: 700;
  margin: 0 0 1.25rem 0;
  box-shadow: 0 4px 14px rgba(0, 0, 0, 0.28);
}

.steps-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
  gap: 1.5rem;
}

.step-card {
  background: rgba(32, 34, 39, 0.78);
  backdrop-filter: blur(14px);
  -webkit-backdrop-filter: blur(14px);
  border: 1px solid rgba(255, 255, 255, 0.12);
  border-radius: 0.9rem;
  padding: 1.65rem;
  box-shadow: 0 8px 24px rgba(0, 0, 0, 0.32);
  transition: transform 0.25s ease, box-shadow 0.25s ease, border-color 0.25s ease;
}

.step-card:hover {
  transform: translateY(-4px);
  box-shadow: 0 14px 30px rgba(0, 0, 0, 0.45);
  border-color: rgba(52, 211, 153, 0.45);
}

.step-number {
  display: inline-block;
  font-size: 0.82rem;
  font-weight: 700;
  color: #6ee7b7;
  background: rgba(16, 185, 129, 0.14);
  border: 1px solid rgba(110, 231, 183, 0.28);
  padding: 0.28rem 0.65rem;
  border-radius: 0.45rem;
  margin-bottom: 0.9rem;
}

.step-card h3 {
  color: #f4f4f5;
  font-size: 1.15rem;
  font-weight: 700;
  margin: 0 0 0.55rem 0;
}

.step-card p {
  color: #d4d4d8;
  font-size: 0.92rem;
  line-height: 1.6;
  margin: 0;
}

.step-card strong {
  color: #ffffff;
}

/* Alt Şehirler ve Yönlendirme Banner'ı */
.bottom-banner {
  background: rgba(32, 34, 39, 0.82);
  backdrop-filter: blur(14px);
  -webkit-backdrop-filter: blur(14px);
  border: 1px solid rgba(255, 255, 255, 0.14);
  border-radius: 1rem;
  padding: 1.75rem 2.15rem;
  display: flex;
  flex-wrap: wrap;
  justify-content: space-between;
  align-items: center;
  gap: 1.5rem;
  box-shadow: 0 10px 28px rgba(0, 0, 0, 0.36);
}

.banner-text {
  max-width: 720px;
}

.banner-text h3 {
  color: #f4f4f5;
  font-size: 1.2rem;
  font-weight: 700;
  margin: 0 0 0.4rem 0;
}

.banner-text p {
  color: #d4d4d8;
  font-size: 0.92rem;
  line-height: 1.6;
  margin: 0;
}

.banner-text strong {
  color: #6ee7b7;
}

.banner-actions {
  display: flex;
  gap: 0.85rem;
  flex-wrap: wrap;
}

.btn-secondary {
  background: rgba(255, 255, 255, 0.1);
  color: #f4f4f5;
  border: 1px solid rgba(255, 255, 255, 0.18);
  text-decoration: none;
  padding: 0.68rem 1.2rem;
  border-radius: 0.5rem;
  font-size: 0.88rem;
  font-weight: 600;
  transition: background 0.2s;
}

.btn-secondary:hover {
  background: rgba(255, 255, 255, 0.18);
}

.btn-primary {
  background: linear-gradient(135deg, #059669 0%, #047857 100%);
  color: #ffffff;
  text-decoration: none;
  padding: 0.68rem 1.3rem;
  border-radius: 0.5rem;
  font-size: 0.88rem;
  font-weight: 600;
  box-shadow: 0 4px 12px rgba(5, 150, 105, 0.3);
  transition: all 0.2s ease;
}

.btn-primary:hover {
  background: linear-gradient(135deg, #10b981 0%, #059669 100%);
  transform: translateY(-1px);
}
</style>