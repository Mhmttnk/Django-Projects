<template>
  <div class="offices-background">
    <Navbar />
    <div class="container">
      <!-- Üst Başlık ve Şehir Filtreleri -->
      <div class="top-bar">
        <div class="header-section">
          <h1 class="page-title">Kiralama Ofislerimiz</h1>
          <p class="page-subtitle">Türkiye Genelindeki 5 Şehir, 16 Ayrı Noktada Kesintisiz Teslimat</p>
        </div>

        <!-- Şehir Filtre Hapları -->
        <div class="city-filters" v-if="!loading">
          <button 
            class="filter-pill" 
            :class="{ active: selectedCity === 'ALL' }"
            @click="selectedCity = 'ALL'"
          >
            Tümü ({{ officeList.length }})
          </button>
          <button 
            v-for="city in uniqueCities" 
            :key="city"
            class="filter-pill"
            :class="{ active: selectedCity === city }"
            @click="selectedCity = city"
          >
            {{ city }}
          </button>
        </div>
      </div>

      <div v-if="loading" class="loading">Ofisler yükleniyor...</div>
      
      <!-- Modern Yatay Kart Grid Yapısı -->
      <div v-else class="offices-grid">
        <div v-for="office in filteredOffices" :key="office.id" class="office-card">
          <div class="card-top">
            <span class="city-tag">{{ office.cityName }}</span>
          </div>

          <div class="card-body">
            <h3 class="branch-title">{{ office.branch_name }}</h3>
            <p class="branch-sub">Teslim Alma & İade Noktası</p>
          </div>

          <div class="card-footer">
            <div class="hours">
              <span class="clock-icon">🕒</span>
              <span>08:00 – 22:00</span>
            </div>
            <router-link to="/" class="btn-explore">
              Araçları Gör <span class="arrow">→</span>
            </router-link>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, computed, onMounted } from 'vue';
import Navbar from '../components/Navbar.vue';
import api from '../api';

const cities = ref([]);
const branches = ref([]);
const loading = ref(true);
const selectedCity = ref('ALL');

const officeList = computed(() => {
  return branches.value
    .map(branch => {
      const foundCity = cities.value.find(c => c.id === branch.city);
      return {
        ...branch,
        cityName: foundCity ? foundCity.city_name : 'Diğer'
      };
    })
    .sort((a, b) => {
      const cityCompare = a.cityName.localeCompare(b.cityName, 'tr');
      if (cityCompare !== 0) return cityCompare;
      return a.branch_name.localeCompare(b.branch_name, 'tr');
    });
});

const uniqueCities = computed(() => {
  const names = officeList.value.map(o => o.cityName);
  return [...new Set(names)].sort((a, b) => a.localeCompare(b, 'tr'));
});

const filteredOffices = computed(() => {
  if (selectedCity.value === 'ALL') return officeList.value;
  return officeList.value.filter(o => o.cityName === selectedCity.value);
});

onMounted(async () => {
  try {
    const [citiesRes, branchesRes] = await Promise.all([
      api.get('cities/'),
      api.get('branches/')
    ]);
    cities.value = citiesRes.data;
    branches.value = branchesRes.data;
  } catch (error) {
    console.error('Ofis verileri yüklenirken hata oluştu:', error);
  } finally {
    loading.value = false;
  }
});
</script>

<style scoped>
@import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700&display=swap');

.offices-background {
  min-height: 100vh;
  font-family: 'Plus Jakarta Sans', -apple-system, BlinkMacSystemFont, sans-serif;
  background-image: linear-gradient(
    to bottom,
    rgba(248, 250, 252, 0.45) 0%,
    rgba(241, 245, 249, 0.65) 55%,
    rgba(226, 232, 240, 0.82) 100%
  ), url('/bg4.jpg');
  background-size: cover;
  background-position: center;
  background-repeat: no-repeat;
  background-attachment: fixed;
  padding-bottom: 5rem;
}

.container {
  max-width: 1200px;
  margin: 0 auto;
  padding: 2rem 1.25rem;
}

/* Üst Başlık ve Filtre Alanı */
.top-bar {
  display: flex;
  flex-direction: column;
  gap: 1.25rem;
  margin-bottom: 2.25rem;
}

.header-section {
  background: rgba(255, 255, 255, 0.82);
  backdrop-filter: blur(14px);
  -webkit-backdrop-filter: blur(14px);
  padding: 1.15rem 1.6rem;
  border-radius: 0.9rem;
  border: 1px solid rgba(255, 255, 255, 0.95);
  box-shadow: 0 8px 30px rgba(15, 23, 42, 0.06);
  max-width: fit-content;
}

