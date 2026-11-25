<template>
  <div class="page-background">
    <Navbar />
    <div class="container">
      <div class="header-section">
        <h1 class="page-title">Araç Filomuz</h1>
        <p class="page-subtitle">Konfor ve Performansı Bir Arada Deneyimleyin</p>
      </div>
      
      <!-- Araç Listesi Grid Yapısı -->
      <div v-if="loading" class="loading">Araçlar yükleniyor...</div>
      <div v-else class="car-grid">
        <div v-for="car in cars" :key="car.id" class="car-card">
          <!-- Araç Görseli -->
          <div class="car-image-wrapper">
            <img 
              :src="getCarImage(car)" 
              :alt="`${car.brand} ${car.model}`" 
              class="car-image"
              @error="handleImageError"
            />
            <span class="badge">{{ car.segment }} Segment</span>
          </div>

          <div class="car-info">
            <h3>{{ car.brand }} {{ car.model }}</h3>
            <div class="specs">
              <span class="spec-item">⛽ {{ car.fuel }}</span>
              <span class="spec-item">⚙️ {{ car.gear }}</span>
            </div>
            <div class="price-row">
              <span class="price"><strong>{{ car.daily_price }} ₺</strong> <small>/ gün</small></span>
            </div>
            <button class="btn-rent" @click="handleRentClick(car)">Hemen Kirala</button>
          </div>
        </div>
      </div>

      <!-- Kiralama Modal (Şehir, Şube ve Tarih Seçim Penceresi) -->
      <div v-if="selectedCar" class="modal-overlay" @click.self="closeModal">
        <div class="modal-content">
          <img :src="getCarImage(selectedCar)" class="modal-car-preview" alt="Araç" />
          <h2>{{ selectedCar.brand }} {{ selectedCar.model }} Kirala</h2>
          <p class="modal-price">Günlük Ücret: <strong>{{ selectedCar.daily_price }} ₺</strong></p>
          
          <form @submit.prevent="submitRental">
            <div class="form-group">
              <label>Şehir Seçiniz</label>
              <select v-model="selectedCityId" @change="rentalForm.branch = ''" required>
                <option value="" disabled>-- Şehir Seçin --</option>
                <option v-for="city in cities" :key="city.id" :value="city.id">
                  {{ city.city_name }}
                </option>
              </select>
            </div>

            <div class="form-group">
              <label>Teslim Alma / Bırakma Şubesi</label>
              <select v-model="rentalForm.branch" :disabled="!selectedCityId" required>
                <option value="" disabled>
                  {{ selectedCityId ? '-- Şube Seçin --' : 'Önce şehir seçiniz' }}
                </option>
                <option v-for="branch in filteredBranches" :key="branch.id" :value="branch.id">
                  {{ branch.branch_name }}
                </option>
              </select>
            </div>

            <div class="form-group">
              <label>Başlangıç Tarihi ve Saati</label>
              <input v-model="rentalForm.start_datetime" type="datetime-local" required />
            </div>
            
            <div class="form-group">
              <label>Bitiş Tarihi ve Saati</label>
              <input v-model="rentalForm.end_datetime" type="datetime-local" required />
            </div>

            <div class="modal-actions">
              <button type="button" class="btn-cancel" @click="closeModal">İptal</button>
              <button type="submit" class="btn-confirm" :disabled="submitting">
                {{ submitting ? 'Gönderiliyor...' : 'Rezervasyonu Tamamla' }}
              </button>
            </div>
          </form>
        </div>
      </div>

    </div>
  </div>
</template>

<script setup>
import { ref, computed, onMounted } from 'vue';
import { useRouter } from 'vue-router';
import Navbar from '../components/Navbar.vue';
import api from '../api';

const cars = ref([]);
const cities = ref([]);
const branches = ref([]);
const loading = ref(true);

const selectedCar = ref(null);
const selectedCityId = ref('');
const submitting = ref(false);

const router = useRouter();

const DEFAULT_CAR_IMAGE = 'https://images.unsplash.com/photo-1549317661-bd32c8ce0db2?auto=format&fit=crop&w=800&q=80';

const getCarImage = (car) => {
  if (!car || !car.image) return DEFAULT_CAR_IMAGE;
  if (car.image.startsWith('http')) return car.image;
  return `http://127.0.0.1:8000${car.image}`;
};

const handleImageError = (event) => {
  event.target.src = DEFAULT_CAR_IMAGE;
};

const rentalForm = ref({
  branch: '',
  start_datetime: '',
  end_datetime: ''
});

const filteredBranches = computed(() => {
  if (!selectedCityId.value) return [];
  return branches.value.filter(branch => branch.city === selectedCityId.value);
});

