<template>
  <div>
    <Navbar />
    <div class="auth-container">
      <div class="auth-box">
        <h2>Kayıt Ol</h2>
        <form @submit.prevent="handleRegister">
          <div class="form-group">
            <label>Ad</label>
            <input v-model="form.first_name" type="text" required />
          </div>
          <div class="form-group">
            <label>Soyad</label>
            <input v-model="form.last_name" type="text" required />
          </div>
          <div class="form-group">
            <label>E-posta</label>
            <input v-model="form.email" type="email" required />
          </div>
          <div class="form-group">
            <label>Telefon</label>
            <input v-model="form.phone_number" type="text" placeholder="+905551112233" required />
          </div>
          <div class="form-group">
            <label>Şifre</label>
            <input v-model="form.password" type="password" required />
          </div>
          <button type="submit" class="btn-submit">Kayıt Ol</button>
        </form>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref } from 'vue';
import { useRouter } from 'vue-router';
import api from '../api';
import Navbar from '../components/Navbar.vue';

const router = useRouter();
const form = ref({
  first_name: '',
  last_name: '',
  email: '',
  phone_number: '',
  password: ''
});

const handleRegister = async () => {
  try {
    await api.post('auth/register/', form.value);
    alert('Kayıt başarılı! Giriş yapabilirsiniz.');
    router.push('/login');
  } catch (error) {
    console.error('Kayıt hatası detayları:', error.response?.data);
    if (error.response?.data) {
      alert('Kayıt Hatası: ' + JSON.stringify(error.response.data));
    } else {
      alert('Sunucuya erişilemedi. Lütfen Django sunucusunun çalıştığından emin olun.');
    }
  }
};
</script>

<style scoped>
.auth-container {
  display: flex;
  justify-content: center;
  align-items: center;
  padding: 2rem 0;
}
.auth-box {
  background: white;
  padding: 2rem;
  border-radius: 0.5rem;
  box-shadow: 0 4px 6px rgba(0,0,0,0.1);
  width: 100%;
  max-width: 400px;
}
.form-group {
  margin-bottom: 1rem;
}
.form-group label {
  display: block;
  margin-bottom: 0.25rem;
  color: #374151;
}
.form-group input {
  width: 100%;
  padding: 0.6rem;
  border: 1px solid #d1d5db;
  border-radius: 0.375rem;
  box-sizing: border-box;
}
.btn-submit {
  width: 100%;
  background: #10b981;
  color: white;
  border: none;
  padding: 0.75rem;
  border-radius: 0.375rem;
  font-weight: bold;
  cursor: pointer;
}
</style>