.eyebrow {
  display: inline-block;
  font-size: 0.68rem;
  font-weight: 700;
  letter-spacing: 1.4px;
  color: #854d0e;
  background: #fef9c3;
  padding: 0.2rem 0.55rem;
  border-radius: 0.35rem;
  margin-bottom: 0.45rem;
}

.page-title {
  color: #0f172a;
  font-size: 1.55rem;
  font-weight: 700;
  margin: 0 0 0.25rem 0;
  letter-spacing: -0.02em;
  line-height: 1.25;
}

.page-subtitle {
  color: #475569;
  font-size: 0.9rem;
  font-weight: 400;
  margin: 0;
}

/* Şehir Filtre Butonları */
.city-filters {
  display: flex;
  flex-wrap: wrap;
  gap: 0.6rem;
}

.filter-pill {
  background: rgba(255, 255, 255, 0.85);
  backdrop-filter: blur(8px);
  color: #334155;
  border: 1px solid rgba(203, 213, 225, 0.8);
  padding: 0.5rem 1.1rem;
  border-radius: 999px;
  font-family: inherit;
  font-size: 0.85rem;
  font-weight: 600;
  cursor: pointer;
  transition: all 0.2s ease;
  box-shadow: 0 2px 8px rgba(15, 23, 42, 0.04);
}

.filter-pill:hover {
  background: #ffffff;
  color: #0f172a;
  border-color: #94a3b8;
  transform: translateY(-1px);
}

.filter-pill.active {
  background: #1e293b;
  color: #fef3c7;
  border-color: #1e293b;
  box-shadow: 0 4px 12px rgba(30, 41, 59, 0.2);
}

/* Kart Grid Düzeni */
.offices-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(275px, 1fr));
  gap: 1.35rem;
}

.office-card {
  background: rgba(255, 255, 255, 0.88);
  backdrop-filter: blur(16px);
  -webkit-backdrop-filter: blur(16px);
  border-radius: 1rem;
  border: 1px solid rgba(255, 255, 255, 0.95);
  box-shadow: 0 6px 20px rgba(15, 23, 42, 0.06);
  padding: 1.35rem 1.45rem;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  transition: transform 0.25s ease, box-shadow 0.25s ease, border-color 0.25s ease;
}

.office-card:hover {
  transform: translateY(-5px);
  box-shadow: 0 16px 32px rgba(15, 23, 42, 0.12);
  border-color: rgba(161, 98, 7, 0.45);
}

/* Kart Üst Satır */
.card-top {
  display: flex;
  align-items: center;
  margin-bottom: 1rem;
}

.city-tag {
  font-size: 0.78rem;
  font-weight: 700;
  letter-spacing: 0.4px;
  color: #713f12;
  background: rgba(254, 243, 199, 0.85);
  border: 1px solid rgba(217, 119, 6, 0.22);
  padding: 0.26rem 0.75rem;
  border-radius: 0.45rem;
}

/* Kart Orta Alan */
.card-body {
  margin-bottom: 1.25rem;
}

.branch-title {
  color: #0f172a;
  font-size: 1.18rem;
  font-weight: 700;
  margin: 0 0 0.25rem 0;
  letter-spacing: -0.02em;
}

.branch-sub {
  color: #64748b;
  font-size: 0.82rem;
  font-weight: 400;
  margin: 0;
}

/* Kart Alt Satır */
.card-footer {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding-top: 0.9rem;
  border-top: 1px solid rgba(226, 232, 240, 0.85);
}

.hours {
  display: flex;
  align-items: center;
  gap: 0.35rem;
  font-size: 0.8rem;
  font-weight: 500;
  color: #475569;
}

.btn-explore {
  display: inline-flex;
  align-items: center;
  gap: 0.3rem;
  background: #1e293b;
  color: #ffffff;
  text-decoration: none;
  padding: 0.46rem 0.88rem;
  border-radius: 0.5rem;
  font-size: 0.82rem;
  font-weight: 600;
  transition: all 0.2s ease;
}

.btn-explore:hover {
  background: #854d0e;
  color: #fef9c3;
}

.btn-explore .arrow {
  transition: transform 0.2s ease;
}

.btn-explore:hover .arrow {
  transform: translateX(3px);
}

.loading {
  text-align: center;
  font-size: 1.1rem;
  color: #1e293b;
  font-weight: 600;
  padding: 4rem 0;
}
</style>