onMounted(async () => {
  try {
    const carsRes = await api.get('cars/');
    cars.value = carsRes.data;
  } catch (error) {
    console.error('Araçlar yüklenirken hata oluştu:', error);
  } finally {
    loading.value = false;
  }

  try {
    const [citiesRes, branchesRes] = await Promise.all([
      api.get('cities/'),
      api.get('branches/')
    ]);
    cities.value = citiesRes.data;
    branches.value = branchesRes.data;
  } catch (error) {
    console.error('Şehir/Şube yüklenirken hata oluştu:', error);
  }
});

const handleRentClick = (car) => {
  const token = localStorage.getItem('access_token');
  if (!token) {
    alert('Araç kiralamak için lütfen önce giriş yapın.');
    router.push('/login');
    return;
  }
  
  selectedCar.value = car;
};

const closeModal = () => {
  selectedCar.value = null;
  selectedCityId.value = '';
  rentalForm.value = {
    branch: '',
    start_datetime: '',
    end_datetime: ''
  };
};

const submitRental = async () => {
  try {
    submitting.value = true;

    const payload = {
      car: selectedCar.value.id,
      branch: rentalForm.value.branch,
      start_datetime: rentalForm.value.start_datetime,
      end_datetime: rentalForm.value.end_datetime
    };

    await api.post('rentals/', payload);
    alert('Rezervasyon talebiniz başarıyla oluşturuldu!');
    closeModal();
  } catch (error) {
    console.error('Kiralama Hata Detayı:', error.response?.data);
    if (error.response?.data) {
      alert('Django Hatası: ' + JSON.stringify(error.response.data));
    } else {
      alert('Sunucu ile bağlantı kurulamadı.');
    }
  } finally {
    submitting.value = false;
  }
};
</script>

<style scoped>
@import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700&display=swap');

/* Arka Plan: frontend/public/bg2.jpg */
.page-background {
  min-height: 100vh;
  font-family: 'Plus Jakarta Sans', -apple-system, BlinkMacSystemFont, sans-serif;
  background-image: linear-gradient(
    to bottom,
    rgba(10, 15, 28, 0.45) 0%,
    rgba(10, 15, 28, 0.65) 55%,
    rgba(10, 15, 28, 0.85) 100%
  ), url('/bg2.jpg');
  background-size: cover;
  background-position: center;
  background-repeat: no-repeat;
  background-attachment: fixed;
  padding-bottom: 4rem;
}

.container {
  max-width: 1200px;
  margin: 0 auto;
  padding: 2rem 1rem;
}

.header-section {
  margin-bottom: 2rem;
}

.page-title {
  color: #f8fafc;
  font-size: 2.1rem;
  font-weight: 700;
  margin: 0 0 0.4rem 0;
  text-shadow: 0 4px 12px rgba(0, 0, 0, 0.8);
  letter-spacing: -0.5px;
}

.page-subtitle {
  color: #cbd5e1;
  font-size: 1rem;
  margin: 0;
  text-shadow: 0 2px 6px rgba(0, 0, 0, 0.8);
}

.car-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(290px, 1fr));
  gap: 1.75rem;
}

/* Koyu Buzlu Cam (Dark Glassmorphism) Kart Tasarımı */
.car-card {
  background: rgba(15, 23, 42, 0.78);
  backdrop-filter: blur(12px);
  -webkit-backdrop-filter: blur(12px);
  border-radius: 0.9rem;
  box-shadow: 0 10px 25px rgba(0, 0, 0, 0.45);
  border: 1px solid rgba(255, 255, 255, 0.12);
  overflow: hidden;
  display: flex;
  flex-direction: column;
  transition: transform 0.25s ease, box-shadow 0.25s ease, border-color 0.25s ease;
}

.car-card:hover {
  transform: translateY(-6px);
  box-shadow: 0 16px 32px rgba(0, 0, 0, 0.65);
  border-color: rgba(59, 130, 246, 0.6);
}

.car-image-wrapper {
  position: relative;
  width: 100%;
  height: 190px;
  background-color: #0f172a;
  overflow: hidden;
}

.car-image {
  width: 100%;
  height: 100%;
  object-fit: cover;
  transition: transform 0.35s ease;
}

.car-card:hover .car-image {
  transform: scale(1.04);
}

/* Kurumsal Buz Mavisi Segment Rozeti */
.badge {
  position: absolute;
  top: 0.75rem;
  right: 0.75rem;
  background: rgba(15, 23, 42, 0.88);
  backdrop-filter: blur(4px);
  color: #60a5fa;
  border: 1px solid rgba(96, 165, 250, 0.4);
  padding: 0.28rem 0.65rem;
  border-radius: 0.4rem;
  font-size: 0.75rem;
  font-weight: 600;
  letter-spacing: 0.3px;
}

.car-info {
  padding: 1.35rem;
  display: flex;
  flex-direction: column;
  flex-grow: 1;
}

.car-info h3 {
  margin: 0 0 0.75rem 0;
  color: #f8fafc;
  font-size: 1.22rem;
  font-weight: 600;
}

