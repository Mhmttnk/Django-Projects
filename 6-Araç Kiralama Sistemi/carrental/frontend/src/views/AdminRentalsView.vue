<template>
  <div>
    <Navbar />
    <div class="container">
      <div class="header">
        <h2>Personel Rezervasyon Yönetim Paneli</h2>
        <button class="btn-refresh" @click="fetchRentals">Listeyi Yenile</button>
      </div>

      <div v-if="loading" class="loading">Rezervasyonlar yükleniyor...</div>

      <div v-else-if="errorMessage" class="error-box">
        {{ errorMessage }}
      </div>

      <div v-else-if="rentals.length === 0" class="no-data">
        Henüz hiç rezervasyon kaydı bulunmuyor.
      </div>

      <div v-else class="admin-table-container">
        <table class="admin-table">
          <thead>
            <tr>
              <th>ID</th>
              <th>Müşteri</th>
              <th>Araç</th>
              <th>Şube</th>
              <th>Başlangıç</th>
              <th>Bitiş</th>
              <th>Tutar</th>
              <th>Durum</th>
              <th>İşlemler</th>
            </tr>
          </thead>
          <tbody>
            <tr v-for="rental in rentals" :key="rental.id">
              <td><strong>#{{ rental.id }}</strong></td>
              <td>
                <div class="customer-name">
                  {{ formatCustomerName(rental) }}
                </div>
                <div class="customer-email" v-if="rental.user_email">
                  {{ rental.user_email }}
                </div>
              </td>
              <td>
                <span class="car-name">{{ rental.car_brand }} {{ rental.car_model }}</span>
              </td>
              <td>{{ rental.branch_name || '-' }}</td>
              <td>{{ formatDate(rental.start_datetime) }}</td>
              <td>{{ formatDate(rental.end_datetime) }}</td>
              <td class="price">{{ rental.total_price }} TL</td>
              <td>
                <span :class="['status-badge', rental.status]">
                  {{ getStatusText(rental.status) }}
                </span>
              </td>
              <td>
                <div v-if="rental.status === 'pending'" class="action-buttons">
                  <button class="btn-approve" @click="updateStatus(rental.id, 'approved')">Onayla</button>
                  <button class="btn-reject" @click="openRejectModal(rental)">Reddet</button>
                </div>
                <div v-else class="completed-action">
                  <span v-if="rental.status === 'rejected' && rental.rejection_reason" class="reason-text">
                    Nedeni: {{ rental.rejection_reason }}
                  </span>
                  <span v-else>İşlem Tamamlandı</span>
                </div>
              </td>
            </tr>
          </tbody>
        </table>
      </div>

      <!-- Reddetme Açıklaması Modal Penceresi -->
      <div v-if="rejectModalRental" class="modal-overlay" @click.self="rejectModalRental = null">
        <div class="modal-content">
          <h3>Rezervasyonu Reddet (#{{ rejectModalRental.id }})</h3>
          <p>
            <strong>{{ formatCustomerName(rejectModalRental) }}</strong> adına 
            <strong>{{ rejectModalRental.car_brand }} {{ rejectModalRental.car_model }}</strong> 
            rezervasyonu için red gerekçesini yazınız:
          </p>
          
          <textarea v-model="rejectionReason" placeholder="Örn: Araç o tarihlerde bakımdadır." rows="4"></textarea>

          <div class="modal-actions">
            <button class="btn-cancel" @click="rejectModalRental = null">İptal</button>
            <button class="btn-confirm-reject" @click="confirmReject">Reddetmeyi Onayla</button>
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
const errorMessage = ref('');
const rejectModalRental = ref(null);
const rejectionReason = ref('');

const fetchRentals = async () => {
  try {
    loading.value = true;
    errorMessage.value = '';
    const response = await api.get('rentals/');
    rentals.value = response.data;
  } catch (error) {
    console.error('Admin paneli veri hatası:', error.response?.data);
    errorMessage.value = 'Rezervasyonlar yüklenemedi. Personel hesabıyla giriş yaptığınızdan emin olun.';
  } finally {
    loading.value = false;
  }
};

onMounted(() => {
  fetchRentals();
});

const formatCustomerName = (rental) => {
  const fullName = `${rental.user_first_name || ''} ${rental.user_last_name || ''}`.trim();
  return fullName || rental.user_email || `Kullanıcı #${rental.user}`;
};

const updateStatus = async (rentalId, status, reason = '') => {
  try {
    const payload = { status };
    if (reason) payload.rejection_reason = reason;

    await api.put(`rentals/${rentalId}/`, payload);
    alert(`Rezervasyon durumu '${getStatusText(status)}' olarak güncellendi.`);
    
    rejectModalRental.value = null;
    rejectionReason.value = '';
    fetchRentals();
  } catch (error) {
    console.error('Durum güncelleme hatası:', error.response?.data);
    alert('Hata: ' + JSON.stringify(error.response?.data || 'Yetki hatası'));
  }
};

const openRejectModal = (rental) => {
  rejectModalRental.value = rental;
  rejectionReason.value = '';
};

const confirmReject = () => {
  if (!rejectionReason.value.trim()) {
    alert('Lütfen bir red nedeni belirtin.');
    return;
  }
  updateStatus(rejectModalRental.value.id, 'rejected', rejectionReason.value);
};

const getStatusText = (status) => {
  const map = { pending: 'Beklemede', approved: 'Onaylandı', rejected: 'Reddedildi' };
  return map[status] || status;
};

const formatDate = (dateStr) => {
  if (!dateStr) return '-';
  return new Date(dateStr).toLocaleString('tr-TR', {
    timeZone: 'Europe/Istanbul',
    day: '2-digit', month: '2-digit', year: 'numeric', hour: '2-digit', minute: '2-digit'
  });
};
</script>

<style scoped>
.container { max-width: 1280px; margin: 2rem auto; padding: 0 1rem; }
.header { display: flex; justify-content: space-between; align-items: center; margin-bottom: 1.5rem; }
.btn-refresh { background: #4b5563; color: white; border: none; padding: 0.5rem 1rem; border-radius: 0.375rem; cursor: pointer; }
.btn-refresh:hover { background: #374151; }
.error-box { background: #fee2e2; color: #dc2626; padding: 1rem; border-radius: 0.375rem; margin-bottom: 1rem; }
.admin-table-container { background: white; border-radius: 0.5rem; box-shadow: 0 4px 6px rgba(0,0,0,0.05); overflow-x: auto; }
.admin-table { width: 100%; border-collapse: collapse; text-align: left; }
.admin-table th, .admin-table td { padding: 1rem; border-bottom: 1px solid #e5e7eb; vertical-align: middle; }
.admin-table th { background-color: #f9fafb; color: #374151; font-weight: 600; }
.customer-name { font-weight: 600; color: #111827; }
.customer-email { font-size: 0.8rem; color: #6b7280; }
.car-name { font-weight: 500; color: #1f2937; }
.price { font-weight: bold; color: #059669; }
.status-badge { padding: 0.25rem 0.65rem; border-radius: 1rem; font-size: 0.8rem; font-weight: bold; display: inline-block; }
.status-badge.pending { background: #fef3c7; color: #d97706; }
.status-badge.approved { background: #d1fae5; color: #059669; }
.status-badge.rejected { background: #fee2e2; color: #dc2626; }
.action-buttons { display: flex; gap: 0.5rem; }
.btn-approve { background: #10b981; color: white; border: none; padding: 0.45rem 0.85rem; border-radius: 0.25rem; cursor: pointer; font-weight: bold; }
.btn-approve:hover { background: #059669; }
.btn-reject { background: #ef4444; color: white; border: none; padding: 0.45rem 0.85rem; border-radius: 0.25rem; cursor: pointer; font-weight: bold; }
.btn-reject:hover { background: #dc2626; }
.completed-action { font-size: 0.85rem; color: #6b7280; }
.reason-text { color: #dc2626; font-weight: 500; }
.modal-overlay { position: fixed; top: 0; left: 0; width: 100%; height: 100%; background: rgba(0,0,0,0.5); display: flex; justify-content: center; align-items: center; z-index: 1000; }
.modal-content { background: white; padding: 1.5rem; border-radius: 0.5rem; width: 100%; max-width: 450px; }
textarea { width: 100%; margin-top: 1rem; padding: 0.5rem; border: 1px solid #d1d5db; border-radius: 0.375rem; box-sizing: border-box; }
.modal-actions { display: flex; justify-content: flex-end; gap: 0.75rem; margin-top: 1rem; }
.btn-cancel { background: #9ca3af; color: white; border: none; padding: 0.5rem 1rem; border-radius: 0.375rem; cursor: pointer; }
.btn-confirm-reject { background: #dc2626; color: white; border: none; padding: 0.5rem 1rem; border-radius: 0.375rem; font-weight: bold; cursor: pointer; }
</style>