<template>
  <div>
    <Navbar />
    <div class="container">
      <h2>Kiralamalarım</h2>

      <div v-if="loading" class="loading">Kiralama geçmişiniz yükleniyor...</div>
      
      <div v-else-if="rentals.length === 0" class="no-data">
        <p>Henüz gerçekleşmiş veya bekleyen bir kiralama işleminiz bulunmuyor.</p>
        <router-link to="/" class="btn-browse">Araçlara Göz At</router-link>
      </div>

      <div v-else class="rental-list">
        <div v-for="rental in rentals" :key="rental.id" class="rental-card">
          <div class="rental-header">
            <h3>{{ rental.car_brand || 'Araç' }} {{ rental.car_model || `#${rental.car}` }}</h3>
            <span :class="['status-badge', rental.status]">
              {{ getStatusText(rental.status) }}
            </span>
          </div>

          <div class="rental-body">
            <div class="info-row">
              <span><strong>Başlangıç:</strong> {{ formatDate(rental.start_datetime) }}</span>
              <span><strong>Bitiş:</strong> {{ formatDate(rental.end_datetime) }}</span>
            </div>
            
            <div class="info-row highlight">
              <span><strong>Kiralama Süresi:</strong> {{ calculateDays(rental.start_datetime, rental.end_datetime) }} Gün</span>
              <span class="total-price"><strong>Toplam Tutar:</strong> {{ rental.total_price }} TL</span>
            </div>

            <p v-if="rental.status === 'rejected' && rental.rejection_reason" class="rejection-reason">
              <strong>Red Nedeni:</strong> {{ rental.rejection_reason }}
            </p>
          </div>
        </div>
      </div>

    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue';
import Navbar from '../components/Navbar.vue';
import api from '../api';

const rentals = ref([]);
const loading = ref(true);

const fetchRentals = async () => {
  try {
    const response = await api.get('rentals/');
    console.log("Django'dan Gelen Kiralamalar:", response.data);
    rentals.value = response.data;
  } catch (error) {
    console.error('Kiralamalar çekilirken hata oluştu:', error.response?.data || error);
  } finally {
    loading.value = false;
  }
};

onMounted(() => {
  fetchRentals();
});

// Gün sayısını hesaplayan fonksiyon
const calculateDays = (startStr, endStr) => {
  if (!startStr || !endStr) return 1;
  const start = new Date(startStr);
  const end = new Date(endStr);
  const diffMs = end - start;
  
  if (diffMs <= 0) return 1;
  
  // 1 gün = 1000ms * 60sn * 60dk * 24saat
  const days = Math.ceil(diffMs / (1000 * 60 * 60 * 24));
  return days;
};
// Türkçe durum metinleri
const getStatusText = (status) => {
  const statusMap = {
    pending: 'Beklemede',
    approved: 'Onaylandı',
    rejected: 'Reddedildi'
  };
  return statusMap[status] || status;
};

// Okunabilir tarih formatı
const formatDate = (dateString) => {
  if (!dateString) return '-';
  const date = new Date(dateString);
  return date.toLocaleString('tr-TR', {
    timeZone: 'Europe/Istanbul',
    day: '2-digit',
    month: '2-digit',
    year: 'numeric',
    hour: '2-digit',
    minute: '2-digit'
  });
};
</script>

<style scoped>
.container {
  max-width: 900px;
  margin: 2rem auto;
  padding: 0 1rem;
}
.loading, .no-data {
  text-align: center;
  margin-top: 3rem;
  color: #6b7280;
  font-size: 1.1rem;
}
.btn-browse {
  display: inline-block;
  margin-top: 1rem;
  background-color: #2563eb;
  color: white;
  padding: 0.6rem 1.2rem;
  border-radius: 0.375rem;
  text-decoration: none;
  font-weight: bold;
}
.rental-list {
  display: flex;
  flex-direction: column;
  gap: 1.25rem;
  margin-top: 1.5rem;
}
.rental-card {
  background: white;
  border-radius: 0.5rem;
  padding: 1.5rem;
  border: 1px solid #e5e7eb;
  box-shadow: 0 2px 4px rgba(0,0,0,0.05);
}
.rental-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  border-bottom: 1px solid #f3f4f6;
  padding-bottom: 0.75rem;
  margin-bottom: 0.75rem;
}
.rental-header h3 {
  margin: 0;
  color: #1f2937;
}
.status-badge {
  padding: 0.3rem 0.8rem;
  border-radius: 1rem;
  font-size: 0.85rem;
  font-weight: bold;
}
.status-badge.pending {
  background-color: #fef3c7;
  color: #d97706;
}
.status-badge.approved {
  background-color: #d1fae5;
  color: #059669;
}
.status-badge.rejected {
  background-color: #fee2e2;
  color: #dc2626;
}
.info-row {
  display: flex;
  justify-content: space-between;
  margin-bottom: 0.5rem;
  color: #4b5563;
}
.info-row.highlight {
  margin-top: 0.75rem;
  padding-top: 0.75rem;
  border-top: 1px dashed #e5e7eb;
}
.total-price {
  color: #059669;
  font-size: 1.15rem;
}
.rejection-reason {
  color: #dc2626;
  background: #fef2f2;
  padding: 0.5rem 0.75rem;
  border-radius: 0.375rem;
  margin-top: 0.75rem;
  font-size: 0.9rem;
}
</style>