.specs {
  display: flex;
  gap: 0.75rem;
  font-size: 0.85rem;
  color: #cbd5e1;
  margin-bottom: 1.25rem;
}

.spec-item {
  background: rgba(255, 255, 255, 0.07);
  padding: 0.3rem 0.6rem;
  border-radius: 0.35rem;
  border: 1px solid rgba(255, 255, 255, 0.08);
}

.price-row {
  margin: auto 0 1rem 0;
  padding-top: 0.75rem;
  border-top: 1px solid rgba(255, 255, 255, 0.1);
}

.price {
  font-size: 1.35rem;
  color: #34d399;
}

.price small {
  font-size: 0.85rem;
  color: #94a3b8;
  font-weight: 400;
}

/* Safir Mavi Buton */
.btn-rent {
  width: 100%;
  font-family: inherit;
  background: linear-gradient(135deg, #2563eb 0%, #1d4ed8 100%);
  color: #ffffff;
  border: none;
  padding: 0.8rem;
  border-radius: 0.5rem;
  font-weight: 600;
  font-size: 0.95rem;
  letter-spacing: 0.3px;
  cursor: pointer;
  box-shadow: 0 4px 12px rgba(37, 99, 235, 0.35);
  transition: all 0.2s ease;
}

.btn-rent:hover {
  background: linear-gradient(135deg, #3b82f6 0%, #2563eb 100%);
  box-shadow: 0 6px 16px rgba(59, 130, 246, 0.5);
  transform: translateY(-1px);
}

.loading {
  text-align: center;
  font-size: 1.2rem;
  color: #f8fafc;
  font-weight: 500;
  padding: 3rem 0;
}

/* Koyu Tema Modal Stilleri */
.modal-overlay {
  position: fixed;
  top: 0;
  left: 0;
  width: 100%;
  height: 100%;
  background: rgba(5, 8, 15, 0.78);
  backdrop-filter: blur(5px);
  display: flex;
  justify-content: center;
  align-items: center;
  z-index: 1000;
}

.modal-content {
  background: #0f172a;
  font-family: 'Plus Jakarta Sans', -apple-system, BlinkMacSystemFont, sans-serif;
  color: #f8fafc;
  border: 1px solid rgba(255, 255, 255, 0.14);
  box-shadow: 0 20px 40px rgba(0, 0, 0, 0.7);
  padding: 1.75rem;
  border-radius: 0.9rem;
  width: 100%;
  max-width: 450px;
  max-height: 90vh;
  overflow-y: auto;
}

.modal-content h2 {
  margin: 0 0 0.35rem 0;
  font-size: 1.35rem;
}

.modal-price {
  color: #cbd5e1;
  margin: 0 0 0.75rem 0;
}

.modal-price strong {
  color: #34d399;
}

.modal-car-preview {
  width: 100%;
  height: 155px;
  object-fit: cover;
  border-radius: 0.5rem;
  margin-bottom: 1rem;
  border: 1px solid rgba(255, 255, 255, 0.1);
}

.form-group {
  margin-top: 1rem;
}

.form-group label {
  display: block;
  margin-bottom: 0.4rem;
  font-size: 0.9rem;
  font-weight: 500;
  color: #cbd5e1;
}

.form-group input,
.form-group select {
  width: 100%;
  font-family: inherit;
  padding: 0.65rem;
  border: 1px solid rgba(255, 255, 255, 0.16);
  border-radius: 0.45rem;
  box-sizing: border-box;
  background-color: #1e293b;
  color: #f8fafc;
  color-scheme: dark;
}

.form-group input:focus,
.form-group select:focus {
  outline: none;
  border-color: #3b82f6;
}

.form-group select:disabled {
  background-color: #0b1120;
  color: #64748b;
  cursor: not-allowed;
}

.modal-actions {
  display: flex;
  justify-content: flex-end;
  gap: 0.85rem;
  margin-top: 1.6rem;
}

.btn-cancel {
  font-family: inherit;
  background: rgba(255, 255, 255, 0.1);
  color: #e2e8f0;
  border: 1px solid rgba(255, 255, 255, 0.15);
  padding: 0.65rem 1.2rem;
  border-radius: 0.45rem;
  cursor: pointer;
  transition: background 0.2s;
}

.btn-cancel:hover {
  background: rgba(255, 255, 255, 0.18);
}

.btn-confirm {
  font-family: inherit;
  background: linear-gradient(135deg, #2563eb 0%, #1d4ed8 100%);
  color: white;
  border: none;
  padding: 0.65rem 1.3rem;
  border-radius: 0.45rem;
  font-weight: 600;
  cursor: pointer;
  box-shadow: 0 4px 12px rgba(37, 99, 235, 0.35);
}

.btn-confirm:hover {
  background: linear-gradient(135deg, #3b82f6 0%, #2563eb 100%);
}
</style>